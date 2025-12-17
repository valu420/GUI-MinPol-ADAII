import subprocess

def ejecutar_minizinc(modelo_mzn, datos_dzn):
    comando = [
        r"C:\Archivos de programa\MiniZinc\minizinc.exe",
        modelo_mzn,
        datos_dzn
    ]

    try:
        resultado = subprocess.run(
            comando,
            capture_output=True,
            text=True,
            check=True
        )
        return resultado.stdout
    except subprocess.CalledProcessError as e:
        return f"ERROR:\n{e.stderr}"