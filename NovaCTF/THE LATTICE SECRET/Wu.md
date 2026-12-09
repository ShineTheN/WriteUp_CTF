# The Lattice Secret
 **Category:** Crypto
## Challenge
Give `chall.py` and `challenge.json` reveals
- The technique to attack here called `LLL / Subset sum`
- $TARGET = 16657604446079629519682967403218$
- $N = 40$, and an array named $WEIGHTS$ contains elements smaller than the target
- Encrypted flag: "840855bdee7cfc34f8745cec9ab417972f28dac36c0c59947ab7bff5ae8525"
## Approach
Clearly, the problem is which elements have a sum equal to the target.

In this write-up, I would like to introduce 2 distincts way to solve this problem.

### First approach to SSP
Because of small $N$, this could be solved by the `Mid in the middle` $O(2^{n/2})$

[Script](Script_1.py)
### Second approach to SSP

Since $d < 0.6463$, the normal LLL could be solve this.

Let $K$ be a large constant (here $2^{20}$) and build the $(n+1) \times (n+1)$ basis:

$$
B =
\begin{pmatrix}
2 & 0 & \cdots & 0 & K a_1 \\
0 & 2 & \cdots & 0 & K a_2 \\
\vdots & & \ddots & & \vdots \\
0 & 0 & \cdots & 2 & K a_n \\
1 & 1 & \cdots & 1 & K s
\end{pmatrix}
$$

Take the combination $\sum_{i} x_i b_i - b_{n+1}$ with $x_i \in \{0,1\}$. The result is

$$\big(2x_1 - 1,\ \dots,\ 2x_n - 1,\ K(\textstyle\sum x_i a_i - s)\big) = (\pm 1, \dots, \pm 1,\ 0)$$

So the correct solution corresponds to a **very short vector** (length $\sqrt{n}$) whose entries are all $\pm 1$ and whose last coordinate is $0$. Every other lattice vector contains a huge multiple of $K a_i$, so LLL pushes this short vector to the front.

After reducing the basis, we scan the rows for one that has last entry $0$ and all other entries $\pm 1$. LLL may return $v$ or $-v$, so both signs are tested. Each entry $+1$ maps to bit `1` and $-1$ maps to bit `0`.

```python
for r in LLL(B):
    if r[-1] != 0 or any(abs(x) != 1 for x in r[:-1]):
        continue
    for sign in (1, -1):
        bits = [(sign * x + 1) // 2 for x in r[:-1]]
        if sum(b * w for b, w in zip(bits, PUBLIC_WEIGHTS)) == TARGET:
            print("".join(map(str, bits)))
```

### After found the bit string
The bit string: `1100101010010011010010010010001001100110`

I certainly these bits are key or seed to decrypt the `Encrypted flag`. 
There are some potential ways:

- The key for AES: key = sha256(...) or md5(...) then AES-ECB/CBC. The problem is we should check what is being hashed (e.g., a bit string like "1100...", an integer, or raw bytes) and whether the byte order is big-endian or little-endian.
- Direct XOR: a repeating 5-byte key, with the flag XORed against the key.

## Solve

The bits are not the flag (they decode to unreadable bytes), so they must be a key. Testing the usual candidates, the working combination is:

- Treat `bits[0]` as the **least significant bit**, i.e. $n = \sum_i \text{bits}[i] \cdot 2^i$ (this is the reversed string).
- Convert $n$ to **5 bytes, big-endian**.
- Hash with **SHA-256** to get a 32-byte keystream.
- XOR with the ciphertext.

[Script](Script_3.py)

## Flag
`NVR{LLL_finds_the_short_vector}`


