import tkinter as tk
from tkinter import messagebox, filedialog, ttk
import os

from input_reader import leer_archivo_entrada
from dzn_generator import generar_dzn
from minizinc_runner import ejecutar_minizinc
from output_parser import parsear_salida


class MinPolGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("MinPol - Minimización de Polarización")

        # Variables básicas
        self.n_var = tk.IntVar()
        self.m_var = tk.IntVar()
        self.ct_var = tk.DoubleVar()
        self.max_movs_var = tk.IntVar()

        # Datos complejos
        self.p = []
        self.v = []
        self.s = []

        self._crear_layout()

    # ----------------- LAYOUT -----------------

    def _crear_layout(self):
        frame_entrada = ttk.LabelFrame(self.root, text="Entrada del problema")
        frame_entrada.grid(row=0, column=0, padx=10, pady=10, sticky="ew")

        self._crear_campos_basicos(frame_entrada)
        self._crear_botones(frame_entrada)

        self.frame_tablas = ttk.LabelFrame(self.root, text="Datos cargados")
        self.frame_tablas.grid(row=1, column=0, padx=10, pady=10, sticky="ew")

        self.frame_salida = ttk.LabelFrame(self.root, text="Resultado")
        self.frame_salida.grid(row=2, column=0, padx=10, pady=10, sticky="ew")

    def _crear_campos_basicos(self, frame):
        ttk.Label(frame, text="Número de personas (n)").grid(row=0, column=0)
        ttk.Entry(frame, textvariable=self.n_var, width=10).grid(row=0, column=1)

        ttk.Label(frame, text="Número de opiniones (m)").grid(row=1, column=0)
        ttk.Entry(frame, textvariable=self.m_var, width=10).grid(row=1, column=1)

        ttk.Label(frame, text="Costo máximo (ct)").grid(row=2, column=0)
        ttk.Entry(frame, textvariable=self.ct_var, width=10).grid(row=2, column=1)

        ttk.Label(frame, text="Movimientos máximos").grid(row=3, column=0)
        ttk.Entry(frame, textvariable=self.max_movs_var, width=10).grid(row=3, column=1)

    def _crear_botones(self, frame):
        ttk.Button(
            frame,
            text="Cargar archivo de entrada (.txt)",
            command=self.cargar_archivo
        ).grid(row=4, column=0, columnspan=2, pady=5)

        ttk.Button(
            frame,
            text="Ejecutar modelo",
            command=self.ejecutar_modelo
        ).grid(row=5, column=0, columnspan=2, pady=5)

    # ----------------- CARGA DE ARCHIVO -----------------

    def cargar_archivo(self):
        ruta = filedialog.askopenfilename(
            title="Seleccionar archivo de entrada",
            filetypes=[("Archivos de texto", "*.txt")]
        )

        if not ruta:
            return

        try:
            datos = leer_archivo_entrada(ruta)

            self.n_var.set(datos["n"])
            self.m_var.set(datos["m"])
            self.ct_var.set(datos["ct"])
            self.max_movs_var.set(datos["maxMovs"])

            self.p = datos["p"]
            self.v = datos["v"]
            self.s = datos["s"]

            self._mostrar_datos_cargados()

            messagebox.showinfo("Correcto", "Archivo cargado exitosamente")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ----------------- MOSTRAR DATOS -----------------

    def _mostrar_datos_cargados(self):
        for widget in self.frame_tablas.winfo_children():
            widget.destroy()

        ttk.Label(self.frame_tablas, text="Distribución p").grid(row=0, column=0)
        ttk.Label(self.frame_tablas, text=str(self.p)).grid(row=0, column=1)

        ttk.Label(self.frame_tablas, text="Valores v").grid(row=1, column=0)
        ttk.Label(self.frame_tablas, text=str(self.v)).grid(row=1, column=1)

        ttk.Label(self.frame_tablas, text="Resistencias s").grid(row=2, column=0)

        for i, fila in enumerate(self.s):
            ttk.Label(
                self.frame_tablas,
                text=f"Opinión {i+1}: {fila}"
            ).grid(row=3+i, column=1, sticky="w")

    # ----------------- EJECUCIÓN -----------------

    def ejecutar_modelo(self):
        from tkinter import messagebox
        messagebox.showinfo("DEBUG", "Entré a ejecutar_modelo")
        try:
            import os

            base_dir = os.getcwd()
            datos_dir = os.path.join(base_dir, "DatosProyecto")
            os.makedirs(datos_dir, exist_ok=True)
            
            ruta_dzn = os.path.join(datos_dir, "DatosProyecto.dzn")

            generar_dzn(
                n=self.n_var.get(),
                m=self.m_var.get(),
                p=self.p,
                v=self.v,
                s=self.s,
                ct=self.ct_var.get(),
                max_movs=self.max_movs_var.get(),
                ruta_salida=ruta_dzn
            )

            from tkinter import messagebox

            salida = ejecutar_minizinc(
                "Proyecto.mzn",
                ruta_dzn
            )

            messagebox.showinfo("Salida MiniZinc", salida)
            return
            polarizacion, matrices = parsear_salida(
                salida,
                self.m_var.get()
            )

            self._mostrar_resultado(polarizacion, matrices)

        except Exception as e:
            messagebox.showerror("Error de ejecución", str(e))

    # ----------------- RESULTADO -----------------

    def _mostrar_resultado(self, polarizacion, matrices):
        for widget in self.frame_salida.winfo_children():
            widget.destroy()

        ttk.Label(
            self.frame_salida,
            text=f"Polarización final: {polarizacion}",
            font=("Arial", 12, "bold")
        ).grid(row=0, column=0, pady=5)

        fila = 1
        for resistencia, matriz in matrices.items():
            ttk.Label(
                self.frame_salida,
                text=f"Resistencia {resistencia}"
            ).grid(row=fila, column=0, sticky="w")
            fila += 1

            for r in matriz:
                ttk.Label(
                    self.frame_salida,
                    text=str(r)
                ).grid(row=fila, column=0, sticky="w")
                fila += 1