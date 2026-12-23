from unittest.mock import patch
from tcp_checker import tcp_checker

def test_tcp_checker_success():
    with patch("tcp_checker.socket.create_connection") as mock_connection:
                
        result = tcp_checker("example.com", 443)
        assert result == "UP"
