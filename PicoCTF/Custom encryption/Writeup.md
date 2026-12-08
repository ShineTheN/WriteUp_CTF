# Writeup Custom encryption

## Tóm tắt đề
Cho 2 file `enc_flag` 
```
a = 87
b = 22
cipher is: [179136, 437888, 1413184, 1671936, 19904, 1731648, 378176, 1373376, 318464, 835968, 0, 1652032, 417984, 99520, 1353472, 0, 437888, 1711744, 19904, 1234048, 477696, 537408, 119424, 119424, 338368, 119424, 517504, 238848, 497600, 457792, 338368, 99520, 119424, 0]
```
và `custom_encryption.py`
```python
from random import randint
import sys


def generator(g, x, p):
    return pow(g, x) % p


def encrypt(plaintext, key):
    cipher = []
    for char in plaintext:
        cipher.append(((ord(char) * key*311)))
    return cipher


def is_prime(p):
    v = 0
    for i in range(2, p + 1):
        if p % i == 0:
            v = v + 1
    if v > 1:
        return False
    else:
        return True


def dynamic_xor_encrypt(plaintext, text_key):
    cipher_text = ""
    key_length = len(text_key)
    for i, char in enumerate(plaintext[::-1]):
        key_char = text_key[i % key_length]
        encrypted_char = chr(ord(char) ^ ord(key_char))
        cipher_text += encrypted_char
    return cipher_text


def test(plain_text, text_key):
    p = 97
    g = 31
    if not is_prime(p) and not is_prime(g):
        print("Enter prime numbers")
        return
    a = randint(p-10, p)
    b = randint(g-10, g)
    print(f"a = {a}")
    print(f"b = {b}")
    u = generator(g, a, p)
    v = generator(g, b, p)
    key = generator(v, a, p)
    b_key = generator(u, b, p)
    shared_key = None
    if key == b_key:
        shared_key = key
    else:
        print("Invalid key")
        return
    semi_cipher = dynamic_xor_encrypt(plain_text, text_key)
    cipher = encrypt(semi_cipher, shared_key)
    print(f'cipher is: {cipher}')


if __name__ == "__main__":
    message = sys.argv[1]
    test(message, "trudeau")
```
## Tiếp cận
Bài này khá dễ chỉ cần đọc hiểu code và làm ngược lại

## Script
```python
p = 97
g = 31
a = 87
b = 22
v = pow(g, b) % p 
key = pow(v, a) % p
cipher = [179136, 437888, 1413184, 1671936, 19904, 1731648, 378176, 1373376, 318464, 835968, 0, 1652032, 417984, 99520, 1353472, 0, 437888, 1711744, 19904, 1234048, 477696, 537408, 119424, 119424, 338368, 119424, 517504, 238848, 497600, 457792, 338368, 99520, 119424, 0]

for i, val in enumerate(cipher):
    cipher[i] = val // 311 // 64

def Decrypt(cipher_text, text_key):
    plaintext = ""
    key_len = len(text_key)
    for i, cipchar in enumerate(cipher_text):
        key_char = text_key[i % key_len]
        plaintext += chr(cipchar ^ ord(key_char))
    return plaintext[::-1]

print(Decrypt(cipher, "trudeau"))
```
