def generar_dzn(n, m, p, v, s, ct, max_movs, ruta_salida):
    with open(ruta_salida, "w", encoding="utf-8") as f:
        f.write(f"n = {int(n)};\n")
        f.write(f"m = {int(m)};\n")

        f.write("p = [")
        f.write(",".join(str(int(x)) for x in p))
        f.write("];\n")

        f.write("v = [")
        f.write(",".join(str(int(x)) for x in v))
        f.write("];\n")

        f.write(f"s = array2d(1..{m}, 1..3, [\n")
        filas = []
        for fila in s:
            fila_int = [int(x) for x in fila]   # ESTA LÍNEA ES LA CLAVE
            filas.append(",".join(map(str, fila_int)))
        f.write(",\n".join(filas))
        f.write("\n]);\n")

        f.write(f"ct = {int(ct)};\n")
        f.write(f"maxMovs = {int(max_movs)};\n")