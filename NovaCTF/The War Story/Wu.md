# The War Story
 **Category:** Crypto 
## Challenge

| File | Content |
|------|---------|
| First `.txt` | The words **FIRE SOMME** |
| Second `.txt` | The ciphertext (below) |

```text
VXGDAGGAAGAFGXFFVAFVAFXVVFVXVDGAAFFFVFGDXV
```

## Approach

The ciphertext contains only the letters `A`, `D`, `F`, `G`, `V` and `X`, so we can guess that it was encrypted with the **ADFGVX cipher**.

> **ADFGVX** is a German military cipher dating from the First World War. It combines **substitution** using a 6×6 grid with a columnar **transposition**.

### How does ADFGVX work? (Encryption)

**Step 1: Substitution**

The cipher uses a 6×6 grid containing 36 distinct characters: the 26 letters of the Latin alphabet and the digits 0 to 9. The grid can be scrambled using a **keyword**.

Example grid:

| | **A** | **D** | **F** | **G** | **V** | **X** |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **A** | A | B | C | D | E | F |
| **D** | G | H | I | J | K | L |
| **F** | M | N | O | P | Q | R |
| **G** | S | T | U | V | W | X |
| **V** | Y | Z | 0 | 1 | 2 | 3 |
| **X** | 4 | 5 | 6 | 7 | 8 | 9 |

Each plaintext character is replaced by its (row, column) pair of labels:

```text
BERLIN → AD AV FX DX DF FD
```

**Step 2: Transposition**

The transposition uses a permutation key, usually derived from a keyword. To find the column reading order, sort the letters of the keyword alphabetically.

Example with the keyword `CODE`:

- Original order: $C_{i=1}$, $O_{i=2}$, $D_{i=3}$, $E_{i=4}$
- Sorted alphabetically: $C_{i=1}$, $D_{i=3}$, $E_{i=4}$, $O_{i=2}$
- Permutation: **1, 3, 4, 2**

Write the substituted text under the keyword:

| $C_{i=1}$ | $O_{i=2}$ | $D_{i=3}$ | $E_{i=4}$ |
|:---------:|:---------:|:---------:|:---------:|
| A | D | A | V |
| F | X | D | X |
| D | F | F | D |

Then rearrange the columns according to the permutation:

| $C_{i=1}$ | $D_{i=3}$ | $E_{i=4}$ | $O_{i=2}$ |
|:---------:|:---------:|:---------:|:---------:|
| A | A | V | D |
| F | D | X | X |
| D | F | D | F |

Reading column by column gives the final ciphertext:

```text
AFDADFVXDDXF
```

> Credit: [dcode.fr](https://www.dcode.fr/adfgvx-cipher)

---

## Solve

1. Reverse the transposition using the keyword `SOMME`
2. Reverse the substitution using the 6×6 grid. The cipher square key is `FIRE`

| | **A** | **D** | **F** | **G** | **V** | **X** |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **A** | F | I | R | E | 0 | 1 |
| **D** | 2 | 3 | 4 | 5 | 6 | 7 |
| **F** | 8 | 9 | A | B | C | D |
| **G** | G | H | J | K | L | M |
| **V** | N | O | P | Q | S | T |
| **X** | U | V | W | X | Y | Z |

Using the [online ADFGVX cipher](https://www.dcode.fr/adfgvx-cipher) we will figure it out.

![flag](Decrypt.png)

The platform only accept the plaintext with underscores inserted at word boundaries. So the flag would be...
## Flag
>NVR{THE_GERMAN_CRYPTOGRAPHY}