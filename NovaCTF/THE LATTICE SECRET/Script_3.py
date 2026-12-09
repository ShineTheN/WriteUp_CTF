import hashlib
bits = "1100101010010011010010010010001001100110"
ct = bytes.fromhex("840855bdee7cfc34f8745cec9ab417972f28dac36c0c59947ab7bff5ae8525")
def xor(ct, key):
    return bytes(c ^ key[i % len(key)] for i, c in enumerate(ct))
for order, bs in (("MSB", bits), ("LSB", bits[::-1])):
    n = int(bs, 2)
    cand = {
        "bits_str": bs.encode(),
        "n_str":    str(n).encode(),
        "n_be5":    n.to_bytes(5, "big"),
        "n_le5":    n.to_bytes(5, "little"),
    }
    print("==", order)
    for a, data in cand.items():
        key = hashlib.sha256(data).digest()
        print(a, xor(ct, key))