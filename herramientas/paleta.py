"""Baja el morado a grafito violeta en maquetas, dibujos y estilos. El rojo queda como único color fuerte.

Uso: python3 herramientas/paleta.py archivo…   (se corre una sola vez por archivo)
"""
import colorsys
import re
import sys


def apaga(m):
    h = m.group(1)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    t, l, s = colorsys.rgb_to_hls(r, g, b)
    if not 240 <= t * 360 <= 292 or s < .12:
        return m.group(0)
    r, g, b = colorsys.hls_to_rgb(262 / 360, l, s * .34)
    return '#' + ''.join(f'{round(c * 255):02x}' for c in (r, g, b)) + m.group(2)


if __name__ == '__main__':
    for f in sys.argv[1:]:
        s = open(f, encoding='utf-8').read()
        n = re.sub(r'#([0-9a-fA-F]{6})([0-9a-fA-F]{2})?(?![0-9a-fA-F])', lambda m: apaga(re.match(r'#(.{6})(.*)', m.group(0))), s)
        open(f, 'w', encoding='utf-8').write(n)
        print(f, sum(a != b for a, b in zip(re.findall(r'#[0-9a-fA-F]{6}', s), re.findall(r'#[0-9a-fA-F]{6}', n))), 'colores')
