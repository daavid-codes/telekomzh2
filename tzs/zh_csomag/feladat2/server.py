import select
import socket
import struct
import sys
from collections import defaultdict

port = int(sys.argv[1])

keres = struct.Struct("4s 12s i")
valasz = struct.Struct("30s") # ???

projs = {} 

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("", port))
server.listen()

pufferek = {}

while True:
    olvashato, _, _ = select.select([server, *pufferek], [], [])
    for s in olvashato:
        if s is server:
            kliens, _ = server.accept()
            pufferek[kliens] = b""
            continue

        data = s.recv(1024)
        if not data:
            del pufferek[s]
            s.close()
            continue

        pufferek[s] += data
        while len(pufferek[s]) >= keres.size:
            uzenet, pufferek[s] = pufferek[s][:keres.size], pufferek[s][keres.size:]
            cmd, project, ora = keres.unpack(uzenet)
            cmd = cmd.rstrip(b"\x00")
            project = project.rstrip(b"\x00")

            if cmd == b"OPEN":
                print("OPEN Kérés érkezett", project, ora)
                projs[project] = int(ora)
                eredmeny = f"Project {project.decode()} opened"
            elif cmd == b"WORK":
                print("WORK Kérés érkezett", project, ora)
                projs[project] = int(projs[project]) + int(ora)
                eredmeny = f"{project.decode()} received {ora} hours"
            elif cmd == b"CORR":
                print("CORR Kérés érkezett", project, ora)
                projs[project] = int(projs[project]) - int(ora)
                eredmeny = f"{project.decode()} corrected by {ora} hours"
            elif cmd == b"BEST":
                print("BEST Kérés érkezett", project, ora)
                legnagyobb_kulcs = max(projs, key=projs.get)
                eredmeny = f"Leading project: {legnagyobb_kulcs.decode()}" # .decode() ha a kulcs bájtsorozat

            s.sendall(eredmeny.encode('utf-8'))
