from normalizador import a_int
from normalizador import float_a_entero_decimal


def leer_archivo_entrada(ruta):
    with open(ruta, "r", encoding="utf-8") as f:
        lineas = [l.strip() for l in f.readlines() if l.strip()]

    idx = 0

    n = a_int(lineas[idx])
    idx += 1

    m = a_int(lineas[idx])
    idx += 1

    p = [a_int(x) for x in lineas[idx].split(",")]
    idx += 1

    v = v = [float_a_entero_decimal(x, decimales=3) for x in lineas[idx].split(",")]
    idx += 1

    s = []
    for _ in range(m):
        fila = [a_int(x) for x in lineas[idx].split(",")]
        s.append(fila)
        idx += 1

    ct = a_int(lineas[idx])
    idx += 1

    max_movs = a_int(lineas[idx])

    return {
        "n": n,
        "m": m,
        "p": p,
        "v": v,
        "s": s,
        "ct": ct,
        "maxMovs": max_movs
    }
