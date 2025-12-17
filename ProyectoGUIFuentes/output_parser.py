def parsear_salida(salida, m):
    lineas = [l.strip() for l in salida.splitlines() if l.strip()]

    idx = 0
    polarizacion = int(float(lineas[idx]))
    idx += 1

    resultados = {}

    for _ in range(3):
        resistencia = int(lineas[idx])
        idx += 1

        matriz = []
        for _ in range(m):
            fila = list(map(int, lineas[idx].split(",")))
            matriz.append(fila)
            idx += 1

        resultados[resistencia] = matriz

    return polarizacion, resultados
