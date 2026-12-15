# Script 12 – Multiple Server Health Checker

# Real-world scenario: Monitor multiple production servers and check whether their SSH service ports are accessible.


import socket
from concurrent.futures import ThreadPoolExecutor

SERVERS = [
    ("192.168.1.10", 22),
    ("192.168.1.11", 22),
    ("192.168.1.12", 22),
]

def check_server(server):
    
    host, port = server

    try:
        with socket.create_connection(
             (host, port),
             timeout=3
        ):

    except OSError as error:
        return f"[DOWN] {host}:{port} - {error}"

with ThreadPoolExecutor(max_worker=10) as executor:

     results = executor.map(check_server, SERVERS)

     for result in results:
         print(result)




