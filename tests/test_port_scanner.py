"""
Unit tests for PortScanner class.
ST5062CEM – Programming and Algorithm 2
"""

import unittest
from scanner.port_scanner import PortScanner


class TestPortScanner(unittest.TestCase):
    """
    Test suite for PortScanner class methods.
    """

    def setUp(self):
        """
        Set up test fixtures before each test method.
        """
        # Use localhost as test target with short timeout for faster tests
        self.scanner = PortScanner("127.0.0.1", timeout=0.5)

    def test_scan_ports_returns_list(self):
        """
        Test that scan_ports() returns a list of PortResult objects.
        """
        # Test scanning a small port range
        results = self.scanner.scan_ports(80, 82)
        
        # Assert that results is a list
        self.assertIsInstance(results, list)
        
        # Assert that all items in the list are PortResult objects
        from scanner.port_result import PortResult
        for result in results:
            self.assertIsInstance(result, PortResult)
        
        # Assert correct number of ports scanned
        self.assertEqual(len(results), 3)

    def test_scan_ports_invalid_range_start_port_too_low(self):
        """
        Test that scan_ports() raises ValueError for start port < 1.
        """
        with self.assertRaises(ValueError):
            self.scanner.scan_ports(0, 10)

    def test_scan_ports_invalid_range_end_port_too_high(self):
        """
        Test that scan_ports() raises ValueError for end port > 65535.
        """
        with self.assertRaises(ValueError):
            self.scanner.scan_ports(1, 65536)

    def test_scan_ports_invalid_range_start_greater_than_end(self):
        """
        Test that scan_ports() raises ValueError when start > end.
        """
        with self.assertRaises(ValueError):
            self.scanner.scan_ports(100, 50)

    def test_scan_ports_threaded_returns_list(self):
        """
        Test that scan_ports_threaded() returns a list of PortResult objects.
        """
        # Test scanning a small port range with threading
        results = self.scanner.scan_ports_threaded(80, 82, thread_count=3)
        
        # Assert that results is a list
        self.assertIsInstance(results, list)
        
        # Assert that all items in the list are PortResult objects
        from scanner.port_result import PortResult
        for result in results:
            self.assertIsInstance(result, PortResult)
        
        # Assert correct number of ports scanned
        self.assertEqual(len(results), 3)

    def test_scan_ports_threaded_invalid_range_start_port_too_low(self):
        """
        Test that scan_ports_threaded() raises ValueError for start port < 1.
        """
        with self.assertRaises(ValueError):
            self.scanner.scan_ports_threaded(0, 10, thread_count=5)

    def test_scan_ports_threaded_invalid_range_end_port_too_high(self):
        """
        Test that scan_ports_threaded() raises ValueError for end port > 65535.
        """
        with self.assertRaises(ValueError):
            self.scanner.scan_ports_threaded(1, 65536, thread_count=5)

    def test_scan_ports_threaded_invalid_range_start_greater_than_end(self):
        """
        Test that scan_ports_threaded() raises ValueError when start > end.
        """
        with self.assertRaises(ValueError):
            self.scanner.scan_ports_threaded(100, 50, thread_count=5)


if __name__ == "__main__":
    unittest.main()
