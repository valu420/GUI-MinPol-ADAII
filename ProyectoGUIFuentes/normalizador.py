def a_int(x):
    """
    Convierte cualquier valor numérico a int de forma segura.
    """
    if isinstance(x, bool):
        return int(x)

    try:
        return int(float(x))
    except (ValueError, TypeError):
        raise ValueError(f"No se puede convertir a entero: {x}")

def float_a_entero_decimal(x, decimales=3):
    """
    Convierte un float como 0.178 en 178 (si decimales=3).
    """
    try:
        return int(round(float(x) * (10 ** decimales)))
    except (ValueError, TypeError):
        raise ValueError(f"No se puede convertir a entero decimal: {x}")
