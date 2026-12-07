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


dict = {
    'MUS-4512': 'Music',
    'GAME-908': 'Gaming',
    'ART-337': 'Arts',
    'JEWL-625': 'Jewelry',
    'BEAU-114': 'Beauty'
}
host, port = sys.argv[1], int(sys.argv[2])
neptun, azonosito = b"EZQDD1", b"8W65JHONAWWRIGC"

uzenet = struct.Struct("6s 15s")
valasz = struct.Struct("10s")
uzenet2 = struct.Struct("6s 12s")
kat = struct.Struct("12s")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((host, port))
    s.sendall(uzenet.pack(neptun, azonosito))

    termekkod = valasz.unpack(recv_exact(s, valasz.size))
    # print(termekkod)

    #print(f"Termékkód: {termekkod.rstrip(b"\x00").decode()}")

    kategoria = dict[termekkod[0].rstrip(b"\x00").decode()]
    
    s.sendall(uzenet2.pack(neptun, kat.pack(kategoria.encode())))

    termekkod2 = valasz.unpack(recv_exact(s, valasz.size))