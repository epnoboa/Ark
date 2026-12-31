"""Miniaturas de la portada del blog. Uso: python3 _build/miniaturas.py -> miniaturas/<slug>.svg (480 x 420)."""
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "miniaturas"
NV, AZ, GR, PA = "#0f2540", "#3f5d7a", "#8fa5b8", "#d3dce3"      # azul oscuro, azul, azul grisáceo, azul pálido
BG, BC, BL, TE, TD = "#dcc9ad", "#efe4d2", "#fdfcf9", "#c8623a", "#9f4827"  # beige, beige claro, blanco, terracota
P1, P2, P3 = "#b87b57", "#c98f69", "#98613f"                     # tonos de piel
PE = "#2a1c18"                                                   # pelo

def r(x, y, w, h, f, rx=0, ex=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"' + (f' rx="{rx}"' if rx else "") + f'{ex}/>'
def p(d, f, ex=""): return f'<path d="{d}" fill="{f}"{ex}/>'
def l(d, c, w, ex=""): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{ex}/>'
def c(x, y, R, f): return f'<circle cx="{x}" cy="{y}" r="{R}" fill="{f}"/>'
def g(s, x=0, y=0, k=1, rot=0): return f'<g transform="translate({x} {y})' + (f' rotate({rot})' if rot else "") + (f' scale({k})' if k != 1 else "") + f'">{s}</g>'
def fondo(suelo=348): return r(0, 0, 480, 420, PA) + r(0, suelo, 480, 420 - suelo, BG)
def ventana(x, y, w, h, marco=BL): return r(x, y, w, h, marco) + r(x + 5, y + 5, w - 10, h - 10, AZ) + r(x + w / 2 - 2, y, 4, h, marco)
def visto(x, y, k=1, col=BL, w=9): return l(f"M{x-13*k} {y}l{9*k} {10*k} {18*k} {-20*k}", col, w)

def persona(piel, pelo, ropa, corte="corto", casco=None, cuello=BL):
    """Busto con origen en la base del cuello."""
    s = ""
    if corte == "largo": s += p("M-40 -62C-42 -108 42 -108 40 -62L46 14H-46Z", pelo)
    s += p("M-66 260V52C-66 16 -44 2 -18 0H18C44 2 66 16 66 52V260Z", ropa)
    s += p("M-18 0L0 26L18 0L12 -8H-12Z", cuello) + p("M-13 -30H13V2L0 16L-13 2Z", piel)
    s += p("M-13 -20C-4 -8 6 -8 13 -20V-12C6 -2 -4 -2 -13 -12Z", "#000", ' opacity=".14"')
    s += c(-32, -52, 7, piel) + c(32, -52, 7, piel) + p("M-32 -72C-32 -100 32 -100 32 -72V-48C32 -4 -32 -4 -32 -48Z", piel)
    if casco: s += p("M-40 -70C-40 -124 40 -124 40 -70Z", casco) + r(-48, -76, 96, 10, casco, 5) + r(-6, -106, 12, 28, PA, 4)
    elif corte == "corto": s += p("M-35 -58C-42 -112 42 -112 35 -58C32 -72 22 -78 10 -78C-8 -76 -28 -80 -35 -58Z", pelo)
    else: s += p("M-35 -52C-42 -110 42 -110 35 -52C30 -74 14 -82 -4 -84C-14 -72 -30 -70 -35 -52Z", pelo)
    s += c(-12, -49, 3.6, NV) + c(12, -49, 3.6, NV) + l("M-9 -31C-4 -26 4 -26 9 -31", TD, 3.4)
    return s
def brazo(d, ropa, piel, mx, my, w=32): return l(d, ropa, w) + c(mx, my, 15, piel)

def hoja(w, h, filas=4, vistos=True):
    s = r(6, 7, w, h, NV, 0, ' opacity=".16"') + r(0, 0, w, h, BL)
    paso = (h - 34) / filas
    for i in range(filas):
        y = 28 + i * paso
        if vistos: s += r(14, y - 9, 20, 20, TE if i < filas - 1 else PA, 3) + (l(f"M18 {y+1}l5 5 8 -9", BL, 3.6) if i < filas - 1 else "")
        s += r(44 if vistos else 14, y - 4, (w - 60 if vistos else w - 28) * (1 if i % 2 == 0 else .72), 9, GR, 4)
    return s
def portapapeles(w, h, filas=4): return r(-9, -12, w + 18, h + 22, AZ, 6) + hoja(w, h, filas) + r(w / 2 - 22, -22, 44, 20, NV, 5)
def plano(w, h, esc=1):
    a = f' stroke="{BL}" stroke-width="{5*esc}" stroke-linejoin="round" stroke-linecap="square"'
    m = 14 * esc
    return (r(6, 7, w, h, NV, 0, ' opacity=".16"') + r(0, 0, w, h, AZ)
        + f'<path d="M{m} {m}H{w-m}V{h-m}H{w*.62}M{w*.44} {h-m}H{m}V{m}M{w*.5} {m}V{h*.34}M{w*.5} {h*.52}V{h*.6}H{w-m}M{m} {h*.58}H{w*.26}" fill="none"{a}/>')
def carpeta(w, h, col=TE, osc=TD):
    return r(12, -12, w - 24, 40, BL) + p(f"M0 0H{w*.36}L{w*.46} 14H{w}V{h}H0Z", osc) + r(0, 24, w, h - 24, col)
def rollo(largo): return r(0, -15, largo, 30, BL, 6) + r(largo * .42, -15, 13, 30, TE) + f'<ellipse cx="{largo-3}" cy="0" rx="7" ry="15" fill="{GR}"/><ellipse cx="{largo-3}" cy="0" rx="3" ry="7" fill="{AZ}"/>'
def arbol(x, y, k=1): return g(r(-5, -40, 10, 40, TD) + f'<ellipse cx="0" cy="-74" rx="32" ry="44" fill="{AZ}"/>', x, y, k)

def casa_clasica(col=BC, techo=TE):
    """Casa de una planta a dos aguas, 200 x 190, origen en la esquina inferior izquierda."""
    return (r(14, -118, 172, 118, col) + p("M-8 -112L100 -190L208 -112Z", techo) + p("M100 -190L208 -112H186L100 -174L14 -112H-8Z", TD)
        + r(82, -76, 40, 76, NV) + c(114, -36, 3.5, BL) + ventana(28, -84, 42, 44) + ventana(134, -84, 42, 44))
def casa_dos(col=BC, w=220):
    """Casa de dos plantas, cubierta plana, origen en la esquina inferior izquierda."""
    return (r(0, -112, w, 112, BL) + r(18, -214, w - 18, 102, col) + r(8, -226, w + 2, 14, NV) + r(-10, -120, w + 20, 12, NV)
        + ventana(38, -190, 60, 52) + ventana(w - 86, -190, 60, 52) + r(24, -82, 46, 82, TE) + c(61, -40, 3.5, BL) + ventana(w - 116, -84, 88, 50))

def e1():
    s = fondo()
    x = 190
    s += r(x, 236, 250, 112, BC) + ventana(x + 146, 262, 74, 52) + r(x + 78, 266, 46, 82, NV)
    s += r(x - 10, 224, 270, 16, NV) + r(x - 10, 112, 270, 16, NV)
    s += "".join(r(x + d, 128, 14, 96, AZ) for d in (4, 80, 156, 232)) + r(x + 170, 176, 62, 48, TE)
    s += "".join(l(f"M{x+171} {y}H{x+231}", BC, 3) for y in (192, 208)) + "".join(l(f"M{x+d} {a}V{b}", BC, 3) for d, a, b in ((190, 177, 191), (212, 177, 191), (201, 193, 207), (222, 193, 207), (190, 209, 223), (212, 209, 223)))
    s += "".join(l(f"M{x+d} 110V84", AZ, 5) for d in (8, 14, 84, 90, 160, 166, 236, 242))
    s += g(rollo(150), 182, 312, 1, -52)
    s += g(persona(P1, PE, NV, casco=BL), 122, 212, 1.12)
    s += g(carpeta(134, 104), 92, 300) + c(159, 366, 25, BL) + visto(160, 365, 1.05, TE, 8)
    s += brazo("M58 280C44 330 58 356 84 366", AZ, P1, 96, 366, 34) + brazo("M188 280C210 300 214 312 210 318", AZ, P1, 212, 318, 34)
    return s
def e2():
    s = fondo()
    s += g(r(0, -110, 190, 110, BL) + r(40, -206, 150, 96, AZ) + r(28, -218, 176, 14, NV) + r(-12, -120, 180, 14, NV) + r(62, -184, 88, 50, PA) + r(104, -184, 5, 50, AZ) + r(18, -76, 60, 50, AZ) + r(98, -80, 40, 80, TE), 14, 348)
    s += g(casa_clasica(BC, TE), 268, 348, 1.02)
    s += g(portapapeles(136, 172, 4), 172, 212)
    return s
def e3():
    s = fondo(320)
    s += g(plano(150, 104, .9), 22, 288, 1, -7)
    s += g(casa_clasica(BC, TE), 104, 322, 1.24)
    t = r(0, 0, 112, 150, NV, 10) + r(14, 14, 84, 32, PA, 3)
    for i in range(3):
        for j in range(3): t += r(14 + j * 30, 58 + i * 28, 24, 20, TE if (i, j) == (2, 2) else BL, 4)
    s += g(t, 342, 236)
    for i in range(4): s += f'<ellipse cx="276" cy="{388-i*15}" rx="38" ry="13" fill="{TD}"/><ellipse cx="276" cy="{383-i*15}" rx="38" ry="13" fill="{"#e09a4a"}"/>'
    s += f'<ellipse cx="276" cy="338" rx="25" ry="7.5" fill="{BC}"/>'
    s += p("M178 398H246V410H178Z", BL) + "".join(r(x, 398, 3, 7, NV) for x in (192, 206, 220, 234)) + r(132, 344, 70, 66, TE, 14) + c(167, 377, 20, BL) + c(167, 377, 8, NV)
    return s
def e4():
    s = fondo()
    s += g(casa_dos(BC, 216), 46, 348, 1.02)
    s += l("M22 364V96H304V364", TE, 6, ' stroke-dasharray="15 13"') + "".join(c(x, y, 9, TE) for x, y in ((22, 96), (304, 96)))
    s += g(persona(P2, PE, NV, "largo"), 370, 214, 1.12)
    s += g(carpeta(150, 100), 160, 318) + g(plano(142, 100, 1).replace(f'fill="{AZ}"', f'fill="{BL}"').replace(f'stroke="{BL}"', f'stroke="{AZ}"'), 300, 300, 1, -3)
    s += brazo("M306 286C286 314 284 334 294 346", AZ, P2, 300, 350, 32) + brazo("M432 286C456 314 458 334 448 344", AZ, P2, 444, 346, 32)
    return s
def e5():
    s = fondo()
    s += g(casa_dos(BC, 236), 24, 348, 1.12)
    s += brazo("M316 288C290 270 268 240 244 214", AZ, P3, 238, 206, 32) + l("M236 204L218 184", P3, 11)
    s += g(persona(P3, PE, AZ, casco=TE), 372, 214, 1.12)
    s += g(portapapeles(104, 118, 3), 326, 290, 1, 5)
    s += brazo("M436 286C460 320 462 350 442 366", AZ, P3, 434, 368, 32)
    return s
def e6():
    s = r(0, 0, 480, 420, BC) + r(0, 330, 480, 90, BG) + r(0, 320, 480, 12, BL) + r(424, 0, 56, 330, PA)
    s += r(424, 0, 6, 332, GR) + r(270, 40, 116, 104, BL) + r(279, 49, 98, 86, GR) + r(325, 40, 6, 104, BL) + r(270, 88, 116, 6, BL) + r(262, 144, 132, 10, BL)
    s += l("M226 196H414", TE, 6, ' stroke-dasharray="15 12"') + c(422, 196, 11, TE)
    s += g(persona(P1, PE, NV), 108, 204, 1.2)
    s += g(plano(236, 158, 1.5), 226, 246, 1, 0)
    s += r(180, 176, 52, 40, TE, 7) + r(190, 184, 24, 16, BL, 3)
    s += brazo("M172 284C196 268 200 246 196 224", AZ, P1, 198, 216, 36) + brazo("M42 290C40 340 90 362 208 352", AZ, P1, 222, 350, 36)
    return s
def e7():
    s = r(0, 0, 480, 420, PA)
    def q(u, v, z=0): return (round(212 + (u - v) * .98, 1), round(98 + (u + v) * .52 - z, 1))
    def pol(pts, f): return p("M" + "L".join(f"{a} {b}" for a, b in (q(*t) for t in pts)) + "Z", f)
    A, B = 252, 196
    s += pol([(0, B), (A, B), (A, B, -20), (0, B, -20)], TD) + pol([(A, 0), (A, B), (A, B, -20), (A, 0, -20)], "#7f3a20")
    s += pol([(0, 0), (A / 2, 0), (A / 2, B), (0, B)], BC) + pol([(A / 2, 0), (A, 0), (A, B), (A / 2, B)], BG)
    def casita(u, v, techo, w=58, d=66, h=38):
        t = pol([(u, v + d), (u + w, v + d), (u + w, v + d, h), (u, v + d, h)], BL) + pol([(u + w, v), (u + w, v + d), (u + w, v + d, h), (u + w, v, h)], GR)
        t += p("M" + "L".join(f"{a} {b}" for a, b in (q(u + w, v, h), q(u + w, v + d, h), q(u + w, v + d / 2, h + 26))) + "Z", GR)
        t += pol([(u - 5, v + d + 5, h - 3), (u + w + 5, v + d + 5, h - 3), (u + w + 5, v + d / 2, h + 30), (u - 5, v + d / 2, h + 30)], techo)
        t += pol([(u + 20, v + d), (u + 38, v + d), (u + 38, v + d, 27), (u + 20, v + d, 27)], NV)
        return t
    s += casita(26, 48, TE)
    a, b = q(A / 2, 0), q(A / 2, B)
    s += l(f"M{a[0]} {a[1]}L{b[0]} {b[1]}", NV, 7, ' stroke-dasharray="15 13"')
    s += "".join(l(f"M{x} {y}V{y-26}", NV, 6) + c(x, y - 28, 7, TE) for x, y in (a, b)) + casita(A / 2 + 56, 48, AZ)
    t = r(6, 7, 168, 116, NV, 0, ' opacity=".18"') + r(0, 0, 168, 116, BL) + f'<path d="M22 36H146V96H22ZM84 36V96" fill="none" stroke="{NV}" stroke-width="6"/>'
    t += l("M24 19H144M24 12V26M144 12V26", TE, 5)
    return s + g(t, 300, 292)
def e8():
    s = fondo()
    s += arbol(40, 350, .95) + r(84, 40, 236, 16, NV) + r(118, 14, 60, 26, AZ)
    for i, col in enumerate((GR, BC, "#e2a184")):
        y = 56 + i * 98
        s += r(96, y, 212, 98, col) + (r(84, y + 88, 236, 12, NV) if i < 2 else "")
        if i < 2: s += ventana(116, y + 20, 56, 50) + r(200, y + 16, 80, 72, AZ) + r(238, y + 16, 5, 72, BL) + r(188, y + 58, 104, 6, BL) + "".join(r(188 + d, y + 58, 5, 30, BL) for d in (0, 20, 40, 60, 80, 99))
        else: s += ventana(116, y + 22, 56, 44) + r(206, y + 14, 60, 84, NV) + r(234, y + 14, 4, 84, BL)
    s += g(hoja(96, 100, 3, False), 336, 236, 1, 6) + g(plano(100, 90, .9), 322, 258, 1, -6) + g(carpeta(158, 106), 304, 298)
    s += "".join(r(326 + i * 40, 350, 32, 30, k, 3) for i, k in enumerate((GR, BC, "#e2a184")))
    return s
def e9():
    s = fondo(330)
    s += g(casa_clasica(BL, TE), 96, 330, 1.44)
    s += g(persona(P2, PE, AZ, "largo"), 92, 238, .98) + g(persona(P1, PE, TE), 388, 232, .98)
    s += g(persona(P3, PE, NV), 240, 216, 1.04)
    s += brazo("M148 306C160 330 166 340 172 346", NV, P2, 176, 350, 28)
    s += g(plano(146, 96, 1), 168, 312) + g(carpeta(118, 84, BC, BG), 338, 326, 1, -4)
    s += brazo("M296 292C316 312 322 330 318 346", AZ, P3, 314, 350, 28) + brazo("M446 306C462 336 460 356 446 370", TD, P1, 440, 372, 28)
    return s

NOMBRES = ["permiso-de-construccion-guayaquil", "permiso-de-construccion-samborondon-duran", "cuanto-cuesta-construir-una-casa-en-guayaquil",
    "regularizacion-de-viviendas-guayaquil", "inspeccion-final-guayaquil-samborondon-daule", "levantamiento-arquitectonico-casa-guayaquil",
    "division-de-solar-guayaquil", "propiedad-horizontal-guayaquil", "regularizar-casa-heredada-guayaquil"]
if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for n, f in zip(NOMBRES, (e1, e2, e3, e4, e5, e6, e7, e8, e9)):
        (OUT / f"{n}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 420" width="480" height="420">{f()}</svg>\n', encoding="utf-8")
