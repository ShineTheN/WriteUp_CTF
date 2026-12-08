# Write-up

# Short solution
- RSA này attack bằng [Boneh_Durfee](https://github.com/mimoo/RSA-and-LLL-attacks/blob/master/boneh_durfee.sage) khi thấy $D$ nhỏ, cụ thể $ D < N^{0.292}$
- Chỉnh $delta$, $m$ và $t$ lại đến khi tìm thấy $D$

| $delta$ | $m$    | $t$  |
|-------|------|-----|
| 0.26  | 3–4  | 1   |
| 0.27  | 4–5  | 1–2 |
| 0.28  | 5–7  | 2–3 |
| 0.29  | 8–10+ | 3–4 |
# Script
[Script](/script.py) 
# Flag
`academy{sm4ll_d_46c3352b}`