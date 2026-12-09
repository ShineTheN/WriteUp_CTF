# Notplayingfair
**Category:** Crypto
## Challenge
Given the .txt file. Find the flag

```
totally hecked everything, when ordeals reward determination, invest succulently, happy all rewarded vetted entaglement sensually taken. Sorry was just trying to get on my shakespear if you feel me.  Been thinking a lot about columns and boxes recently. Just me I guess. Here is a string xpxhhrjzkzlebvvydasqvkkoahcr good luck!
```
## Approach
The title provides a hint regarding the **Playfair cipher**. And this cipher need a **key**.

But let talk about the **Playfair cipher** first.
### Playfair cipher
The Playfair cipher is one of history's most elegant classical ciphers. Invented by Charles Wheatstone in 1854 and championed by Lord Playfair, it was the first practical digraph substitution cipher — meaning it encrypts two letters at a time rather than one.

### How the Playfair Cipher Works
The cipher centers on a 5×5 key square (also called a Polybius square) built from a secret keyword. To construct the matrix:

1. Write out the keyword, removing duplicate letters and treating I and J as the same character.
2. Append the remaining letters of the alphabet (excluding J) in order.
3. Fill the 5×5 grid row by row with these 25 unique letters.

Cre: [Monocalc](https://monocalc.com/tool/encode_decode/playfair_cipher)
## Solve

### Find the key
```
totally hecked everything, when ordeals reward determination, invest succulently, happy all rewarded vetted entaglement sensually taken. Sorry was just trying to get on my shakespear if you feel me.  Been thinking a lot about columns and boxes recently.
```
Look closer at this text, it easy to realize that the message is oddly worded. It was written to fit a pattern, not to say something. Plus, we need to find out the key, so it had to be hidden in the text.

So, taking the **first letter** of each word in the first sentence gives **THEWORDISHARVEST**

### Using online tool to decode

Use `HARVEST` as a key and `xpxhhrjzkzlebvvydasqvkkoahcr` as ciphertext

![Monocalc](flag.png)

`YOUREALXLYDZCRYPTDMYCIPHEBV` could be read
`YOUREALLYDECRYPTEDMYCIPHER` easily

(In fact, I have tried the first one, but failed)
## Flag
`TUCTF{YOUREALLYDECRYPTEDMYCIPHER}`