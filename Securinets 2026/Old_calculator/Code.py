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