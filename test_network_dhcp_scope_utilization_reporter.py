import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unittest
from main import load_scopes, status


class TestNetworkDhcpScopeUtilizationReporter(unittest.TestCase):
    def test_full_at_95(self):
        self.assertEqual(status(95), "FULL")
        self.assertEqual(status(100), "FULL")

    def test_high_at_85(self):
        self.assertEqual(status(85), "HIGH")
        self.assertEqual(status(94), "HIGH")

    def test_ok_below_85(self):
        self.assertEqual(status(84), "OK")
        self.assertEqual(status(0), "OK")

    def test_percent_rounded(self):
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("scope,network,total_addresses,leased_addresses\nS,10.0.0.0/24,254,240\n")
            path = f.name
        scopes, _ = load_scopes(path)
        self.assertEqual(scopes[0]["percent"], 94)
        os.unlink(path)

    def test_zero_total_scope_skipped(self):
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("scope,network,total_addresses,leased_addresses\nS,10.0.0.0/24,0,0\nT,10.0.1.0/24,100,10\n")
            path = f.name
        scopes, skipped = load_scopes(path)
        self.assertEqual(len(scopes), 1)
        self.assertEqual(skipped, 1)
        os.unlink(path)


if __name__ == "__main__":
    unittest.main()
