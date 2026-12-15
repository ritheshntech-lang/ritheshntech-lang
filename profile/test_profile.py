import json
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from urllib.error import URLError
from check import check
from design import THEMES, atomic_svg, frame
from generate import json_request,language_shares,longest_streak,public_calendar,public_repos,refresh

class ProfileTests(TestCase):
    def test_readme_assets(self):
        check()
    def test_language_distribution_rounds_to_100(self):
        result=language_shares({"A":6,"B":7,"C":1,"D":8,"E":9,"F":3})
        self.assertEqual(sum(v for _,v in result),100)
        self.assertIn("Other",dict(result))
        self.assertEqual(language_shares({}),[])
    def test_streak_ends_at_missing_or_zero(self):
        data=[{"date":f"2026-12-{n:02d}","contributionCount":c} for n,c in [(2,1),(4,3),(5,2),(6,0),(7,4)]]
        self.assertEqual(longest_streak(data),2)
    def test_retry_is_bounded_and_token_not_required(self):
        hits=[]
        def fake(*args,**kwargs):
            hits.append(1)
            if len(hits)<3:
                raise URLError("temporary")
            return BytesIO(json.dumps({"ok":True}).encode())
        waits=[]
        self.assertEqual(json_request("/test",opener=fake,sleep=waits.append),{"ok":True})
        self.assertEqual(waits,[1,2])
        with self.assertRaises(URLError):
            json_request("/test",opener=lambda *a,**k: (_ for _ in ()).throw(URLError("offline")),sleep=lambda _:None)
    def test_private_and_fork_repositories_are_filtered(self):
        def request(_):
            return [{"name":"private","private":True,"fork":False},{"name":"fork","private":False,"fork":True},
                    {"name":"ritheshntech-lang","private":False,"fork":False},{"name":"show","private":False,"fork":False}]
        self.assertEqual([r["name"] for r in public_repos(request)],["show"])
    def test_restricted_calendar_refused(self):
        result={"data":{"user":{"contributionsCollection":{"restrictedContributionsCount":1}}}}
        with self.assertRaises(ValueError):
            public_calendar(lambda *_:result)
    def test_no_daily_churn_for_unchanged_numbers(self):
        with TemporaryDirectory() as folder:
            path=Path(folder)
            refresh("languages",[("Python",100)],path,"2026-12-15")
            initial=(path/"languages-light.svg").read_bytes()
            refresh("languages",[("Python",100)],path,"2026-12-16")
            self.assertEqual(initial,(path/"languages-light.svg").read_bytes())
            refresh("languages",[("CSS",100)],path,"2026-12-16")
            self.assertIn(b"2026-12-16",(path/"languages-light.svg").read_bytes())
            with self.assertRaises(ValueError):
                refresh("header",[],path,"2026-12-16")
    def test_invalid_write_keeps_previous_asset(self):
        with TemporaryDirectory() as folder:
            path=Path(folder)/"card.svg"
            real=frame(100,THEMES["dark"],"","test")
            atomic_svg(path,real)
            with self.assertRaises(Exception):
                atomic_svg(path,"not xml")
            self.assertEqual(path.read_text(),real)
