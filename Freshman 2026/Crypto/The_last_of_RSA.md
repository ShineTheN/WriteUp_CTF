# The last of RSA
### Category: Crypto
### Writer: Shine

## Challenge brief
The challenge require decrypt a flag with ARC4 RSA, and give `n` and `x`.

It also give `output.txt` containing `n`, `x` and the encrypted flag. 
## Approach
First, I would analyze each variable in the sage script.

`n` is constructed by two primes `p` and `q` ~ 512 bits.

`y` is a prime close to the the difference between p and q.

Look at the line 8, `x` is initialized as a real number that holds 1 to about 512 bits. Then it put into a loop
```
for itr in range(10_000):
    x = (6*x**7 + y) / (7*x**6)
```

Clearly, if we got the `y`, we would solve this challenge by forming a quadratic equation because of we already have the product and the difference of `p` and `q`. 

So the problem now is find out the value `y`, or at least the approximate value of `y`.

## Trying to find out y
During the contest, I was thinking of using the binary search due to the the property of the last `x` that it will increase with each iteration and depend on the `y`. And I would re-deploy one more time to you guys.

Honestly, the intial idea was really simple, the script supposed to return the `y` but it will freeze at some point.
```sage
n = 13701435834231795662465011816302512507375460009212394487893132552855908695218242380349331092791208649459434721903521656294270246533185578402884756180357195948846347092343641204482062612083405467282702956213889058474420334836457312990806244899157892111717429824303708533277961906524155987616560552257437447377
x_last = 8.07997843255457610458880462409804119140551462166991282836651457272361422044781271191269939047142788379409367336697638738053976511994725112778004981064504e21
def check(mid):
    x = RealField(512)(1)
    for itr in range(10_000):
        x = (6*x**7 + mid) / (7*x**6)
    return x >= x_last
L = 1
R = n
while L <= R:
    mid = L + (R - L) // 2
    print(mid)
    if check(mid):
        R = mid - 1
    else:
        L = mid + 1
        ans = mid
print(f'ans is {ans}') 
```

Although the idea isn't wrong, the critical issue is the **margin of error**

## Trying another way to find out y 

We could rewrite the loop in the form of math.

$$
x_{n + 1} = \frac{6*x_n^7 + y}{7*x_n^6}
$$

Then I have search this on the google, and found this. 
![Search](assets/search.png)
## Newton-Raphson method
I going to list some main point of **Newton-Raphson method**.

-  **The Newton-Raphson method** is a way to quickly find a good approximation for the root of a real-valued function $f(x)=0$

Then Newton's method tells us that a better approximation for the root than $x_n$ is

$$
x_{n + 1} = x_n - \frac{f(x_n)}{f'(x_n)}
$$

### Proof:
We have the following figure:
![Geo](assets/geo.png)

The $f$ function is the bold curved one. and the remain line is $y = 0$ 

We have the equation of the tangent line at point $(x_n, f(x_n))$ is

$$
y = f'(x_n)(x - x_n) + f(x_n)
$$

The root of this tangent line and the horizontal axis is 

$$
f'(x_n)(x_{n+1} − x_n) + f(x_n) = 0 \\
\implies x_{n+1} = x_n − \frac{f(x_n)}{f'(x_n)}
$$

## Solution
So now, adjust the equation into a form of that the method could be applied. 

$$ 
\begin{aligned}
x_{n + 1} = \frac{6*x_n^7 + y}{7*x_n^6} \\
\implies x_{n + 1} = x_n - \frac{x_n^7}{7*x_n^6} 
\end{aligned} 
$$

So the initial function must be $f(x) = x^7 - y$ and $f'(x) = 7*x^6$, which is really reasonable.

The root of $f(x)$ is where $x = y^{1/7}$. Because $x$ approaches a large number, $y$ would gradually become $x^7$.

Because of the given $x$, we could calculate the approximate value of $y$.

Once the difference between $p$ and $q$ is known, the problem becomes really simple - all to do now is set up a equation.

Because of **margin of error** in python, it is recommend to calculate the $y$ in sagecode. 
## Script
```python
x = 8.07997843255457610458880462409804119140551462166991282836651457272361422044781271191269939047142788379409367336697638738053976511994725112778004981064504e21
y_sage = 2248388787095205072084137468834881400724164519391352665675920110578206841212958579531294589754823123701226829371985611919800137567509949513165073596620174
y_py =   2248388787095205581347196581696611999632882086078784480535578739753096824712619777188793090752515850712267443616425172570797771034479814313594712880054272
n = 13701435834231795662465011816302512507375460009212394487893132552855908695218242380349331092791208649459434721903521656294270246533185578402884756180357195948846347092343641204482062612083405467282702956213889058474420334836457312990806244899157892111717429824303708533277961906524155987616560552257437447377
flag = bytes.fromhex("a183de7832f50b618ef284300c7a66f8d0d8b3022ac03ca7a37751c5235c08d6b648d3dbaf3aaffa0abb23e69afdd823")
from sympy import *
from math import isqrt
from Crypto.Cipher import ARC4

s = [x for x in range(y_sage - 10000, y_sage + 10000)]
# suppose p > q
# p - q = s 
# p = s + q 
# n = p^2 + sp 
# p^2 + sp - n = 0 
for B in s:
    C = -n
    A = 1
    delta = B * B - 4 * A * C 
    k = isqrt(delta)
    if(k * k == delta):
        p = (-B + k) // 2
        q = p + B
        if(p * q == n):
            print(p, q)
            print(ARC4.new(p.to_bytes(64)).decrypt(flag))
            print(ARC4.new(q.to_bytes(64)).decrypt(flag))
            break
```
## Flag
`W1{im_too_lazy_to_make_a_crypto_challenge_again}`

## Ref
https://brilliant.org/wiki/newton-raphson-method/