import socket
from datetime import datetime
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

HOST = "127.0.0.1"
PORT = 5000

KEY = b"1234567890abcdef"

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print(f"Server AES aktif pada {HOST}:{PORT}")
print("Menunggu koneksi client...")

conn, addr = server.accept()

print("\nClient terhubung")
print(f"IP Client   : {addr[0]}")
print(f"Port Client : {addr[1]}")


data = conn.recv(4096)

nonce = data[:12]
ciphertext = data[12:]

aesgcm = AESGCM(KEY)

try:
    plaintext = aesgcm.decrypt(
        nonce,
        ciphertext,
        None
    )

    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print(f"Waktu Terima : {waktu}")
    print(f"Ciphertext   : {ciphertext.hex()}")
    print(f"Pesan Asli   : {plaintext.decode()}")

except Exception as e:
    print("Dekripsi gagal!")
    print(e)

conn.close()
server.close()