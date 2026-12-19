import hashlib
import unittest

from prepare_cms_intake import (ROOT, POST_IDS, STRUCTURAL_IDS, CROSSWALK, CROSSWALK_BLOB,
                               prepare, portable_body, read_verified, resolve_link)


class IntakeTest(unittest.TestCase):
    def test_exact_deterministic_inventory(self):
        pack = prepare()
        self.assertEqual(pack, prepare())
        self.assertEqual([p["id"] for p in pack["posts"]], POST_IDS)
        self.assertEqual([p["id"] for p in pack["structural_pages"]], STRUCTURAL_IDS)
        self.assertFalse(pack["cms_admitted"])
        self.assertFalse(pack["release_approved"])
        self.assertGreater(sum(p["rewritten_relative_links"] for p in pack["posts"]), 0)
        for p in pack["posts"]:
            patch = p["save_fields"]
            self.assertIn("> Editorial draft", patch["body_markdown"])
            self.assertEqual(p["body_sha256"], hashlib.sha256(patch["body_markdown"].encode()).hexdigest())
            self.assertNotIn("expected_version_id", patch)
            self.assertEqual(patch["internal_links"], [])
            self.assertIsNone(patch["cover_asset_id"])
            self.assertIsNone(patch["publication"]["canonical_url"])
            for key in ("featured", "listed", "robots_index", "robots_follow"):
                self.assertIs(patch["publication"][key], False)

    def test_pinned_crosswalk(self):
        self.assertTrue(read_verified(ROOT, CROSSWALK, CROSSWALK_BLOB))
        with self.assertRaises(ValueError):
            read_verified(ROOT, CROSSWALK, "0" * 40)

    def test_link_normalization(self):
        source = "docs/editorial/v1/BS-E01.md"
        text = "[next](BS-E02.md) [DOI](https://doi.org/10.1016/S0951-8320(99)00067-8)"
        body, count = portable_body(ROOT, source, text)
        self.assertEqual(count, 1)
        self.assertIn("/docs/editorial/v1/BS-E02.md)", body)
        self.assertIn("[DOI](https://doi.org/10.1016/S0951-8320(99)00067-8)", body)
        for href in ("../../../.git/config", "https://user:pass@example.org", "http://example.org", "/other/"):
            with self.subTest(href=href), self.assertRaises(ValueError):
                resolve_link(ROOT, source, href)

    def test_non_link_rewrite_rejected(self):
        with self.assertRaises(ValueError):
            portable_body(ROOT, "docs/editorial/v1/BS-E01.md", "\x60[next](BS-E02.md)\x60")


if __name__ == "__main__":
    unittest.main()
