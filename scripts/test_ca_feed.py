from pathlib import Path
import unittest

from ca_feed import ET, observe


class ServedListing(unittest.TestCase):
    def setUp(self):
        self.root = ET.parse(Path("fastcrw-aio.xml")).getroot()
        self.app = {field.tag: field.text for field in self.root}
        self.app["Config"] = [
            {"@attributes": f.attrib.copy()} for f in self.root.findall("Config")
        ]
        self.feed = {"applist": [self.app], "last_updated_timestamp": 100000}

    def test_source_and_freshness(self):
        self.assertEqual(observe(self.root, self.feed, 100001), "Matched")
        self.assertNotEqual(observe(self.root, self.feed, 200001), "Matched")
        self.app["Repository"] = "other/image"
        self.assertIn("Repository", observe(self.root, self.feed, 100001))
        self.app["TemplateURL"] = "https://example.org"
        self.assertIn("unique", observe(self.root, self.feed, 100001))

    def test_ambiguity_and_partial_propagation(self):
        self.app["Config"][0]["@attributes"]["Description"] = "old"
        self.app["Changes"] = "old"
        self.assertIn("Changes, Config", observe(self.root, self.feed, 100000))
        self.feed["applist"].append(self.app)
        self.assertIn("unique", observe(self.root, self.feed, 100000))
