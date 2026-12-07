"""Genera QR con diseño (puntos redondos, ojos de marca, sello al centro) en SVG.

Uso:  python generar_qr.py URL salida.svg [--ojo #ff2121] [--sello MK]
Corrección de errores H (30%): el sello del centro tapa menos del 10% de los módulos.
Después de generar, verificar SIEMPRE que se lea (zxing-cpp sobre un render PNG).
"""
import argparse
import qrcode

p = argparse.ArgumentParser()
p.add_argument("url")
p.add_argument("salida")
p.add_argument("--ojo", default="#ff2121")
p.add_argument("--tinta", default="#0b0b0f")
p.add_argument("--sello", default="MK")
a = p.parse_args()

q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, border=0)
q.add_data(a.url)
q.make(fit=True)
m = q.get_matrix()
n = len(m)
B = 2  # zona blanca alrededor, en módulos
W = n + 2 * B

hueco = round(n * 0.24)  # lado del cuadro libre del centro (en módulos)
c0 = (n - hueco) // 2
c1 = c0 + hueco


def en_ojo(r, c):
    return (r < 7 and c < 7) or (r < 7 and c >= n - 7) or (r >= n - 7 and c < 7)


def en_centro(r, c):
    return c0 <= r < c1 and c0 <= c < c1


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {W}" shape-rendering="geometricPrecision">',
       f'<rect width="{W}" height="{W}" fill="#fff"/>']
pts = []
for r in range(n):
    for c in range(n):
        if m[r][c] and not en_ojo(r, c) and not en_centro(r, c):
            pts.append(f'<circle cx="{c + B + .5}" cy="{r + B + .5}" r=".44"/>')
out.append(f'<g fill="{a.tinta}">' + "".join(pts) + "</g>")

for (r, c) in [(0, 0), (0, n - 7), (n - 7, 0)]:
    x, y = c + B, r + B
    out.append(f'<rect x="{x + .5}" y="{y + .5}" width="6" height="6" rx="1.9" fill="none" stroke="{a.tinta}" stroke-width="1"/>')
    out.append(f'<rect x="{x + 2}" y="{y + 2}" width="3" height="3" rx=".95" fill="{a.ojo}"/>')

# Sello central
cx = cy = W / 2
R = hueco / 2 - .3
out.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{a.tinta}"/>')
out.append(f'<circle cx="{cx}" cy="{cy}" r="{R - .55}" fill="none" stroke="{a.ojo}" stroke-width=".45"/>')
out.append(f'<text x="{cx}" y="{cy + R * .3}" text-anchor="middle" font-family="Anton, Impact, Arial Black, sans-serif" '
           f'font-size="{R * .95}" fill="#fff" letter-spacing=".1">{a.sello}</text>')
out.append("</svg>")
open(a.salida, "w", encoding="utf-8").write("".join(out))
print(f"{a.salida}: version {q.version}, {n}x{n} modulos, centro {hueco}x{hueco}")
