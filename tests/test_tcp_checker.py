from unittest.mock import patch
from tcp_checker import tcp_checker
import pytest

def test_tcp_checker_success():
    with patch("tcp_checker.socket.create_connection") as mock_connection:
                
        result = tcp_checker("example.com", 443)
        assert result == "UP"

def test_tcp_checker_failed():
    with patch("tcp_checker.socket.create_connection") as mock_connection:
        mock_connection.side_effect = OSError(111, "Connection refused")

        result = tcp_checker("example.com", 443)
        assert result == "DOWN"

def test_tcp_checker_timeout():
    with patch("tcp_checker.socket.create_connection") as mock_connection:
        mock_connection.side_effect = TimeoutError(110, "timeout")

        result = tcp_checker("example.com", 443)
        assert result == "DOWN"

def test_tcp_checker_invalid_port():
    with patch("tcp_checker.socket.create_connection") as mock_connection:      
        with pytest.raises(ValueError):
            tcp_checker("example.com", 70000)
        mock_connection.assert_not_called()

def test_tcp_checker_connection_arguments():
    with patch("tcp_checker.socket.create_connection") as mock_connection:
       
        tcp_checker("example.com", 443)

        mock_connection.assert_called_once_with(
            ("example.com", 443), timeout=3
        )
        

