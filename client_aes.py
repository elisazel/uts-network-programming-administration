import socket
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

SERVER_IP = "127.0.0.1"
PORT = 5000

# AES-128 = 16 byte key
KEY = b"1234567890abcdef"

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((SERVER_IP, PORT))

pesan = input("Masukkan pesan: ")

aesgcm = AESGCM(KEY)

# nonce 12 byte
nonce = os.urandom(12)

ciphertext = aesgcm.encrypt(
    nonce,
    pesan.encode(),
    None
)

payload = nonce + ciphertext

client.send(payload)

print("\nPesan berhasil dienkripsi dan dikirim")
print("Ciphertext:")
print(ciphertext.hex())

client.close()