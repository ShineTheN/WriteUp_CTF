# Write-up Shared Secrets
## Đề bài 
- Cho 1 file source python như sau 
```python
import os
import sys

from Crypto.Util.number import getPrime
from random import randint

# Public parameters
g = 2
p = getPrime(1048)

# Server's secret
a = randint(2, p-2)
A = pow(g, a, p)

# Client secret
b = randint(2, p-2)

B = pow(g, b, p)

# Shared key
shared = pow(A, b, p)

# Encrypt flag
flag = b"academy{...}"
enc = bytes([x ^ (shared % 256) for x in flag]).decode()

# Write challenge info
#
# You were handed message.txt alongside this script, and this writes that same
# name. Running it here would overwrite the file you have to solve with a fresh
# transcript over the redacted flag above -- a different p and b, and nothing to
# recover. So refuse rather than clobber.
if os.path.exists("message.txt"):
    sys.exit("message.txt already exists here -- that is the file you were given, "
             "and running this would overwrite it. Move it aside first, or run "
             "this somewhere else.")

with open("message.txt", "w") as f:
    f.write(f"g = {g}\n")
    f.write(f"p = {p}\n")
    f.write(f"A = {A}\n")
    f.write(f"b = {b}\n")
    f.write(f"enc = {enc.hex()}\n")
```
và một file message nội dung như sau
```
g = 2
p = 2145321271368762603109368281068901863057920430686244838680943803686084982191431380882751960074075303634188521097409123807735825768081836679766652776844695974321842685262658985995721561125725799315096255838972736446052295081735044555740238902064575290346513159227816093492744414622581004346156503174602882444846777607
A = 85841679821316185176510217540374787910617937121996371280787993961302612118583512408006926302837093963400088083507204043726190743741256068961711826803091702032869674485098509200462418617206677392227538038429508972552415839722721204727756264643225087592751608914981619684381335479660745494274582368438318625660898716
b = 754367239667829665929306554646797966628812257493888916847188353235739149112713860169499396745795576012482115028598706226284915273517220329639404222927667752084760248912860274058539305948473139903230697905081933228057441138891801529356672350338617082362712469705681122566301235070824860406217225054390955765962776994
enc = 0a080a0f0e0612100f033418580819581f34525a580f0f0f5c5e16
```
## Tiếp cận
Quan sát source code, ta dễ dàng thấy được một dòng quan trọng để mã hóa flag ban đầu
```python
# Encrypt flag
flag = b"academy{...}"
enc = bytes([x ^ (shared % 256) for x in flag]).decode()
```
Mà ta đã có enc trong message, biến `enc` chỉ trong đây chỉ đơn giản là xor từng byte với một biến `shared` không biết nhưng ta biết nó bị giới hạn từ 0 đến 255. 
## Solve
Do đó, ta chỉ cần brute-force để tìm ra được flag khi chưa được mã hóa.
## Script
```python
enc = bytes.fromhex('0a080a0f0e0612100f033418580819581f34525a580f0f0f5c5e16')
for k in range(256):
    out = bytes(b ^ k for b in enc)
    if all(32 <= c <= 126 for c in out) and chr(out[0]) == 'a':
        print(out.decode())
```

