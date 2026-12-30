import unittest

from app import add_numbers, health


class TestApp(unittest.TestCase):
    def test_health_is_ok(self):
        data = health()
        self.assertEqual(data["status"], "ok")
        self.assertTrue(data["version"])

    def test_add_numbers(self):
        self.assertEqual(add_numbers(2, 3)["result"], 5)
        self.assertEqual(add_numbers(-1.5, 1.5)["result"], 0)


if __name__ == "__main__":
    unittest.main()
