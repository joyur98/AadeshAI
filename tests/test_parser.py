import unittest

from aadesh.parser import parse


class ParserTest(unittest.TestCase):
    def test_open(self):
        self.assertEqual(parse("open chrome"), {"name": "open_app", "args": {"app": "chrome"}})

    def test_search(self):
        self.assertEqual(parse("search for cats")["args"]["query"], "cats")

    def test_screenshot(self):
        self.assertEqual(parse("take a screenshot")["name"], "screenshot")

    def test_unknown(self):
        self.assertIsNone(parse("do a backflip"))


if __name__ == "__main__":
    unittest.main()
