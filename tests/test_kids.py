import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from traveling_kids import core  # noqa: E402
from traveling_kids.server import health  # noqa: E402
from traveling_kids.web import DICIONARIOS, page  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTest(unittest.TestCase):
    def test_demo_deterministic(self):
        self.assertEqual(core.plan_text(core.demo_plan()), core.plan_text(core.demo_plan()))
        self.assertEqual(len(core.demo_plan()["items"]), 5)

    def test_max_stretch_by_age(self):
        self.assertEqual(core.max_stretch(2), 60)
        self.assertEqual(core.max_stretch(5), 90)
        self.assertEqual(core.max_stretch(8), 120)
        self.assertEqual(core.max_stretch(12), 150)

    def test_demo_longest_stretch(self):
        p = core.demo_plan()
        self.assertEqual(p["summary"][0]["value"], "160 min")
        self.assertEqual(p["summary"][1]["value"], "2")

    def test_long_stretch_flagged_for_toddler(self):
        data = dict(core.DEMO, childAge=2)
        p = core.plan(data)
        self.assertIn("long_stretch", [a["code"] for a in p["alerts"]])

    def test_hungry_gap_flagged(self):
        data = {"start": "08:00", "childAge": 8, "snackEveryMin": 60, "items": [
            {"name": "Ride", "travelMin": 100, "stayMin": 20, "snack": False,
             "screen": False, "napFriendly": True}]}
        p = core.plan(data)
        self.assertIn("hungry_gap", [a["code"] for a in p["alerts"]])

    def test_empty_rejected(self):
        with self.assertRaises(ValueError):
            core.plan({"start": "08:00", "items": []})

    def test_grafico_deterministic(self):
        g = core.grafico(core.demo_plan())
        self.assertEqual(g, core.grafico(core.demo_plan()))
        self.assertTrue(g.startswith("<svg") and "#f472b6" in g)

    def test_health(self):
        self.assertEqual(health(), {"ok": True, "agente": "ara1834", "porta": 18340})


class I18nTest(unittest.TestCase):
    def test_dictionary_key_sets_match(self):
        en = set(DICIONARIOS["en"])
        self.assertEqual(set(DICIONARIOS["pt"]), en)
        self.assertEqual(set(DICIONARIOS["es"]), en)

    def test_page_selector_and_storage(self):
        html = page()
        for needle in ("localStorage", 'data-lang="en"', 'data-lang="pt"', 'data-lang="es"'):
            self.assertIn(needle, html)

    def test_readmes_link_each_other(self):
        links = {"README.md": ["README.pt-BR.md", "README.es.md"],
                 "README.pt-BR.md": ["README.md", "README.es.md"],
                 "README.es.md": ["README.md", "README.pt-BR.md"]}
        for name, others in links.items():
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                text = fh.read()
            for other in others:
                self.assertIn("(" + other + ")", text)


if __name__ == "__main__":
    unittest.main()
