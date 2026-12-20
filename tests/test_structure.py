import importlib
import unittest


class PackageStructureTests(unittest.TestCase):
    def test_packages_are_importable(self):
        for package in ("ai", "research", "experiments"):
            with self.subTest(package=package):
                importlib.import_module(f"consciousness_transfer.{package}")


if __name__ == "__main__":
    unittest.main()
