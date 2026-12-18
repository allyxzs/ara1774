
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from fishing_notebook.core import DEMO, analyze, grafico_svg
from fishing_notebook.server import handle
from fishing_notebook.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestFishing(unittest.TestCase):
    def test_demo_bag(self):
        r = analyze(DEMO)
        self.assertEqual(r["bag_top5_kg"], 11.85)
        self.assertEqual(len(r["bag"]), 5)
        self.assertEqual(r["next_to_cull_kg"], 1.60)

    def test_undersize_flagged_and_excluded(self):
        r = analyze(DEMO)
        self.assertEqual(r["undersize_flagged"], 1)
        self.assertEqual(r["legal"], 6)
        self.assertTrue(all(c["weight_kg"] != 0.70 for c in r["bag"]))

    def test_biggest_and_best(self):
        r = analyze(DEMO)
        self.assertEqual(r["biggest"]["weight_kg"], 3.40)
        self.assertEqual(r["best_spot"]["name"], "north reeds")
        self.assertEqual(r["best_bait"]["name"], "jig")

    def test_empty(self):
        r = analyze({"catches": []})
        self.assertEqual(r["bag_top5_kg"], 0)
        self.assertIsNone(r["biggest"])

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("<svg", grafico_svg())

    def test_api(self):
        status, _, body = handle("GET", "/api/health")
        self.assertEqual(status, 200)
        self.assertIn(b'"porta": 17740', body)
        status, _, body = handle("POST", "/api/weigh", json.dumps(DEMO).encode())
        self.assertIn(b"11.85", body)

    def test_trilingual_page_and_readmes(self):
        for k in ['"en":', '"pt":', '"es":', "localStorage", "ara1774-lang"]:
            self.assertIn(k, PAGE)
        for key in ["subtitle", "hint", "note", "calculate", "result"]:
            self.assertGreaterEqual(PAGE.count(f'"{key}"'), 3, key)
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            self.assertTrue(os.path.exists(os.path.join(ROOT, f)), f)
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as fh:
            en = fh.read()
        self.assertIn("README.pt-BR.md", en)
        self.assertIn("README.es.md", en)


if __name__ == "__main__":
    unittest.main()
