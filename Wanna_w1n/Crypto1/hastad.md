# Writeup RSA

## Tóm tắt đề
Đề cho 2 file: `output.txt` và 1 file python:
- `output.txt` cho 7 bộ $(c, e, n)$ với $e = 3$.
- file python sử dụng RSA để mã hóa message.
## Tiếp cận 
- Trong RSA, khi $e = 3$, ta có một cách tìm ra message khi m nhỏ, là lấy thẳng căn bậc 3 của m với điều kiện $m^3 < n$.
- Các m trong đây chưa hẳn là một số lập phương để khai căn bậc 3 ra số nguyên tròn. Do đó, lấy căn bậc ba trực tiếp từ từng ciphertext thường không khôi phục được $m$.
## Solve
### Áp dụng định lý thặng dư trung hoa
Theo RSA, bài đang có:
$$
\begin{cases}
c_1\equiv m^3\pmod{n_1}\\
c_2\equiv m^3\pmod{n_2}\\
c_3\equiv m^3\pmod{n_3}
\end{cases}
$$
Định lý thặng dư trung hoa (hàm crt) sẽ giúp ta tìm nghiệm với điều kiện $m^3<n_1n_2n_3$:

$$
C \equiv m^3 \pmod{n_1 n_2 n_3}
$$
### Khôi phục lại message ban đầu
Do đó ta sẽ tìm được m bằng cách lấy căn bậc ba:
$$
m=\sqrt[3]{C}
$$
Sau đó chuyển số nguyên $m$ trở lại dạng bytes để đọc message ban đầu.
*Lưu ý: Có thể sử dụng 3+ cyphertext nếu muốn, nhưng 3 bộ là lượng tối thiểu theo cách tấn công với $e=3$
Số nhóm cần thử là:

$$
\binom{7}{3}=\frac{7!}{3!4!}=35
$$

### Code
```python
from pathlib import Path
from itertools import combinations
from sympy.ntheory.modular import crt
from sympy import integer_nthroot
from Crypto.Util.number import long_to_bytes

out = Path("output.txt").read_text()
n, c = [], []
for l in out.splitlines():
    if "=" not in l:
        continue
    key, val = l.split("=", 1)
    if key.strip() == "n":
        n.append(int(val.strip()))
    elif key.strip() == "c":
        c.append(int(val.strip()))
for com in combinations(range(7), 3):
    ns, cs = [], []
    for i in com:
        ns.append(n[i])
        cs.append(c[i])
    C, N = crt(ns, cs)
    m, ok = integer_nthroot(C, 3)
    if ok:
        print(long_to_bytes(m))
```
## Flag
`crypto{1f_y0u_d0nt_p4d_y0u_4r3_Vuln3rabl3}`