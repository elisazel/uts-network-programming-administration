import socket
from datetime import datetime

HOST = "127.0.0.1"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print(f"Server aktif pada {HOST}:{PORT}")
print("Menunggu koneksi client...")

conn, addr = server.accept()

print("\nClient terhubung")
print(f"IP Client   : {addr[0]}")
print(f"Port Client : {addr[1]}")

data = conn.recv(1024)

waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print(f"Waktu Terima : {waktu}")
print(f"Pesan        : {data.decode()}")

conn.close()
server.close()