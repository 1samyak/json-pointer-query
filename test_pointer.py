import unittest
from pointer import query

class QueryTests(unittest.TestCase):
    def setUp(self):
        self.doc = {"": "blank", "a/b": {"~": [None, {"n": 7}]}, "~1": 8}

    def test_root(self):
        self.assertIs(query(self.doc, ""), self.doc)

    def test_empty_key(self):
        self.assertEqual(query(self.doc, "/"), "blank")

    def test_nested_escaped(self):
        self.assertEqual(query(self.doc, "/a~1b/~0/1/n"), 7)
        self.assertIsNone(query(self.doc, "/a~1b/~0/0"))

    def test_escape_order(self):
        self.assertEqual(query(self.doc, "/~01"), 8)

    def test_bad_escape(self):
        for ptr in ("bad", "/a~", "/a~2", "#/x"):
            with self.subTest(ptr=ptr), self.assertRaises(ValueError):
                query(self.doc, ptr)

    def test_lookup_errors(self):
        for ptr in ("/missing", "/a~1b/~0/01", "/a~1b/~0/-", "/a~1b/~0/9", "//x"):
            with self.subTest(ptr=ptr), self.assertRaises(LookupError):
                query(self.doc, ptr)

    def test_object_numeric_keys_are_literal(self):
        self.assertEqual(query({"01": 2}, "/01"), 2)

if __name__ == "__main__":
    unittest.main()
