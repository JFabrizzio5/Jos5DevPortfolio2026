"""Dibuja «El camino»: once estaciones isométricas sobre una carretera. El scroll mueve la cámara (js/main.js).

Se importa desde armar.py. Cada estación es un <g class="est"> con su centro en (i * PASO, 0); la animación vive en JavaScript.
"""
import math

U, PASO = 100, 7.2
C30 = math.cos(math.radians(30))
ROJO, ROJO_O, MORADO = '#ff2d3d', '#8d0f1c', '#8b5cf6'


def iso(x, y, z=0):
    return (x - y) * C30 * U, (x + y) * .5 * U - z * U


def poli(pts, color, extra=''):
    return f'<path d="M{"L".join(f"{a:.0f} {b:.0f}" for a, b in pts)}Z" fill="{color}" {extra}/>'


def caja(x, y, w, d, h, z=0, c=('#4c3a86', '#2a2050', '#1a1436'), o=None):
    a, b, e, f, t = x - w / 2, x + w / 2, y - d / 2, y + d / 2, z + h
    borde = f'stroke="{o}" stroke-width="2" stroke-linejoin="round"' if o else ''
    return (poli([iso(a, f, z), iso(b, f, z), iso(b, f, t), iso(a, f, t)], c[1]) + poli([iso(b, e, z), iso(b, f, z), iso(b, f, t), iso(b, e, t)], c[2])
            + poli([iso(a, e, t), iso(b, e, t), iso(b, f, t), iso(a, f, t)], c[0], borde))


def disco(x, y, r, h, z=0, c=('#4c3a86', '#2a2050'), o=None):
    (a, b), rx, ry = iso(x, y, z), r * U * 1.2247, r * U * .7071
    borde = f'stroke="{o}" stroke-width="3"' if o else ''
    return f'<path d="M{a - rx:.0f} {b:.0f}v{-h * U:.0f}h{2 * rx:.0f}v{h * U:.0f}A{rx:.0f} {ry:.0f} 0 0 1 {a - rx:.0f} {b:.0f}Z" fill="{c[1]}"/><ellipse cx="{a:.0f}" cy="{b - h * U:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="{c[0]}" {borde}/>'


def halo(x, y, r, color=MORADO, op=.45):
    a, b = iso(x, y)
    return f'<ellipse cx="{a:.0f}" cy="{b:.0f}" rx="{r * U * 1.22:.0f}" ry="{r * U * .7:.0f}" fill="url(#{"cr" if color == ROJO else "cm"})" opacity="{op}"/>'


def cara_izq(x0, x1, y, z0, z1, color, extra=''):
    return poli([iso(x0, y, z0), iso(x1, y, z0), iso(x1, y, z1), iso(x0, y, z1)], color, extra)


def cara_der(x, y0, y1, z0, z1, color, extra=''):
    return poli([iso(x, y0, z0), iso(x, y1, z0), iso(x, y1, z1), iso(x, y0, z1)], color, extra)


def bloques():
    """Un cerro de cubos, por el juego que lo hizo preguntarse cómo se programa."""
    pasto, tierra, piedra = ('#58b368', '#6b4a33', '#513725'), ('#7a563b', '#6b4a33', '#513725'), ('#8a86a0', '#615d78', '#46435a')
    s = halo(0, 0, 3, MORADO, .6)
    for i in range(-1, 2):
        for j in range(-1, 2):
            s += caja(i * .9, j * .9, .9, .9, .9, 0, pasto, '#8fdc9c')
            for k in range(3):                                           # pixeles de pasto que escurren
                s += cara_izq(i * .9 - .45 + k * .3, i * .9 - .45 + k * .3 + .3, j * .9 + .45, .9 - (.22, .34, .16)[k], .9, '#3f8f50') + cara_der(i * .9 + .45, j * .9 + .45 - k * .3 - .3, j * .9 + .45 - k * .3, .9 - (.3, .18, .26)[k], .9, '#33763f')
    s += caja(-.9, -.9, .9, .9, .9, .9, pasto, '#8fdc9c') + caja(0, -.9, .9, .9, .9, .9, piedra) + caja(-.9, -.9, .9, .9, .9, 1.8, piedra)
    # la computadora donde empezó
    s += caja(.95, .95, .95, .6, .08, .9, ('#d9d3ea', '#8f88a8', '#6a6480')) + caja(.95, .72, .95, .07, .62, .98, ('#f1ecfb', '#17122a', '#8f88a8'))
    for k, (a, b) in enumerate(((.12, .5), (.2, .66), (.2, .42), (.12, .56))):
        s += cara_izq(.475 + a, .475 + b + .1, .76, 1.46 - k * .11, 1.5 - k * .11, (ROJO, '#c4b5fd', '#f4f1fd', '#c4b5fd')[k])
    return s


def minisumo():
    s = halo(0, 0, 2.6, ROJO, .6) + disco(0, 0, 1.9, .22, 0, ('#f1ecfb', '#8f88a8')) + disco(0, 0, 1.72, .23, 0, ('#14101f', '#14101f')) + cara_tapa(-.25, -.5, -.18, .5, .232, '#f1ecfb') + cara_tapa(.18, -.5, .25, .5, .232, '#f1ecfb')
    for x, y, c, g in ((-.75, -.1, (ROJO, '#b3121f', '#7d0b15'), 1), (.8, .25, ('#a78bfa', '#6d46d6', '#4a2ca0'), -1)):
        s += caja(x, y - .34, .62, .14, .26, .25, ('#3a3650', '#1b1728', '#110e1b')) + caja(x, y, .66, .6, .3, .3, c) + caja(x - g * .05, y, .34, .34, .16, .6, ('#1d4d3a', '#133527', '#0c241a')) + caja(x, y + .36, .62, .14, .26, .25, ('#3a3650', '#1b1728', '#110e1b'))
        a, b = iso(x + g * .05, y + .05, .84)
        s += f'<circle class="late" cx="{a:.0f}" cy="{b:.0f}" r="7" fill="#fff"/>'
        s += caja(x + g * .42, y, .1, .72, .2, .25, ('#e6e1f3', '#a39dbb', '#7d7796'))
    return s


def cara_tapa(x0, y0, x1, y1, z, color, extra=''):
    return poli([iso(x0, y0, z), iso(x1, y0, z), iso(x1, y1, z), iso(x0, y1, z)], color, extra)


def tienda():
    """Un restaurante cerrado en pandemia y el celular por donde entran los pedidos."""
    s = halo(0, 0, 2.8, MORADO, .6) + caja(-.35, -.25, 2.3, 1.9, 1.55, 0, ('#4a3b7e', '#2f2558', '#1f183d'), '#9b82f0')
    s += cara_izq(-1.3, -.55, .7, .0, 1.0, '#ffcf7d') + cara_izq(-.35, .6, .7, .35, 1.0, '#ffe2a8')
    for k in range(6):                                                    # toldo de rayas
        a = -1.5 + k * .383
        s += poli([iso(a, .7, 1.4), iso(a + .383, .7, 1.4), iso(a + .383, 1.2, 1.1), iso(a, 1.2, 1.1)], (ROJO, '#f7f2ff')[k % 2]) + poli([iso(a, 1.2, 1.1), iso(a + .383, 1.2, 1.1), iso(a + .383, 1.2, .98), iso(a, 1.2, .98)], ('#b3121f', '#c9c1de')[k % 2])
    s += caja(1.35, 1.1, .92, .12, 1.75, .12, ('#e9e4ff', '#0f0b1c', '#8f88a8'), '#fff') + cara_izq(.97, 1.73, 1.165, .25, 1.75, '#1c1636')
    for k in range(3):
        s += cara_izq(1.04, 1.66, 1.17, 1.32 - k * .34, 1.58 - k * .34, (ROJO, '#3a2c6e', '#3a2c6e')[k], 'class="late"' if k == 0 else '') + cara_izq(1.1, 1.45, 1.175, 1.43 - k * .34, 1.47 - k * .34, '#fff')
    return s


def persona(x, y, c, e=1.):
    (a, b), k = iso(x, y), U * e
    return f'<ellipse cx="{a:.0f}" cy="{b:.0f}" rx="{.3 * k:.0f}" ry="{.17 * k:.0f}" fill="#000" opacity=".45"/><path d="M{a - .24 * k:.0f} {b - .05 * k:.0f}v{-.34 * k:.0f}a{.24 * k:.0f} {.28 * k:.0f} 0 0 1 {.48 * k:.0f} 0v{.34 * k:.0f}a{.24 * k:.0f} {.12 * k:.0f} 0 0 1 {-.48 * k:.0f} 0Z" fill="{c}"/><circle cx="{a:.0f}" cy="{b - .86 * k:.0f}" r="{.185 * k:.0f}" fill="#f0c3a2"/>'


def equipo():
    """Su primer equipo: cinco personas y una mesa con piezas de juego para terapia."""
    s = halo(0, 0, 2.8, ROJO, .55) + disco(0, 0, 2.1, .1, 0, ('#1c1533', '#120d22'), '#5d46a8')
    s += persona(-1.25, -.75, '#6d46d6') + persona(-.1, -1.35, '#a78bfa') + persona(1.15, -.95, '#6d46d6')
    s += caja(0, 0, 1.7, 1.2, .5, .1, ('#f1ecfb', '#8f88a8', '#6a6480')) + caja(-.45, -.2, .34, .34, .26, .6, (ROJO, '#b3121f', '#7d0b15')) + caja(.05, .15, .34, .34, .26, .6, ('#ffc857', '#d39a22', '#a37312')) + caja(.5, -.15, .34, .34, .26, .6, ('#58d68d', '#36a866', '#267a49')) + caja(-.42, -.18, .3, .3, .24, .86, ('#a78bfa', '#6d46d6', '#4a2ca0'))
    return s + persona(-1.35, .75, '#a78bfa') + persona(1.3, .85, '#6d46d6') + persona(-.05, 1.6, ROJO, 1.16)


def titulo():
    s = halo(0, 0, 2.6, MORADO, .65)
    for k, (c, w, g) in enumerate(((('#6d46d6', '#4a2ca0', '#341d75'), 2.5, 0), ((ROJO, '#b3121f', '#7d0b15'), 2.3, .12), (('#3a3058', '#251d3f', '#18122c'), 2.4, -.1), (('#a78bfa', '#6d46d6', '#4a2ca0'), 2.15, .05))):
        z = k * .36
        s += caja(g, 0, w, 1.75, .34, z, c) + cara_izq(g - w / 2 + .05, g + w / 2, .88, z + .06, z + .28, '#f4efe3')
    z = 1.46
    s += caja(0, 0, 2.5, 1.7, .05, z, ('#fff8ea', '#cfc5b0', '#b1a68f')) + cara_tapa(-1.12, -.73, 1.12, .73, z + .052, 'none', 'stroke="#b3121f" stroke-width="3"')
    for k, w in enumerate((1.1, 1.6, 1.3)):
        s += cara_tapa(-w / 2, -.45 + k * .22, w / 2, -.39 + k * .22, z + .055, '#51466d')
    a, b = iso(.72, .45, z + .06)
    return s + f'<ellipse cx="{a:.0f}" cy="{b:.0f}" rx="31" ry="18" fill="{ROJO}"/><ellipse cx="{a:.0f}" cy="{b:.0f}" rx="19" ry="11" fill="#b3121f"/><path d="M{a - 14:.0f} {b + 10:.0f}l-10 42 16 -10 8 12 6 -40Z" fill="{ROJO}"/>'


def rack(x, y, vivo):
    c = ('#54409a', '#2d2258', '#1b1538') if vivo else ('#6d6a78', '#45424f', '#302d39')
    s = caja(x, y, 1.25, 1.25, 2.1, 0, c, '#b39bff' if vivo else '#8d8999')
    for k in range(5):
        z = .22 + k * .37
        s += cara_izq(x - .5, x + .5, y + .63, z, z + .24, '#120d22')
        a, b = iso(x - .36, y + .63, z + .12)
        s += f'<circle class="late" style="animation-delay:-{k * .4}s" cx="{a:.0f}" cy="{b:.0f}" r="5.5" fill="{"#4ade80" if vivo else ROJO}"/>' + cara_izq(x - .16, x + .38, y + .635, z + .09, z + .14, MORADO if vivo else '#5d5869')
    return s


def rescate():
    """El servidor viejo sin código y el nuevo, con los datos cruzando de uno a otro."""
    s = halo(-1.15, 1.15, 2, ROJO, .75) + halo(1.15, -1.15, 2, MORADO, .75) + rack(1.15, -1.15, True) + rack(-1.15, 1.15, False)
    for k in range(5):
        s += caja(-.62 + k * .31, .62 - k * .31, .2, .2, .2, 1.5 + math.sin(k / 4 * math.pi) * .75, (ROJO, '#b3121f', '#7d0b15') if k < 2 else ('#c4b5fd', '#8b5cf6', '#5b34c4'))
    return s


def empresa():
    s = halo(0, 0, 3.2, ROJO, .6) + caja(0, 0, 2.9, 2.9, .14, 0, ('#241a44', '#17102e', '#0f0a1f'), ROJO)
    for n in range(4):
        z = .14 + n * .74
        s += caja(0, 0, 2.2, 2.2, .7, z, ('#54409a', '#2f2459', '#1e173c'), '#b39bff')
        for k in range(5):
            a = -.96 + k * .4
            s += cara_izq(a, a + .28, 1.1, z + .16, z + .52, '#ffe2a8') + cara_der(1.1, a, a + .28, z + .16, z + .52, '#ffc65c')
    return s


def robot():
    """El robot rosa de DonkPink sobre su pista."""
    rosa, gris = ('#ff8fc7', '#e0559b', '#a8326d'), ('#d9d3ea', '#8f88a8', '#6a6480')
    s = halo(0, 0, 2.7, ROJO, .55) + caja(0, 0, 3.4, 3.4, .1, 0, ('#2b2444', '#1c1632', '#130f24'), '#6d5aa8')
    for k in range(1, 4):
        s += cara_tapa(-1.7 + k * .85 - .015, -1.7, -1.7 + k * .85 + .015, 1.7, .101, '#4b3d7c') + cara_tapa(-1.7, -1.7 + k * .85 - .015, 1.7, -1.7 + k * .85 + .015, .101, '#4b3d7c')
    s += disco(-1.1, 1.15, .24, .34, .1, ('#ffd34d', '#c99516')) + disco(1.2, -1.2, .24, .34, .1, ('#ffd34d', '#c99516'))
    for x, y in ((-.62, -.5), (.62, -.5)):
        s += caja(x, y, .26, .5, .42, .1, ('#3a3650', '#1b1728', '#110e1b'))
    s += caja(0, 0, 1.1, 1.5, .3, .28, rosa) + caja(-.28, -.35, .16, .16, 1.75, .58, gris) + caja(.28, -.35, .16, .16, 1.75, .58, gris) + caja(0, -.35, .9, .2, .16, 2.2, gris)
    s += caja(0, .1, .8, .6, .3, .58, ('#1d4d3a', '#133527', '#0c241a')) + caja(0, .25, .2, 1.1, .16, 1.65, rosa) + caja(-.16, .95, .1, .4, .14, 1.62, gris) + caja(.16, .95, .1, .4, .14, 1.62, gris) + disco(0, 1.02, .17, .24, 1.42, ('#ffd34d', '#c99516'))
    for x, y in ((-.62, .5), (.62, .5)):
        s += caja(x, y, .26, .5, .42, .1, ('#3a3650', '#1b1728', '#110e1b'))
    a, b = iso(.2, .4, .78)
    return s + f'<circle class="late" cx="{a:.0f}" cy="{b:.0f}" r="7" fill="#fff"/>'


def pantalla(x, y, pinta):
    """Una pantalla de pie; `pinta(x0, y)` dibuja lo suyo sobre la cara."""
    return caja(x, y, .7, .4, .1, .1, ('#6d5aa8', '#3a2f66', '#251d46')) + caja(x, y, 1.3, .12, 1.15, .2, ('#e9e4ff', '#0f0b1c', '#8f88a8'), '#fff') + cara_izq(x - .57, x + .57, y + .062, .28, 1.27, '#1c1636') + pinta(x - .57, y + .066)


def clientes():
    """Certificados con QR, mercado, joyería y horarios: cuatro sistemas, cuatro pantallas."""
    def qr(x, y):
        s = cara_izq(x + .12, x + .62, y, .52, 1.14, '#fff')
        for i in range(5):
            for j in range(5):
                if (i * 7 + j * 5 + i * j) % 3 != 1:
                    s += cara_izq(x + .17 + i * .08, x + .24 + i * .08, y, .58 + j * .1, .67 + j * .1, '#17122a')
        return s + cara_izq(x + .72, x + 1.02, y, .95, 1.02, ROJO) + cara_izq(x + .72, x + .96, y, .78, .83, '#c4b5fd')
    def mercado(x, y):
        return ''.join(cara_izq(x + .1 + i * .34, x + .36 + i * .34, y, .42 + j * .4, .74 + j * .4, (ROJO, '#8b5cf6', '#ffc857', '#58d68d', '#a78bfa', '#ff8791')[i + j * 3]) for i in range(3) for j in range(2))
    def joya(x, y):
        a, b = iso(x + .57, y, .68)
        return f'<ellipse cx="{a:.0f}" cy="{b:.0f}" rx="24" ry="31" stroke="#ffd34d" stroke-width="9"/>' + poli([iso(x + .42, y, 1.1), iso(x + .72, y, 1.1), iso(x + .57, y, .94)], '#fff') + poli([iso(x + .42, y, 1.1), iso(x + .72, y, 1.1), iso(x + .65, y, 1.18), iso(x + .49, y, 1.18)], '#c4b5fd')
    def horario(x, y):
        return ''.join(cara_izq(x + .1 + i * .2, x + .26 + i * .2, y, .38 + j * .2, .53 + j * .2, (ROJO if (i + j) % 4 == 0 else '#8b5cf6' if (i * j) % 3 == 1 else '#3a2c6e')) for i in range(5) for j in range(4))
    s = halo(0, 0, 2.9, MORADO, .65) + caja(0, 0, 3.5, 3.5, .1, 0, ('#1c1533', '#120d22', '#0c0818'), '#5d46a8')
    return s + pantalla(-.85, -.85, qr) + pantalla(.95, -.85, mercado) + pantalla(-.85, .95, joya) + pantalla(.95, .95, horario)


def plataforma():
    """Una base por empresa: muchos cilindros alrededor de un solo sistema."""
    s = halo(0, 0, 3, MORADO, .7) + caja(0, 0, 3.9, 3.9, .1, 0, ('#1c1533', '#120d22', '#0c0818'), '#5d46a8')
    P = [(i * .82, j * .82) for i in range(-2, 3) for j in range(-2, 3) if max(abs(i), abs(j)) == 2]
    for x, y in P:
        s += cara_tapa(min(x, 0) if abs(y) < .01 else x - .02, min(y, 0) if abs(x) < .01 else y - .02, max(x, 0) if abs(y) < .01 else x + .02, max(y, 0) if abs(x) < .01 else y + .02, .101, '#8b5cf6')
    todo = [(x + y, disco(x, y, .25, .5, .1, ('#ff6672', '#b3121f') if k % 5 == 0 else ('#a78bfa', '#5b34c4')) + disco(x, y, .25, .02, .38, ('none', '#ffffff55'))) for k, (x, y) in enumerate(P)]
    centro = caja(0, 0, 1.5, 1.5, 1.5, .1, ('#54409a', '#2f2459', '#1e173c'), '#b39bff')
    for k in range(4):
        z = .3 + k * .32
        centro += cara_izq(-.6, .6, .75, z, z + .2, '#120d22') + cara_izq(-.5, -.5 + (.9, .6, .75, .4)[k], .755, z + .07, z + .13, ROJO if k == 1 else MORADO) + cara_der(.75, -.6, .6, z, z + .2, '#0d0919')
    todo.append((0, centro))
    return s + ''.join(d for _, d in sorted(todo, key=lambda t: t[0]))


def gasolinera():
    s = halo(0, 0, 3, ROJO, .6) + caja(0, 0, 3.8, 3, .1, 0, ('#2b2444', '#1c1632', '#130f24'), '#6d5aa8')
    poste = lambda x, y: caja(x, y, .16, .16, 2, .1, ('#e9e4ff', '#8f88a8', '#6a6480'))
    def bomba(x):
        return (caja(x, 0, .95, .8, .12, .1, ('#8f88a8', '#5d5776', '#45405c')) + caja(x, 0, .55, .45, 1.1, .22, ('#f1ecfb', '#e5182c', '#8d0f1c')) + cara_izq(x - .2, x + .2, .23, .85, 1.18, '#120d22')
                + cara_izq(x - .14, x + .1, .235, .98, 1.06, '#4ade80', 'class="late"') + cara_izq(x - .2, x + .2, .23, .4, .72, '#fff') + caja(x + .34, .1, .1, .14, .4, .6, ('#3a3650', '#1b1728', '#110e1b')))
    s += poste(-1.4, -.9) + poste(1.4, -.9) + bomba(-.85) + bomba(.85) + poste(-1.4, .9) + poste(1.4, .9)
    s += caja(0, 0, 3.5, 2.5, .36, 2.1, ('#f1ecfb', '#e5182c', '#8d0f1c'), '#fff') + cara_izq(-1.75, 1.75, 1.25, 2.1, 2.17, '#fff') + cara_der(1.75, -1.25, 1.25, 2.1, 2.17, '#cfc7e2')
    return s


ESTACIONES = [bloques, minisumo, tienda, robot, equipo, clientes, plataforma, titulo, rescate, gasolinera, empresa]


def mundo(logo):
    n = len(ESTACIONES)
    x0, x1 = -3.2, (n - 1) * PASO + 1
    piso = ''
    for i in range(int(x0) - 5, int(x1) + 8):
        (a, b), (c, d) = iso(i, -6), iso(i, 6)
        piso += f'M{a:.0f} {b:.0f}L{c:.0f} {d:.0f}'
    for j in range(-6, 7):
        (a, b), (c, d) = iso(x0 - 5, j), iso(x1 + 7, j)
        piso += f'M{a:.0f} {b:.0f}L{c:.0f} {d:.0f}'
    Y = 2.75                                                              # la carretera corre enfrente de las estaciones
    (a, b), (c, d) = iso(x0 - 4, Y), iso(x1 + 4, Y)
    (e, f), (g, h) = iso(0, Y), iso((n - 1) * PASO, Y)
    s = f'<path d="{piso}" stroke="#8b7bd8" stroke-opacity=".10" stroke-width="2"/><path d="M{a:.0f} {b:.0f}L{c:.0f} {d:.0f}" stroke="#1d1636" stroke-width="66" stroke-linecap="round"/><path d="M{a:.0f} {b:.0f}L{c:.0f} {d:.0f}" stroke="#4b3d7c" stroke-width="4" stroke-dasharray="26 26"/>'
    s += f'<path id="ruta" pathLength="1" d="M{e:.0f} {f:.0f}L{g:.0f} {h:.0f}" stroke="{ROJO}" stroke-width="9" stroke-linecap="round" stroke-dasharray="1" stroke-dashoffset="1"/>'
    for i, fn in enumerate(ESTACIONES):
        x, y = iso(i * PASO, 0)
        px, py = iso(0, Y)
        s += f'<g transform="translate({x:.0f} {y:.0f})"><circle class="nodo" cx="{px:.0f}" cy="{py:.0f}" r="15" fill="#07060d" stroke="{ROJO}" stroke-width="7"/><g class="est">{fn()}{logo if i == n - 1 else ""}</g></g>'
    defs = f'<defs><radialGradient id="cr"><stop offset="0" stop-color="{ROJO}"/><stop offset="1" stop-color="{ROJO}" stop-opacity="0"/></radialGradient><radialGradient id="cm"><stop offset="0" stop-color="{MORADO}"/><stop offset="1" stop-color="{MORADO}" stop-opacity="0"/></radialGradient></defs>'
    dx, dy = iso(PASO, 0)
    return f'<svg class="mundo-camino" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" fill="none" aria-hidden="true" data-dx="{dx:.1f}" data-dy="{dy:.1f}">{defs}<g id="camara">{s}</g></svg>'


def logo_azotea(svg):
    """Logo de CometaX acostado en la azotea del último edificio, con grosor."""
    x, y = iso(0, 0, .14 + 4 * .74)
    uno = lambda k, c: f'<g transform="translate(0 {-k * 2})" color="{c}"><g transform="matrix(.866 .5 -.866 .5 {x:.0f} {y:.0f}) scale(.56) translate(-141 -111)">{svg}</g></g>'
    return ''.join(uno(k, ROJO_O) for k in range(7)) + uno(7, '#ffffff')
