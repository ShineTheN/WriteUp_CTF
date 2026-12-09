import codecs
from pwn import * 
from string import ascii_uppercase as ABC
MORSE = {
    '.-':'A','-...':'B','-.-.':'C','-..':'D','.':'E','..-.':'F','--.':'G',
    '....':'H','..':'I','.---':'J','-.-':'K','.-..':'L','--':'M','-.':'N',
    '---':'O','.--.':'P','--.-':'Q','.-.':'R','...':'S','-':'T','..-':'U',
    '...-':'V','.--':'W','-..-':'X','-.--':'Y','--..':'Z',
    '-----':'0','.----':'1','..---':'2','...--':'3','....-':'4',
    '.....':'5','-....':'6','--...':'7','---..':'8','----.':'9',
    '----': 'Š', '---.': 'Ø', '.-.-': 'Æ', '..--': 'Ŭ'
}

p = remote("chal.tuctf.com", 30002)
def morse_decode(s):
    return ''.join(MORSE.get(t, '?') for t in s.split())

def vigenere_decrypt(ciphertext, key):
    key_length = len(key)
    key_as_int = [ord(i) for i in key]
    ciphertext_int = [ord(i) for i in ciphertext]
    plaintext = ''
    for i in range(len(ciphertext_int)):
        value = (ciphertext_int[i] - key_as_int[i % key_length]) % 26
        plaintext += chr(value + 65)
    return plaintext

def level0(morse):
    return morse_decode(morse)
def level1(morse):
    return codecs.encode(morse_decode(morse), 'rot13')
def level2(morse, k = 3):
    c = morse_decode(morse)
    n = len(c)
    p = [''] * n
    pos = 0
    for i in range(k):
        for j in range(i, n, k):
            p[j] = c[pos]
            pos += 1
    return ''.join(p)
def level3(morse, key='TAILOR'):
    ct = morse_decode(morse)
    alpha = ''.join(dict.fromkeys(key + ABC))
    inv = dict(zip(alpha, ABC))
    return ''.join(inv[c] for c in ct)
def level4(morse):
    return codecs.encode(level2(morse, k = 3), 'rot13')
def level5(morse, key = 'SKYBOAT'):
    return vigenere_decrypt(morse_decode(morse), key)
def level6(morse, key = 'WORLD'):
    c = level3(morse, key)
    n = len(c)
    p = [''] * n
    pos = 0
    for i in range(3):
        for j in range(i, n, 3):
            p[j] = c[pos]
            pos += 1
    return ''.join(p)
def level7(morse):
    K = [0, 3, 12, 25, 7, 21, 1, 25]
    s = level2(morse)
    O = "QUŠMBRYIASXFKOEGØDPLŬNJÆWT"
    return ''.join(chr(65 + (O.index(s[i]) - K[i % 8]) % 26) for i in range(len(s))) 

def play(n):
    p.recvuntil(b'What level?')
    p.sendline(str(n).encode())
    p.recvuntil(b'Give me text:')
    p.sendline(b'A')

    solve = globals()[f'level{n}']
    r = 0
    while True:
        try:
            d = p.recvuntil([b'Decrypt ', b'What level?'])
        except EOFError:
            print(p.recvall(timeout=2).decode(errors='ignore'))
            return True
        print(d.decode(errors='ignore'))

        if d.endswith(b'What level?'):
            p.unrecv(b'What level?')
            return True

        m = p.recvline().decode().strip()
        ans = solve(m)
        r += 1
        if ans is None:
            log.warning(f'level{n} chua viet, morse = {morse_decode(m)!r}')
            return False

        log.info(f'L{n} r{r}: {morse_decode(m)} -> {ans}')
        p.sendline(ans.encode())

for n in range(8):
    play(n)
# p.interactive()