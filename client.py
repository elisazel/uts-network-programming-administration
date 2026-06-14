import socket

SERVER_IP = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((SERVER_IP, PORT))

pesan = input("Masukkan pesan: ")

client.send(pesan.encode())

print("Pesan berhasil dikirim.")

client.close()