# UTS Network Programming & Administration

## Implementasi Client-Server dengan AES-128 GCM

### Deskripsi

Project ini merupakan implementasi komunikasi client-server menggunakan Python Socket Programming. Program dibuat dalam dua versi:

1. **Plaintext Communication**

   * `client.py`
   * `server.py`

   Pada versi ini pesan dikirim dalam bentuk plaintext sehingga isi pesan dapat langsung dibaca pada proses transmisi jaringan.

2. **AES-128 GCM Communication**

   * `client_aes.py`
   * `server_aes.py`

   Pada versi ini pesan dienkripsi menggunakan algoritma AES-128 GCM sebelum dikirim melalui jaringan. Dengan demikian data yang ditransmisikan tidak dapat dibaca secara langsung tanpa proses dekripsi dan kunci yang sesuai.

---

## Teknologi yang Digunakan

* Python 3
* Socket Programming
* Cryptography Library
* AES-128 GCM Encryption

---

## Instalasi

Install library yang dibutuhkan:

```bash
pip install cryptography
```

---

## Menjalankan Program

### Versi Plaintext

Jalankan server:

```bash
python server.py
```

Jalankan client:

```bash
python client.py
```

---

### Versi AES-128 GCM

Jalankan server:

```bash
python server_aes.py
```

Jalankan client:

```bash
python client_aes.py
```

---

## Hasil Pengujian

### Plaintext

Pesan yang dikirim dapat langsung dibaca pada Wireshark karena tidak menggunakan mekanisme enkripsi.

### AES-128 GCM

Pesan yang dikirim telah dienkripsi sehingga data yang terlihat pada Wireshark berupa ciphertext dan tidak dapat dibaca secara langsung.

---

## Author

Zelda Mafa
UTS Network Programming & Administration
