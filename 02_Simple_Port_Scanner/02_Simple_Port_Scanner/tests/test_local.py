"""Check local inventory without reading real operating system data."""
from importlib.util import find_spec
from types import SimpleNamespace
from unittest.mock import patch
import unittest
from src.project import local_inventory


@unittest.skipUnless(find_spec("psutil"), "Optional psutil is not installed")
class InventoryTests(unittest.TestCase):
    def test_listeners(self):
        import psutil
        record = SimpleNamespace(status=psutil.CONN_LISTEN,
                                 laddr=SimpleNamespace(ip="127.0.0.1", port=4321))
        with patch.object(psutil, "net_connections", return_value=[record]):
            self.assertEqual(local_inventory()["listeners"], 1)
