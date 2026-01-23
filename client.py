#!/usr/bin/env python3

import socket

#Cria um socket do tipo rede e TCP
socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#Conecto no socket server
socket.connect(("localhost", 9473))

while True:
    message = input("Digite a mensagem para enviar ao servidor: ")
    socket.send(message.encode())