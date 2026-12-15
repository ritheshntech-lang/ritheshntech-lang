"""Fetch public GitHub data and refresh only the six activity SVGs."""
from collections import Counter
from datetime import date, datetime, timezone
import hashlib
import json
import os
import re
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen
from design import ROOT, THEMES, atomic_svg, box, frame, label

LOGIN="ritheshntech-lang"
API="https://api.github.com"
SNAPSHOT_RE=re.compile(r"<!-- data:([0-9a-f]+); as-of:(\d{4}-\d{2}-\d{2}) -->")
DYNAMIC=("stats","languages","streak")

def json_request(path,payload=None,*,token=None,opener=urlopen, sleep=time.sleep):
    headers={"Accept":"application/vnd.github+json","User-Agent":"rithesh-profile-cards"}
    if token:
        headers["Authorization"]="Bearer "+token
    if payload is not None:
        headers["Content-Type"]="application/json"
    req=Request(API+path,data=None if payload is None else json.dumps(payload).encode("utf-8"),headers=headers)
    for i in range(3):
        try:
            with opener(req, timeout=12) as response:
                return json.load(response)
        except HTTPError as error:
            limited=error.code==429 or (error.code==403 and (error.headers.get("X-RateLimit-Remaining")=="0" or error.headers.get("Retry-After")))
            if i==2 or not (limited or error.code in {500,502,503,504}):
                raise
            retry=error.headers.get("Retry-After","")
            reset=error.headers.get("X-RateLimit-Reset","")
            if retry and not retry.isdecimal():
                raise
            if limited and retry.isdecimal() and int(retry)>8:
                raise
            if limited and reset.isdecimal() and int(reset)>time.time()+8:
                raise
            sleep(max(2**i,int(retry) if retry.isdecimal() else 0))
        except (URLError,TimeoutError):
            if i==2:
                raise
            sleep(2**i)
    raise RuntimeError("unreachable")

def public_repos(request):
    repos=[]
    for page in range(1,11):
        batch=request(f"/users/{LOGIN}/repos?type=owner&per_page=100&page={page}")
        if not isinstance(batch,list):
            raise ValueError("Unexpected repositories response")
        repos.extend(r for r in batch if not r["private"] and not r["fork"] and r["name"].lower()!=LOGIN)
        if len(batch)<100:
            return repos
    raise ValueError("Repository list exceeded the pagination limit")

def language_shares(counts):
    counts={k:v for k,v in counts.items() if v>0}
    groups=sorted(counts.items(),key=lambda p:(-p[1],p[0]))
    if len(groups)>4:
        groups=groups[:4]+[("Other",sum(v for _,v in groups[4:]))]
    total=sum(v for _,v in groups)
    if not total:
        return []
    floors=[100*v//total for _,v in groups]
    priority=sorted(range(len(groups)),key=lambda i:(-(100*groups[i][1]%total),i))
    for i in priority[:100-sum(floors)]:
        floors[i]+=1
    return [(g[0],p) for g,p in zip(groups,floors)]

GQL="""query($login:String!){ user(login:$login){ contributionsCollection {
  restrictedContributionsCount totalCommitContributions totalPullRequestContributions totalIssueContributions
  contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
} } }"""

def public_calendar(request):
    out=request("/graphql",{"query":GQL,"variables":{"login":LOGIN}})
    if out.get("errors"):
        raise ValueError("GitHub rejected the public calendar query")
    data=out["data"]["user"]["contributionsCollection"]
    if data["restrictedContributionsCount"]!=0:
        raise ValueError("Restricted activity reported; no fresh calendar exported")
    cal=data["contributionCalendar"]
    if not cal["weeks"] or len(cal["weeks"])>54:
        raise ValueError("Invalid contribution calendar")
    days=[d for w in cal["weeks"] for d in w["contributionDays"]]
    dates=[date.fromisoformat(day["date"]) for day in days]
    if len(dates)!=len(set(dates)) or not days or any(not isinstance(day["contributionCount"],int) or day["contributionCount"]<0 for day in days):
        raise ValueError("Invalid contribution days")
    return data

def longest_streak(days):
    previous=None
    best=run=0
    for day in sorted(days,key=lambda d:d["date"]):
        end=date.fromisoformat(day["date"])
        run=(run+1 if previous is not None and (end-previous).days==1 else 1) if day["contributionCount"] else 0
        best=max(best,run)
        previous=end
    return best

def display(kind,theme,value,as_of):
    _,edge,ink,sub,panel,acc=theme
    labels={"stats":"PUBLIC GITHUB STATS","languages":"LANGUAGES BY BYTES","streak":"CONTRIBUTION CALENDAR"}
    title=labels[kind]
    content=label(28,31,title,ink,17,750)
    if kind=="stats":
        for i,(key,count) in enumerate(value):
            x=28+i*142
            content+=box(x,48,130,62,panel)
            content+=label(x+12,76,f"{count:,}",ink,26,750)+label(x+12,99,key,sub,15,550)
        text="Owned non-fork repos; activity counts cover the last year when available."
        height=151
    elif kind=="languages":
        x=28
        if value:
            shades=(*acc,edge)
            for i,(key,share) in enumerate(value):
                width=round(704*share/100,2)
                if width:
                    content+=box(x,48,width,17,shades[i],2)
                x+=width
                content+=label(28+142*(i%5),99,f"{key[:12]} {share}%",sub,15,650)
        else:
            content+=label(28,83,"No language bytes were returned for these repositories.",sub,18,500)
        text="Bytes in owned non-fork public repos, not individual skill."
        height=143
    else:
        weeks=value["weeks"]
        days=[d for w in weeks for d in w["contributionDays"]]
        for i,week in enumerate(weeks):
            for day in week["contributionDays"]:
                day_number=(date.fromisoformat(day["date"]).weekday()+1)%7
                c=day["contributionCount"]
                color=acc[min(3,(c-1).bit_length())] if c else panel
                content+=box(28+i*13,44+day_number*13,10,10,color,2)
        content+=label(28,158,f"{value['totalContributions']:,} contributions · longest streak {longest_streak(days)} days",ink,19,650)
        text="Last year · GitHub public contribution data."
        height=199
    content+=label(28,height-14,text,sub,12)
    content+=label(732,height-14,as_of,sub,12,500,"end")
    return frame(height,theme,content,title)

def refresh(kind,data,target=ROOT/"cards",today=None):
    if kind not in DYNAMIC:
        raise ValueError("Unknown or static asset name")
    today=today or datetime.now(timezone.utc).date().isoformat()
    for theme,palette in THEMES.items():
        signature=hashlib.sha256(json.dumps([kind,data,palette],sort_keys=True).encode()).hexdigest()[:20]
        path=target/f"{kind}-{theme}.svg"
        old=SNAPSHOT_RE.search(path.read_text(encoding="utf-8")) if path.is_file() else None
        as_of=old.group(2) if old and old.group(1)==signature else today
        svg=display(kind,palette,data,as_of).replace("</svg>",f"<!-- data:{signature}; as-of:{as_of} --></svg>")
        atomic_svg(path,svg)

def main():
    token=os.getenv("GH_TOKEN")
    request=lambda p,data=None: json_request(p,data,token=token)
    try:
        repos=public_repos(request)
    except (OSError,ValueError,TypeError,KeyError) as exc:
        print(f"Kept existing snapshots: repositories unavailable ({type(exc).__name__}).")
        return
    if token:
        try:
            cal=public_calendar(request)
        except (OSError,ValueError,TypeError,KeyError) as exc:
            print(f"Kept calendar and activity totals: public calendar unavailable ({type(exc).__name__}).")
        else:
            totals=[("Repos",len(repos)),("Stars",sum(r["stargazers_count"] for r in repos))]
            totals.extend((name,cal[key]) for name,key in [("Commits","totalCommitContributions"),("PRs","totalPullRequestContributions"),("Issues","totalIssueContributions")])
            refresh("stats",totals)
            refresh("streak",cal["contributionCalendar"])
    else:
        print("Kept calendar and activity totals: authentication not provided.")
    try:
        counts=Counter()
        for repo in repos:
            counts.update(request(f"/repos/{LOGIN}/{quote(repo['name'],safe='')}/languages"))
        refresh("languages",language_shares(counts))
    except (OSError,ValueError,TypeError,KeyError) as exc:
        print(f"Kept language snapshot: data unavailable ({type(exc).__name__}).")

if __name__=="__main__":
    main()
