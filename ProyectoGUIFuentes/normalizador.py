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