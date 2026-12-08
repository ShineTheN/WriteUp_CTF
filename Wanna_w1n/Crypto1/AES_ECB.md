### Writeup ECB 
## Tóm tắt đề
Đề cho 1 file python giải mã **AES mode ECB**
- Key Format:"W1{...}"
- output:`a58fd383d77105ed4cec2ff0eb3e483dea0d8bf2d963ce6e61a7c875a8b4edea`
## Tiếp cận
Đọc source code, ta thấy
```python
key_int = secrets.randbelow(1_000_001) 
```
Key được sinh random từ 0 đến 1.000.000. Vậy ta chỉ cần brute force ngược lại từng key để xem key nào đúng.
## Code
```python
from Crypto.Cipher import AES
ct = bytes.fromhex("a58fd383d77105ed4cec2ff0eb3e483dea0d8bf2d963ce6e61a7c875a8b4edea")
for i in range(0, 1000001):
    key = i.to_bytes(16, "big")
    m = AES.new(key, AES.MODE_ECB).decrypt(ct)
    if m[0] == ord("W") and m[1] == ord("1") and m[2] == ord("{"):
        print(m)
```

### Flag
`W1{AES_1z_s0_3z_3z_3z_r1ght????}`