#!/usr/bin/env python3

import socket

#Cria um socket do tipo rede e TCP
socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)


socket.bind(("localhost", 9473))
socket.listen()

conn, addr = socket.accept()
print(f"Conexão de {addr} estabelecida.")

while True:
    data = conn.recv(1024)
    if not data:
        break
    print("Nova mensagem do host %s: %s" % (addr, data.decode()))

conn.close()