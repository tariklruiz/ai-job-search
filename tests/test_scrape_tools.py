"""Offline tests for the /scrape Python tools: settings, remote boards, portal fallback, prescreen.

Every network call is replaced by a fixture, so the suite never contacts a real site.
"""

import io
import json
import shutil
import tempfile
import unittest
import urllib.error
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from tools import portal_fallback, prescreen, remote_boards, scrape_config

REPO = Path(__file__).resolve().parent.parent

CFG = {
    "location": {"country": "Brazil", "country_code": "BR", "region": "Latin America", "city": "Sao Paulo"},
    "eligible_locations": ["Brazil", "Brasil", "LATAM", "Latin America", "worldwide", "anywhere"],
    "search_terms": ["data analyst"],
    "title_include": ["data", "analytics"],
    "title_exclude": [r"\bintern\b", r"\bjunior\b"],
    "skip_rules": [
        {"name": "US work authorization required", "pattern": r"authorized to work in the (us|united states)"},
        {"name": "Spanish required", "pattern": r"(fluent|advanced) spanish"},
    ],
    "remote_boards": {"boards": ["remotive", "himalayas"], "jobicy_geo": []},
    "career_boards": [{"ats": "greenhouse", "board": "acme", "company": "Acme"},
                      {"ats": "ashby", "board": "beta", "company": "Beta"}],
    "linkedin": {"max_calls": 3},
}


class TempDir(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.dir, ignore_errors=True)

    def write_cfg(self, data) -> Path:
        path = self.dir / "config.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        return path


class ScrapeConfig(TempDir):
    def test_shipped_example_is_valid_json_with_placeholders(self):
        with self.assertRaisesRegex(scrape_config.ConfigError, "placeholders"):
            scrape_config.load(REPO / "job_scraper" / "config.example.json")

    def test_filled_config_loads_and_drops_comment_keys(self):
        cfg = scrape_config.load(self.write_cfg({**CFG, "_readme": "notes", "linkedin": {"_note": "x", "max_calls": 3}}))
        self.assertNotIn("_readme", cfg)
        self.assertEqual(cfg["linkedin"], {"max_calls": 3})

    def test_missing_file_explains_the_fix(self):
        with self.assertRaisesRegex(scrape_config.ConfigError, "config.example.json"):
            scrape_config.load(self.dir / "absent.json")

    def test_bad_pattern_is_reported(self):
        with self.assertRaisesRegex(scrape_config.ConfigError, "invalid pattern"):
            scrape_config.load(self.write_cfg({**CFG, "title_include": ["(unclosed"]}))

    def test_rule_without_a_name_is_rejected(self):
        with self.assertRaisesRegex(scrape_config.ConfigError, "name and a pattern"):
            scrape_config.load(self.write_cfg({**CFG, "skip_rules": [{"pattern": "x"}]}))

    def test_eligibility_tags(self):
        places = CFG["eligible_locations"]
        self.assertEqual(scrape_config.eligibility("Remote - LATAM", places), "eligible")
        self.assertEqual(scrape_config.eligibility("Sao Paulo, Brazil", places), "eligible")
        self.assertEqual(scrape_config.eligibility("USA only", places), "restricted")
        self.assertEqual(scrape_config.eligibility("", places), "unstated")
        self.assertEqual(scrape_config.eligibility(None, places), "unstated")

    def test_eligibility_matches_whole_words(self):
        # "anywhere" must not match inside another word, nor "Brazil" inside "Brazilian Avenue, Miami"
        self.assertEqual(scrape_config.eligibility("Brazilian Avenue, Miami", ["Brazil"]), "restricted")


REMOTIVE = {"jobs": [
    {"id": 1, "title": "Senior Data Analyst", "company_name": "Acme", "candidate_required_location": "LATAM",
     "publication_date": "2099-01-01T00:00:00", "url": "https://remotive.com/1", "description": "<p>SQL</p>"},
    {"id": 2, "title": "Data Analyst Intern", "company_name": "Acme", "candidate_required_location": "",
     "publication_date": "2099-01-01T00:00:00", "url": "https://remotive.com/2", "description": ""},
    {"id": 3, "title": "Sales Manager", "company_name": "Acme", "candidate_required_location": "Worldwide",
     "publication_date": "2099-01-01T00:00:00", "url": "https://remotive.com/3", "description": ""},
    {"id": 4, "title": "Analytics Lead", "company_name": "Old", "candidate_required_location": "USA",
     "publication_date": "2000-01-01T00:00:00", "url": "https://remotive.com/4", "description": ""},
]}
HIMALAYAS = {"jobs": [
    {"guid": "h1", "title": "Analytics Manager", "companyName": "Beta", "locationRestrictions": ["United States"],
     "pubDate": 4070908800, "applicationLink": "https://himalayas.app/h1", "description": "x"},
]}


class RemoteBoards(unittest.TestCase):
    def fake_get(self, url, accept="application/json"):
        self.urls.append(url)
        if "remotive" in url:
            return json.dumps(REMOTIVE)
        if "himalayas" in url:
            return json.dumps(HIMALAYAS)
        raise AssertionError(url)

    def setUp(self):
        self.urls = []

    def collect(self, cfg=CFG):
        with patch.object(remote_boards, "get", self.fake_get), patch.object(remote_boards.time, "sleep"):
            return remote_boards.collect(cfg, days=14)

    def test_keeps_recent_on_topic_titles_only(self):
        kept, _ = self.collect()
        self.assertEqual({r["title"] for r in kept}, {"Senior Data Analyst", "Analytics Manager"})

    def test_tags_eligibility_from_the_board_location(self):
        kept, _ = self.collect()
        tags = {r["title"]: r["eligibility_hint"] for r in kept}
        self.assertEqual(tags, {"Senior Data Analyst": "eligible", "Analytics Manager": "restricted"})

    def test_himalayas_uses_the_configured_country_and_terms(self):
        self.collect()
        hima = [u for u in self.urls if "himalayas" in u]
        self.assertEqual(len(hima), 1)
        self.assertIn("country=BR", hima[0])
        self.assertIn("q=data+analyst", hima[0])

    def test_a_failing_board_is_logged_not_fatal(self):
        def boom(url, accept="application/json"):
            if "remotive" in url:
                raise OSError("down")
            return json.dumps(HIMALAYAS)
        with patch.object(remote_boards, "get", boom), patch.object(remote_boards.time, "sleep"):
            kept, log = remote_boards.collect(CFG, days=14)
        self.assertTrue(any("remotive: ERROR" in line for line in log), log)
        self.assertEqual(len(kept), 1)

    def test_unknown_board_is_skipped_with_a_note(self):
        cfg = {**CFG, "remote_boards": {"boards": ["nosuchboard"]}}
        kept, log = self.collect(cfg)
        self.assertEqual(kept, [])
        self.assertIn("unknown board", log[0])


LI_PAGE = """
<li><div data-entity-urn="urn:li:jobPosting:111">
  <h3 class="base-search-card__title"> Analytics Manager </h3>
  <h4 class="base-search-card__subtitle"><a>Acme &amp; Co</a></h4>
  <span class="job-search-card__location">Sao Paulo, Brazil</span>
  <time class="job-search-card__listdate" datetime="2026-12-01">1 week ago</time>
  <a class="base-card__full-link absolute" href="https://br.linkedin.com/jobs/view/analytics-manager-111?trk=x"></a>
</div></li>
<li><div data-entity-urn="urn:li:jobPosting:222">
  <h3 class="base-search-card__title">BI Lead</h3>
</div></li>
"""


class PortalFallback(unittest.TestCase):
    def test_parse_cards(self):
        cards = portal_fallback.parse_cards(LI_PAGE)
        self.assertEqual(len(cards), 2)
        first = cards[0]
        self.assertEqual(first["title"], "Analytics Manager")
        self.assertEqual(first["company"], "Acme & Co")
        self.assertEqual(first["date"], "2026-12-01")
        self.assertEqual(first["url"], "https://br.linkedin.com/jobs/view/analytics-manager-111")
        self.assertEqual(cards[1]["url"], "https://www.linkedin.com/jobs/view/222")

    def test_first_429_stops_linkedin_for_the_run(self):
        calls = []

        def fetch(url):
            calls.append(url)
            raise urllib.error.HTTPError(url, 429, "Too Many Requests", {}, None)

        budget = portal_fallback.LinkedInBudget(max_calls=15, sleep=lambda s: None, fetch=fetch)
        log = []
        pool = portal_fallback.linkedin(["a", "b", "c"], "Brazil", budget=budget, log=log)
        self.assertEqual(pool, [])
        self.assertEqual(len(calls), 1, "no call may follow a 429")
        self.assertTrue(any("429" in line for line in log))

    def test_call_cap_is_never_exceeded(self):
        calls = []

        def fetch(url):
            calls.append(url)
            return LI_PAGE * 5  # 10 cards, so pagination continues

        budget = portal_fallback.LinkedInBudget(max_calls=3, sleep=lambda s: None, fetch=fetch)
        portal_fallback.linkedin(["a", "b", "c"], "Brazil", pages=2, budget=budget, log=[])
        self.assertEqual(len(calls), 3)

    def test_calls_are_paced(self):
        sleeps = []
        budget = portal_fallback.LinkedInBudget(max_calls=3, sleep=sleeps.append, fetch=lambda url: LI_PAGE)
        portal_fallback.linkedin(["a", "b"], "Brazil", budget=budget, log=[])
        self.assertTrue(sleeps and all(s >= 20 for s in sleeps), sleeps)

    def test_employer_boards(self):
        responses = {
            "greenhouse": {"jobs": [{"id": 9, "title": "Data Lead", "location": {"name": "Remote"},
                                     "updated_at": "2026-12-01T10:00:00", "absolute_url": "https://gh/9",
                                     "content": "&lt;p&gt;SQL&lt;/p&gt;"}]},
            "ashby": {"jobs": [{"id": "a1", "title": "Analytics Manager", "location": "Sao Paulo",
                                "isRemote": True, "publishedAt": "2026-12-02T00:00:00Z",
                                "jobUrl": "https://ashby/a1", "descriptionPlain": "Python"}]},
        }

        def fake_get(url, headers, timeout=20):
            return json.dumps(responses["greenhouse" if "greenhouse" in url else "ashby"])

        log = []
        with patch.object(portal_fallback, "get", fake_get):
            pool = portal_fallback.boards(CFG["career_boards"] + [{"ats": "lever", "board": "x"}], log)
        self.assertEqual([j["portal"] for j in pool], ["greenhouse:acme", "ashby:beta"])
        self.assertEqual(pool[0]["description"], "SQL")
        self.assertEqual(pool[1]["location"], "Sao Paulo (remote)")
        self.assertTrue(any("skipped" in line for line in log))


class Prescreen(unittest.TestCase):
    JOBS = [
        {"title": "Senior Data Analyst", "location": "Remote - LATAM", "description": "SQL and Python"},
        {"title": "Junior Data Analyst", "location": "Brazil", "description": "SQL"},
        {"title": "Product Designer", "location": "Brazil", "description": "Figma"},
        {"title": "Analytics Manager", "location": "Remote, US",
         "description": "You must be authorized to work in the United States."},
        {"title": "BI Analytics Lead", "location": "Mexico City", "description": "Advanced Spanish required"},
        {"title": "Data Lead", "location": "Germany", "description": "Lead the team"},
        {"title": "Analytics Partner", "location": "", "description": ""},
    ]

    def test_screen_applies_titles_rules_and_tags(self):
        keep, skip = prescreen.screen(self.JOBS, CFG)
        reasons = {j["title"]: j["skip_reason"] for j in skip}
        self.assertEqual(reasons["Junior Data Analyst"], "excluded title (Junior)")
        self.assertEqual(reasons["Product Designer"], "off-topic title")
        self.assertEqual(reasons["Analytics Manager"], "US work authorization required")
        self.assertEqual(reasons["BI Analytics Lead"], "Spanish required")
        kept = {j["title"]: (j["eligibility"], j["body"]) for j in keep}
        self.assertEqual(kept, {
            "Senior Data Analyst": ("eligible", True),
            "Data Lead": ("restricted", True),
            "Analytics Partner": ("unstated", False),
        })

    def test_skip_restricted_is_opt_in(self):
        _, skip = prescreen.screen(self.JOBS, CFG, skip_restricted=True)
        self.assertIn("Data Lead", {j["title"] for j in skip})

    def test_board_hint_wins_over_the_location_text(self):
        keep, _ = prescreen.screen([{"title": "Data Lead", "location": "Germany", "description": "x",
                                     "eligibility_hint": "eligible"}], CFG)
        self.assertEqual(keep[0]["eligibility"], "eligible")

    def test_cli_reads_scrape_state_output(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        (tmp / "config.json").write_text(json.dumps(CFG), encoding="utf-8")
        (tmp / "cands.json").write_text(json.dumps({"selected": self.JOBS[:2], "invalid": []}), encoding="utf-8")
        with redirect_stdout(io.StringIO()) as out:
            code = prescreen.main([str(tmp / "cands.json"), "--out", str(tmp / "s.json"),
                                   "--config", str(tmp / "config.json")])
        self.assertEqual(code, 0)
        result = json.loads((tmp / "s.json").read_text(encoding="utf-8"))
        self.assertEqual((len(result["keep"]), len(result["skip"])), (1, 1))
        self.assertIn("kept 1", out.getvalue())


if __name__ == "__main__":
    unittest.main()
