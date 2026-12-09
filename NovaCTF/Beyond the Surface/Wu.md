# Beyond the surface
**Category:** Forensics
# Challenge
> Confident in your data-hiding skills? Look closer at `chall. gif`-there is more here than meets the eye.
>
> Flag format: `NVR{...}`
## Approach and solve
### 1. Inspect the metadata
At first sight, there is no clear way to solve it, even after looking closely at the GIF.

So I decided to extract the metadata with the `exiftool` command.

There is a comment containing a hidden Base64 payload.
```
$ exiftool chall.gif 
ExifTool Version Number         : 13.55
File Name                       : chall.gif
Directory                       : .
File Size                       : 1168 kB
File Modification Date/Time     : 2026:11:28 14:53:01+07:00
File Access Date/Time           : 2026:12:08 20:08:26+07:00
File Inode Change Date/Time     : 2026:11:28 14:53:01+07:00
File Permissions                : -rwxrwxrwx
File Type                       : GIF
File Type Extension             : gif
MIME Type                       : image/gif
GIF Version                     : 89a
Image Width                     : 500
Image Height                    : 281
Has Color Map                   : Yes
Color Resolution Depth          : 8
Bits Per Pixel                  : 8
Background Color                : 223
Animation Iterations            : Infinite
Comment                         : <!--                            --><script>eval(atob("          CiAgICBkb2N1bWVudC5kb2N1bWVudEVsZW1lbnQuaW5uZXJIVE1MID0gYDxoZWFkPjxtZXRhIGNoYXJzZXQ9InV0Zi04Ij48dGl0bGU+U2lnbmFsPC90aXRsZT4KICAgIDxzdHlsZT5ib2R5e2JhY2tncm91bmQ6IzBiMGYxOTtkaXNwbGF5OmZsZXg7anVzdGlmeS1jb250ZW50OmNlbnRlcjthbGlnbi1pdGVtczpjZW50ZXI7aGVpZ2h0OjEwMHZoO21hcmdpbjowfQogICAgY2FudmFze2JvcmRlcjoxcHggc29saWQgIzAwZjBmZjtiYWNrZ3JvdW5kOiMxMTE4Mjc7cGFkZGluZzoyMHB4O2JvcmRlci1yYWRpdXM6MTBweDtib3gtc2hhZG93OjAgMCAyNHB4IHJnYmEoMCwyNDAsMjU1LC4yNSk7bWF4LXdpZHRoOjkydnd9PC9zdHlsZT4KICAgIDwvaGVhZD48Ym9keT48Y2FudmFzIGlkPSJjIj48L2NhbnZhcz48L2JvZHk+YDsKICAgIGNvbnN0IG0gPSBbWzE3LCAyNSwgMjEsIDE5LCAxN10sIFsxNywgMTcsIDE3LCAxMCwgNF0sIFszMCwgMTcsIDMwLCAyMCwgMThdLCBbNiwgOCwgMjQsIDgsIDZdLCBbMTQsIDE2LCAyMywgMTcsIDE0XSwgWzQsIDEyLCA0LCA0LCAxNF0sIFszMSwgMTYsIDMwLCAxNiwgMTZdLCBbMCwgMCwgMCwgMCwgMzFdLCBbNCwgMTIsIDQsIDQsIDE0XSwgWzE1LCAxNiwgMTQsIDEsIDMwXSwgWzAsIDAsIDAsIDAsIDMxXSwgWzE3LCAyNSwgMjEsIDE5LCAxN10sIFsxNCwgMTksIDIxLCAyNSwgMTRdLCBbMzEsIDQsIDQsIDQsIDRdLCBbMCwgMCwgMCwgMCwgMzFdLCBbMTcsIDE3LCAzMSwgMTcsIDE3XSwgWzMxLCA0LCA0LCA0LCA0XSwgWzE3LCAyNywgMjEsIDE3LCAxN10sIFsxNiwgMTYsIDE2LCAxNiwgMzFdLCBbMTIsIDIsIDMsIDIsIDEyXV07CiAgICBjb25zdCBzID0gOCwgYyA9IGRvY3VtZW50LmdldEVsZW1lbnRCeUlkKCdjJyksIGN0eCA9IGMuZ2V0Q29udGV4dCgnMmQnKTsKICAgIGMud2lkdGggPSBtLmxlbmd0aCAqIDYgKiBzOyBjLmhlaWdodCA9IDcgKiBzOwogICAgY3R4LmZpbGxTdHlsZSA9ICcjMDBmMGZmJzsKICAgIG0uZm9yRWFjaCgoZywgaSkgPT4gZy5mb3JFYWNoKChyb3csIHIpID0+IHsKICAgICAgZm9yIChsZXQgY29sID0gMDsgY29sIDwgNTsgY29sKyspCiAgICAgICAgaWYgKChyb3cgPj4gKDQgLSBjb2wpKSAmIDEpIGN0eC5maWxsUmVjdCgoaSAqIDYgKyBjb2wgKyAxKSAqIHMsIChyICsgMSkgKiBzLCBzIC0gMSwgcyAtIDEpOwogICAgfSkpOwogICAg                "))</script>                <!--
Transparent Color               : 208
Frame Count                     : 33
Duration                        : 1.32 s
Image Size                      : 500x281
Megapixels                      : 0.141
```
After decoding the Base64, we get HTML code containing JavaScript.
```js
<script>
    document.documentElement.innerHTML = `<head><meta charset="utf-8"><title>Signal</title>
    <style>body{background:#0b0f19;display:flex;justify-content:center;align-items:center;height:100vh;margin:0}
    canvas{border:1px solid #00f0ff;background:#111827;padding:20px;border-radius:10px;box-shadow:0 0 24px rgba(0,240,255,.25);max-width:92vw}</style>
    </head><body><canvas id="c"></canvas></body>`;
    const m = [[17, 25, 21, 19, 17], [17, 17, 17, 10, 4], [30, 17, 30, 20, 18], [6, 8, 24, 8, 6], [14, 16, 23, 17, 14], [4, 12, 4, 4, 14], [31, 16, 30, 16, 16], [0, 0, 0, 0, 31], [4, 12, 4, 4, 14], [15, 16, 14, 1, 30], [0, 0, 0, 0, 31], [17, 25, 21, 19, 17], [14, 19, 21, 25, 14], [31, 4, 4, 4, 4], [0, 0, 0, 0, 31], [17, 17, 31, 17, 17], [31, 4, 4, 4, 4], [17, 27, 21, 17, 17], [16, 16, 16, 16, 31], [12, 2, 3, 2, 12]];
    const s = 8, c = document.getElementById('c'), ctx = c.getContext('2d');
    c.width = m.length * 6 * s; c.height = 7 * s;
    ctx.fillStyle = '#00f0ff';
    m.forEach((g, i) => g.forEach((row, r) => {
      for (let col = 0; col < 5; col++)
        if ((row >> (4 - col)) & 1) ctx.fillRect((i * 6 + col + 1) * s, (r + 1) * s, s - 1, s - 1);
    }));
</script>
```

After running the HTML code, we get the flag.
![Flag](flag.png)

## Flag
`NVR{G1F_1S_N0T_HTML}`

