# Writeup Old-calcutor Securinets
## Tóm tắt đề
Đề cho server tương tác. Để lấy flag ta phải pass 16 round. Mỗi round, server cho ta 2 dãy $x[0..99]$, và $y[0..99]$, ta phải tìm được giá trị $y_k$ với $k$ là một số bất kì đề cho.

Đề còn cho ta file `README.md` hướng dẫn cách giao tiếp với server bằng json
```
Interacting with the Server

To interact with the server, send a JSON request in one of the formats below. Specify the `operation`, the `source` array(s), the indices, a `const` (if applicable), and the `destination` array and index where the result is stored.
x,y are table with size of 100
```json
// Add x[2]=x[0]*x[1]
{"operation":"add","source":["x","x"],"source_index1":0,"source_index2":1,"destination":"x","dest_index":2}

// Multiply y[2]=x[0]*y[1]
{"operation":"mult","source":["x","y"],"source_index1":0,"source_index2":1,"destination":"y","dest_index":2} 


// Add constant y[2]=x[0]+10
{"operation":"add_const","source":"x","index":0,"const":10,"destination":"y","dest_index":1}

// Multiply constant x[5]=y[1]+5
{"operation":"mult_const","source":"y","index":1,"const":5,"destination":"x","dest_index":5}
# Submiting 
```json
# Submit to get the value of x (input) or y (output) in the chosen index

'{"operation": "submit", "source": "x", "index": 0}'
```
## Tiếp cận
Sau khi mày mò kết nối server thử đi thử lại nhiều lần, ta biết cách server hoạt động như sau:
- Mỗi round random lại $(a, b)$ và 2 dãy $x[0..99]$, và $y[0..99]$
- Ta có thể thực hiện các phép tính cộng trừ nhân chia giữa $x_i$, $y_i$, và các hằng số vô hạn lần
- Cuối mỗi round chọn một index($i$) để submit giá trị $x_i$ hoặc $y_i$ khi ta submit được thì ta chỉ biết được mỗi giá trị đó. (không thể submit các giá trị lớn hơn $255$)
- Ngoài ra một lần test tôi phát hiện ra y có 12 bits chứ không hẳn là 1 byte như bài nói.

```json
{"operation":"submit","source":"y","index":0}
→ {"error": "Value at y[0] is 12 bits, which cannot be represented as 8-bit:"}
```
Mình random một vài trường hợp, và chọn được vài trường hợp sau(các giá trị $y_k$ la server trả về sau khi nhập sai answer)

Test1_chonloc: $k = 154, y_k = 2009$

Test2_chonloc: $k = 242, y_k = 3160$

Test3_chonloc: $k = 210, y_k = 2734$

Test4_chonloc: $k = 210, y_k = 856$

Test5_chonloc: $k = 213, y_k = 3420$

Test6_chonloc: $k = 213, y_k = 652$

Khó nhất ở bài này, ta phải dự đoán được $y_k$ có dạng như thế nào, do đó mình tiếp cận bài theo cách đơn giản nhất là nó sẽ phụ thuộc vào $x_k$. Vậy mình sẽ thử giả sử nó là bậc nhất(trường hợp đơn giản nhất trừ bậc 0). Do đó $y_k$ có dạng $x_k * a + b$ với $(a, b)$ là cặp số bất kì. Nhiệm vụ mình sẽ là tìm $(a, b)$

**Lưu ý**: Phương trình có thể ra nhiều cặp nghiệm $(a, b)$, nhưng sau nhiều lần thử nghiệm mình nhận thấy:
- $a$ luôn nằm trong đoạn $[0, 16]$
- $b$ luôn nằm trong đoạn $[0, 15]$
Do đó $x_{max} * a_{max} + b_{max} <= y_{max}$ điều này là quá hợp lí. Do đó mình sẽ lấy cặp nghiệm có a nhỏ nhất và nó sẽ là cặp nghiệm duy nhất của phương trình.

Ta lấy thử cặp nghiệm theo $a_{min}$, và test trên server thấy đúng rất nhiều.

Test1_chonloc: $k = 154, y_k = 2009$ có một cặp $(a, b) = (13, 7)$

Test2_chonloc: $k = 242, y_k = 3160$ có một cặp $(a, b) = (13, 14)$

Test3_chonloc: $k = 210, y_k = 2734$
có một cặp $(a, b) = (13, 4)$

Test4_chonloc: $k = 210, y_k = 856$
có một cặp $(a, b) = (5, 0)$

Test5_chonloc: $k = 213, y_k = 3420$
có một cặp $(a, b) = (16, 12)$

Test6_chonloc: $k = 213, y_k = 652$
có một cặp $(a, b) = (3, 13)$

## Solve 
Nếu ta biết được một lần hai giá trị $x_i$ và $y_i$ cùng một lúc, ta có thể nhẩm được cặp (a, b). Tôi có một trick như sau:

- Bước 1: Nén $y_0$ xuống dưới 1, vì $y_0 <= 4095$ nên ta chia cho 4096
```json
{"operation":"mult_const","source":"y","index":0,"const":0.000244140625,"destination":"y","dest_index":0}
```
- Bước 2: Cộng $y_0$ vào $x_0$
```json
{"operation":"add","source":["y","x"],"source_index1":0,"source_index2":0, "destination":"x","dest_index":0}
```
- Bước 3: submit $x_0$
```json
{"operation":"submit","source":"x","index":0}
```
Rồi giờ mình đã biết được $x_0$ là phần nguyên, còn $y_0$ là phần thập phân nhân cho $4096$. Còn lại là phần script, cho chạy cặp nghiệm $(a, b)$ (Đã kết luận chỉ tồn tại 1 cặp nghiệm duy nhất)

## Script
```python
import re
import socket
def read_until(s, marker, timeout=10):
    s.settimeout(timeout)
    data = ""
    while marker not in data:
        chunk = s.recv(4096)
        if not chunk:
            break
        data += chunk.decode(errors="ignore")
    return data
def read_all(s, timeout=2):
    s.settimeout(timeout)
    data = ""
    try:
        while True:
            chunk = s.recv(4096)
            if not chunk:
                break
            data += chunk.decode(errors="ignore")
    except socket.timeout:
        pass
    return data
def send(s, js):
    s.sendall((js + "\n").encode())
    read_until(s, "Enter JSON:")
def get_ab(s):
    send(s, '{"operation":"mult_const","source":"y","index":0,"const":0.000244140625,"destination":"y","dest_index":0}')
    send(s, '{"operation":"add","source":["y","x"],"source_index1":0,"source_index2":0,"destination":"x","dest_index":0}')
    s.sendall(b'{"operation":"submit","source":"x","index":0}\n')
    out = read_until(s, "number }")
    v = float(re.search(r"you submitted is:\s*([\d.]+)", out).group(1))
    r = int(re.search(r"random number\s*(\d+)", out).group(1))
    x0 = int(v)
    y0 = round((v - x0) * 4096)
    for a in range(17):
        b = y0 - a * x0
        if 0 <= b <= 15:
            break
    return r, a, b
s = socket.create_connection(("calculator-crypto.securinets.tn", 4873), timeout=10)
read_until(s, "Enter JSON:")
for rnd in range(16):
    r, a, b = get_ab(s)
    y = a * r + b
    print(rnd + 1, r, a, b, y)
    s.sendall(('{"y": %d}\n' % y).encode())
    resp = read_all(s)
    if "Expected" in resp or "error" in resp.lower():
        print(resp.strip())
        break
    if "Enter JSON:" not in resp:
        resp += read_all(s, timeout=3)
        print(resp.strip())
        break
s.close()
```
## Flag
`Securinets{ed9a482110a5a6936482e700155f811742f97a04decfa75d3cee28bca77239c1}`





