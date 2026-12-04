import unittest
from unittest.mock import patch

from port_checker import check_port


class PortCheckerTests(unittest.TestCase):
    def test_invalid_port_zero(self):
        with self.assertRaises(ValueError):
            check_port("127.0.0.1", 0)

    def test_invalid_port_above_range(self):
        with self.assertRaises(ValueError):
            check_port("127.0.0.1", 65536)

    def test_empty_host_rejected(self):
        with self.assertRaises(ValueError):
            check_port("  ", 80)

    def test_non_positive_timeout_rejected(self):
        with self.assertRaises(ValueError):
            check_port("localhost", 80, 0)

    @patch("port_checker.socket.create_connection")
    def test_open_when_connection_succeeds(self, mock_connect):
        mock_connect.return_value.__enter__.return_value = None
        result = check_port("localhost", 80)
        self.assertEqual(result["status"], "OPEN")

    @patch("port_checker.socket.create_connection")
    def test_closed_when_connection_refused(self, mock_connect):
        mock_connect.side_effect = ConnectionRefusedError()
        result = check_port("localhost", 80)
        self.assertEqual(result["status"], "CLOSED")

    @patch("port_checker.socket.create_connection")
    def test_timeout_is_not_reported_as_closed(self, mock_connect):
        mock_connect.side_effect = TimeoutError()
        result = check_port("localhost", 80)
        self.assertEqual(result["status"], "FILTERED_OR_UNREACHABLE")


if __name__ == "__main__":
    unittest.main()
