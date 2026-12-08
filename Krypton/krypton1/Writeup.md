# Writeup

## Level Info
The password for level 2 is in the file ‘krypton2’. It is ‘encrypted’ using a simple rotation. It is also in non-standard ciphertext format. When using alpha characters for cipher text it is normal to group the letters into 5 letter clusters, regardless of word boundaries. This helps obfuscate any patterns. This file has kept the plain text word boundaries and carried them to the cipher text. Enjoy!
## Solve
Mình không rõ đây có phải lỗi hay không, nhưng mà `/home/krypton1` thì không có thì và đây là cái mặc định khi ssh vào krypton1, mình phải chuyển qua `/krypton/krypton1` thì mới thấy có file
```bash
cat krypton2
```
Sau đó encode ROT13 trên [cyberchef](https://cyberchef.org/) là ra
## Key
`LEVEL TWO PASSWORD ROTTEN`