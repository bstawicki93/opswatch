import socket

def tcp_checker(host: str, port: int) -> str:
    addr = (host, port)
    try:
        connection_one = socket.create_connection(addr, timeout=3)
       
    except OSError as e:
        print(f"(kod {e.errno}): {e.strerror}")
        return "DOWN"

    else:
        connection_one.close()
        return "UP"

    finally:
        print ("Zakończono sprawdzanie dostępności")
        
ex1 = tcp_checker("example.com", 443)
print(ex1)

ex2 = tcp_checker("localhost", 1)
print(ex2)

ex3 = tcp_checker("nieistniejacy.invalid", 443)
print(ex3)


