ct = bytes.fromhex("30cbb50e507774fdafd01e0bfdbc38d5eadf92991cdd347064e37444e517d661cea9")
def steplfsr(lfsr):
    b7 = (lfsr >> 7) & 1
    b5 = (lfsr >> 5) & 1
    b4 = (lfsr >> 4) & 1
    b3 = (lfsr >> 3) & 1

    feedback = b7 ^ b5 ^ b4 ^ b3
    lfsr = (feedback << 7) | (lfsr >> 1)
    return lfsr
def decrypt(ct):
    info = [ct[i] for i in range(0, len(ct))]
    for key in range(0, 256):
        keyi = key
        arr = []
        for ch in info:
            keyi = steplfsr(keyi)
            arr.append(keyi ^ ch)
        flag = bytes(c for c in arr if 32 <= c < 127).decode()
        if("academy" in flag):
            print(flag)
        
decrypt(ct)
