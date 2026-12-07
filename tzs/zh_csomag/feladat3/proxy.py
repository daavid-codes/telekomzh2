import select
import socket
import struct
import sys


def recv_exact(sock, size):
    data = b""
    while len(data) < size:
        more = sock.recv(size - len(data))
        if not more:
            raise EOFError("Socket closed before receiving all data")
        data += more
    return data


port, tcp_port, udp_port = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
szerver = ("localhost", tcp_port)

kliens_uzenet = struct.Struct("30s")
szerver_uzenet = struct.Struct("5s 20s")

proxy = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
proxy.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
proxy.bind(("", port))
proxy.listen()


pufferek = {}

while True:
    olvashato, _, _ = select.select([proxy, *pufferek], [], [])
    for s in olvashato:
        if s is proxy:
            kliens, _ = proxy.accept()
            pufferek[kliens] = b""
            continue

        data = s.recv(100)
        if not data:
            del pufferek[s]
            s.close()
            continue

        pufferek[s] += data
        while len(pufferek[s]) >= kliens_uzenet.size:
            uzenet = kliens_uzenet.unpack(recv_exact(s, kliens_uzenet.size))
            
            if(len(uzenet) <= 10):
                print(f"Az üzenet hossza {len(uzenet)}, UDP szerver felé továbbítás...")
            else:
                print(f"Az üzenet hossza {len(uzenet)}, TCP szerver felé továbbítás...")

            #s.sendall(eredmeny.encode('utf-8'))