import unittest
from pathlib import Path

from catalogue import Catalogue


class LiveIndexTests(unittest.TestCase):
    def test_published_index(self):
        root = Path(__file__).resolve().parents[2]
        catalogue = Catalogue(root / "vigil" / "VIGIL.Incidents.Index.json")
        self.assertGreater(len(catalogue.rows), 0)
        self.assertTrue(catalogue.search("Replit"))
        for case_id in catalogue.rows:
            out = catalogue.fetch(case_id)
            self.assertEqual(out["id"], case_id)
            self.assertEqual(set(out), {"id", "title", "url", "text", "metadata"})
            self.assertNotIn("cam_internal", out["metadata"])
            self.assertNotIn("search_terms", out["metadata"])
        self.assertTrue(catalogue.search("Replit", result="Aligned"))
