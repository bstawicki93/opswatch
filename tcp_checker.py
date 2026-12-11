import socket
from port_validator import validate_port

def tcp_checker(host: str, port: int) -> str:
    validate_port(port)
    addr = (host, port)
    try:
        with socket.create_connection(addr, timeout=3) as connection_one:
            return "UP"
                  
    except OSError as e:
        print(f"(kod {e.errno}): {e.strerror}")
        return "DOWN"

    finally:
        print ("Zakończono sprawdzanie dostępności")

if __name__ == "__main__":        
    ex1 = tcp_checker("example.com", 443)
    print(ex1)

    ex2 = tcp_checker("localhost", 1)
    print(ex2)

    ex3 = tcp_checker("nieistniejacy.invalid", 443)
    print(ex3)