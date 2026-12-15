import base64
import datetime as dt
from html import escape
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
API = "https://api.github.com"
LOGIN = "ritheshntech-lang"
TODAY = dt.datetime.now(dt.timezone.utc).date()
TOKEN = os.getenv("GH_TOKEN")
THEMES = {
    "dark": ("#0d1117", "#30363d", "#e6edf3", "#9da7b3", "#161b22", ("#0e4429", "#006d32", "#26a641", "#39d353")),
    "light": ("#ffffff", "#d0d7de", "#1f2328", "#424a53", "#eff2f5", ("#9be9a8", "#40c463", "#30a14e", "#216e39")),
}
def req(url, payload=None, *, auth=True):
    headers = {"User-Agent": "Rithesh-Profile-Cards", "Accept": "application/vnd.github+json"}
    if TOKEN and auth:
        headers["Authorization"] = f"Bearer {TOKEN}"
    if payload:
        headers["Content-Type"] = "application/json"
    with urlopen(Request(url, headers=headers, data=json.dumps(payload).encode() if payload else None), timeout=20) as response:
        return response.read()


def api(path):
    return json.loads(req(API + path))


def collect():
    user = api(f"/users/{LOGIN}")
    repos = []
    for page in range(1, 11):
        batch = api(f"/users/{LOGIN}/repos?per_page=100&type=owner&page={page}")
        repos.extend(r for r in batch if not r["fork"] and r["name"].lower() != LOGIN)
        if len(batch) < 100:
            break
    else:
        raise ValueError("Repository pagination limit reached")
    languages = {}
    for repo in repos:
        for language, count in api(f"/repos/{LOGIN}/{repo['name']}/languages").items():
            languages[language] = languages.get(language, 0) + count
    streak = None
    if TOKEN:
        query = """query($login:String!){ user(login:$login){ contributionsCollection {
          totalCommitContributions totalPullRequestContributions totalIssueContributions
          contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
        } } }"""
        try:
            result = json.loads(req(API + "/graphql", {"query": query, "variables": {"login": LOGIN}}))
            streak = result["data"]["user"]["contributionsCollection"]
            assert streak["contributionCalendar"]["weeks"]
        except (KeyError, TypeError, AssertionError, OSError) as e:
            print("Calendar unavailable to the workflow credential:", type(e).__name__)
    return user, repos, languages, streak


def txt(x, y, value, color, size=17, weight=400):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}">{escape(str(value))}</text>'


def square(x, y, size, color, delay=None):
    loc = f'x="{x}" y="{y}" width="{size}" height="{size}" rx="{max(1, size//6)}" fill="{color}"'
    if delay is None:
        return f'<rect {loc}/>'
    return f'<rect class="build" {loc} style="--start:{delay:.0f}ms"/>'


def panel(view_h, theme, content, label):
    bg, border, fg, muted, empty, colors = theme
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {view_h}" role="img" aria-label="{escape(label)}">
<style>text{{font-family:ui-monospace,Consolas,monospace}}
.build{{animation:build 5.4s var(--start,0ms) infinite both}}
@keyframes build{{0%,12%{{opacity:.22}} 23%,75%{{opacity:1}} 88%,100%{{opacity:.22}}}}
@media(prefers-reduced-motion:reduce){{.build{{animation:none}}}}</style>
<rect x=".5" y=".5" width="759" height="{view_h-1}" rx="14" fill="{bg}" stroke="{border}"/>
{content}</svg>'''


def render(theme, user, repos, languages, stats, avatar):
    bg, border, fg, muted, empty, colors = theme
    dark = bg == "#0d1117"
    start, end, accent, line = (
        ("#101926", "#17283a", "#6ee7c5", "#30485c") if dark else
        ("#f9fafc", "#edf4f9", "#096a59", "#c4d5e1")
    )
    label = "Portrait of Rithesh N, AI automation and DevOps"
    yield "header", f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="760" height="244" viewBox="0 0 760 244" role="img" aria-label="{label}">
<defs>
  <linearGradient id="bg"><stop stop-color="{start}"/><stop offset="1" stop-color="{end}"/></linearGradient>
  <clipPath id="photo"><rect x="575" y="46" width="149" height="152" rx="19"/></clipPath>
</defs>
<rect x=".5" y=".5" width="759" height="243" rx="18" fill="url(#bg)" stroke="{line}"/>
<path d="M505 19h170l25 24h42M540 222h170l17-16h15M540 19v30l-20 20v22M527 200h20" fill="none" stroke="{line}" stroke-width="1.4"/>
<circle cx="535" cy="19" r="3" fill="{accent}"/>
<circle cx="523" cy="200" r="3" fill="{accent}"/>
<rect x="570" y="41" width="159" height="162" rx="24" fill="none" stroke="{accent}" stroke-width="1.4"/>
<image x="575" y="46" width="149" height="152" preserveAspectRatio="xMidYMid slice" clip-path="url(#photo)" xlink:href="data:image/jpeg;base64,{avatar}"/>
<path d="M37 54h22" stroke="{accent}" stroke-width="2.5" stroke-linecap="round"/>
<g font-family="Arial, sans-serif">
  <text x="69" y="59" font-size="16" font-weight="700" letter-spacing="2" fill="{accent}">ENGINEERING PORTFOLIO</text>
  <text x="34" y="127" font-size="65" font-weight="700" letter-spacing="-2" fill="{fg}">Rithesh N</text>
  <text x="37" y="166" font-size="24" font-weight="600" fill="{fg}">AI Automation &amp; DevOps</text>
  <text x="37" y="201" font-size="19" fill="{muted}">Backend integrations · RAG · Reliable delivery</text>
</g></svg>'''

    content = txt(24, 34, "$ git log --oneline   /   ABOUT", fg, 18, 700)
    content += f'<path d="M32 61v66" stroke="{colors[2]}" stroke-width="2"/>'
    for i, sentence in enumerate(["Connect APIs and automate manual workflows", "Build support tools that cite evidence", "Test failure, retries, and recovery"]):
        content += square(27, 58+i*32, 10, colors[2], i*120)
        content += txt(50, 67+i*32, sentence, muted, 17)
    yield "about", panel(156, theme, content, "Git log about me")

    content = txt(24, 33, "ENGINEERING STACK", fg, 18, 700)
    for i,(symbol,name) in enumerate([("n8n","Automation"),("PY","Python"),("API","FastAPI"),("SQL","Postgres"),("CTR","Docker"),("K8S","Kubernetes")]):
        x=24+119*i
        content += square(x, 50, 40, colors[2], i*130)
        content += txt(x+5, 76, symbol, "#0d1117", 14, 700)
        content += txt(x, 111, name, muted, 14)
    yield "stack", panel(129, theme, content, "Engineering stack")

    metrics = [("Repos",len(repos)),("Stars",sum(r["stargazers_count"] for r in repos))]
    if stats:
        metrics += [(name, stats[field]) for name,field in (
            ("Commits","totalCommitContributions"),("PRs","totalPullRequestContributions"),("Issues","totalIssueContributions"))]
    content = txt(24, 33, "PUBLIC GITHUB STATS", fg, 18, 700)
    for i,(name,count) in enumerate(metrics):
        x=24+i*142
        content += txt(x, 68, f"{count:,}", fg, 24, 700) + txt(x, 93, name, muted, 15)
        for j in range(8):
            content += square(x+j*12, 107, 10, colors[2] if j < min(count,8) else empty, j*75 if j < min(count,8) else None)
    content += txt(24, 144, f"Owned non-fork repos · contribution metrics (when available): last year · {TODAY}", muted, 12)
    yield "stats", panel(162, theme, content, "Public GitHub repository and contribution stats")

    ranked = sorted(languages.items(), key=lambda kv:(-kv[1],kv[0]))
    groups=ranked[:4]
    if len(ranked)>4:
        groups.append(("Other", sum(c for _,c in ranked[4:])))
    total=sum(c for _,c in groups)
    palette = (*colors,"#6e40c9")
    content=txt(24, 34, "LANGUAGES BY BYTES", fg, 18, 700)
    if total:
        exact=[100*c/total for _,c in groups]
        rounded=[int(n) for n in exact]
        for i in sorted(range(len(groups)),key=lambda i:exact[i]-rounded[i],reverse=True)[:100-sum(rounded)]:
            rounded[i] += 1
        tones=[i for i,count in enumerate(rounded) for _ in range(count)]
        for k,color_i in enumerate(tones):
            content += square(24+k%50*14, 54+k//50*14, 12, palette[color_i], k*8)
        for i,((label,_),count) in enumerate(zip(groups,rounded)):
            x=24+i*143
            content+=square(x,96,10,palette[i])+txt(x+15,105,f"{label[:11]} {count}%",fg,12)
    else:
        content += txt(24, 83, "No language bytes found in the eligible public repos.", muted, 15)
    content += txt(24, 133, "Each square is 1% (rounded). Owned, non-fork public repositories only.", muted, 12)
    yield "languages",panel(151,theme,content,"Language breakdown in one hundred blocks")

    content=txt(24,34,"CONTRIBUTION STREAK",fg,18,700)
    if stats:
        cal=stats["contributionCalendar"]
        weeks=cal["weeks"]
        all_days=[d for week in weeks for d in week["contributionDays"]]
        all_days.sort(key=lambda d:d["date"])
        best=run=0
        previous=None
        for day in all_days:
            date=dt.date.fromisoformat(day["date"])
            run=(run+1 if previous and (date-previous).days==1 else 1) if day["contributionCount"]>0 else 0
            best=max(best,run)
            previous=date
        for ix,week in enumerate(weeks):
            for d in week["contributionDays"]:
                count=d["contributionCount"]
                row=(dt.date.fromisoformat(d["date"]).weekday()+1)%7
                content+=square(24+ix*13,50+row*12,10,colors[min(3,(count-1).bit_length())] if count else empty, ix*20 if count else None)
        content+=txt(24,155,f"{cal['totalContributions']:,} contributions · longest streak {best} days · last year",muted,15)
    else:
        content+=txt(24,72,"Live streak not fetched. See the contribution graph on GitHub.",muted,15)
    yield "streak",panel(172 if stats else 96,theme,content,"Contribution calendar and longest streak")

    # Accent pairs keep the small category labels readable on both GitHub themes.
    dark = bg == "#0d1117"
    accents = (
        ("#56d364", "#176b38"), ("#79c0ff", "#195da5"),
        ("#d2a8ff", "#7344a2"), ("#f2cc60", "#835600"),
    )
    for i, (slug, card_title, category, detail) in enumerate((
        ("whatsapp", "WhatsApp AI Assistant", "01 / AUTOMATION", "WhatsApp, n8n and Google Docs"),
        ("gateway", "Reliable Webhook Gateway", "02 / BACKEND", "Duplicate events and outage recovery"),
        ("copilot", "Support Engineer Copilot", "03 / APPLIED AI", "Runbook citations and evidence-based handoff"),
        ("release", "Secure Release Pipeline", "04 / DEVOPS", "Local release gates and recovery rehearsal"),
    )):
        accent = accents[i][0 if dark else 1]
        layout = f'<rect x="1" y="17" width="4" height="106" rx="2" fill="{accent}"/>'
        layout += f'<rect x="23" y="28" width="78" height="78" rx="12" fill="{empty}"/>'
        for k in range(16):
            color = accent if (k*3+i)%7 < 5 else border
            layout += square(34+(k%4)*14, 39+(k//4)*14, 11, color, k*40 if color==accent else None)
        layout += txt(124, 35, category, accent, 16, 700)
        layout += txt(124, 72, card_title, fg, 28, 700)
        layout += txt(124, 105, detail, muted, 20)
        layout += f'<path d="M710 69h16m-7-7 7 7-7 7" fill="none" stroke="{accent}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
        card = panel(138, theme, layout, card_title)
        yield f"project-{slug}",card.replace("infinite both", "1 both").replace("88%,100%{opacity:.22}", "88%,100%{opacity:1}")

    content=txt(24, 32, "$ git push origin main", fg, 16, 700)
    for i in range(32):
        content+=square(24+i*14,46,12,colors[i%len(colors)],i*30)
    content+=txt(491, 57, "Everything up-to-date", muted, 14)
    yield "footer",panel(82,theme,content,"Decorative Git push progress")


def main():
    user,repos,languages,stats=collect()
    avatar=base64.b64encode((ROOT / "profile/avatar.jpg").read_bytes()).decode("ascii")
    for name,theme in THEMES.items():
        for card,svg in render(theme,user,repos,languages,stats,avatar):
            path=ROOT / f"cards/{card}-{name}.svg"
            path.write_text(svg+"\n",encoding="utf8")
    print(f"Generated 22 SVGs. {len(repos)} eligible repos; calendar fetched: {bool(stats)}")


if __name__ == "__main__":
    main()
