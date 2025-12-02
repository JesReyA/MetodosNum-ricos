#Descartes con raices
#Newton
#Newton Modificado
#Diferenciacion
#Matrices de rotacion

import customtkinter as ctk
from tkinter import messagebox
import sympy as sp

# IMPORTS
from MatricesRotacionGrados import MatrizRotacion
from MatricesRotacion2DGrados import MatrizRotacion2D
# Nuevos imports
from MatricesRotacionRadianes import MatrizRotacionRadianes
from MatricesRotacion2DRadianes import MatrizRotacion2DRadianes

from DescartesRaices import DescartesRaices
from Newton import Newton
from NewtonModificado import NewtonModificado
from DiferenciacionNumerica import DiferenciacionNumerica

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

NEON_BLUE = "#00f2ff"
NEON_HOVER = "#00c0cc"
DARK_BG = "#2b2b2b"
TEXT_COLOR = "white"


class NeonEntry(ctk.CTkEntry):
    def __init__(self, master, **kwargs):
        super().__init__(master, border_width=1, border_color=DARK_BG, **kwargs)
        self.bind("<FocusIn>", self.on_focus_in)
        self.bind("<FocusOut>", self.on_focus_out)

    def on_focus_in(self, event): self.configure(border_color=NEON_BLUE, border_width=2)

    def on_focus_out(self, event): self.configure(border_color=DARK_BG, border_width=1)


class NumericalMethodsApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # INSTANCIAS LÓGICAS
        self.logic_matrices_deg = MatrizRotacion(None)
        self.logic_matrices_2d_deg = MatrizRotacion2D(None)

        # Nuevas instancias para Radianes
        self.logic_matrices_rad = MatrizRotacionRadianes(None)
        self.logic_matrices_2d_rad = MatrizRotacion2DRadianes(None)

        self.logic_descartes = DescartesRaices()
        self.logic_newton = Newton()
        self.logic_newton_mod = NewtonModificado()
        self.logic_derivada = DiferenciacionNumerica()

        # Variables de estado
        self.last_func_n = ""
        self.last_x0_n = ""
        self.last_func_nm = ""
        self.last_x0_nm = ""

        self.title("Numerical Methods Solver")
        self.geometry("950x750")
        self.resizable(True, True)
        self.after(0, lambda: self.state('zoomed'))

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar_frame = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(5, weight=1)

        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="MÉTODOS\nNUMÉRICOS",
                                       font=ctk.CTkFont(size=20, weight="bold"), text_color=TEXT_COLOR)
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        # MENU ACTUALIZADO CON 4 OPCIONES DE MATRICES
        self.method_option_menu = ctk.CTkOptionMenu(self.sidebar_frame,
                                                    values=[
                                                        "Descartes (Fórmula General)",
                                                        "Diferenciación Numérica",
                                                        "Newton",
                                                        "Newton Modificado",
                                                        "Matrices de Rotación (Grados)",
                                                        "Matrices de Rotación (Radianes)",
                                                        "Matrices de Rotación 2D (Grados)",
                                                        "Matrices de Rotación 2D (Radianes)"
                                                    ],
                                                    command=self.change_method_event)
        self.method_option_menu.grid(row=2, column=0, padx=20, pady=10)

        self.calc_button = ctk.CTkButton(self.sidebar_frame, text="CALCULAR", height=40,
                                         font=ctk.CTkFont(size=15, weight="bold"), fg_color=NEON_BLUE,
                                         hover_color=NEON_HOVER, border_color=NEON_BLUE, border_width=2,
                                         text_color="black", command=self.calculate_event)
        self.calc_button.grid(row=3, column=0, padx=20, pady=20)

        self.main_frame = ctk.CTkFrame(self, corner_radius=20, fg_color="transparent")
        self.main_frame.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

        self.title_label = ctk.CTkLabel(self.main_frame, text="", font=ctk.CTkFont(size=28, weight="bold"),
                                        text_color=TEXT_COLOR)
        self.title_label.pack(pady=(10, 20))

        self.input_container = ctk.CTkFrame(self.main_frame, fg_color=DARK_BG, corner_radius=15)
        self.input_container.pack(fill="x", padx=20, pady=10)

        self.result_label = ctk.CTkLabel(self.main_frame, text="Consola de Resultados:",
                                         font=ctk.CTkFont(size=16, weight="bold"), text_color=NEON_BLUE, anchor="w")
        self.result_label.pack(pady=(20, 5), padx=20, fill="x")

        self.result_textbox = ctk.CTkTextbox(self.main_frame, height=200, corner_radius=15, border_width=2,
                                             border_color=NEON_BLUE, fg_color=DARK_BG, text_color=TEXT_COLOR,
                                             font=ctk.CTkFont(family="Consolas", size=12))
        self.result_textbox.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        self.result_textbox.configure(state="disabled")

        self.entries = {}
        self.change_method_event("Descartes (Fórmula General)")

    def clean_inputs(self):
        for widget in self.input_container.winfo_children(): widget.destroy()
        self.entries = {}

    def create_entry(self, label_text, key):
        lbl = ctk.CTkLabel(self.input_container, text=label_text, font=ctk.CTkFont(size=14), text_color=TEXT_COLOR)
        lbl.pack(pady=(10, 5), padx=20, anchor="w")
        entry = NeonEntry(self.input_container, placeholder_text=f"Ingresa {label_text.lower()}...", height=35)
        entry.pack(pady=(0, 10), padx=20, fill="x")
        self.entries[key] = entry

    def create_horizontal_group(self, title, placeholders, keys):
        lbl = ctk.CTkLabel(self.input_container, text=title, font=ctk.CTkFont(size=14), text_color=TEXT_COLOR)
        lbl.pack(pady=(10, 5), padx=20, anchor="w")
        row_frame = ctk.CTkFrame(self.input_container, fg_color="transparent")
        row_frame.pack(pady=(0, 10), padx=20, fill="x")
        for i in range(3):
            entry = NeonEntry(row_frame, placeholder_text=placeholders[i], height=35, justify="center")
            entry.pack(side="left", fill="x", expand=True, padx=(0 if i == 0 else 10, 0))
            self.entries[keys[i]] = entry

    def create_horizontal_pair(self, title, placeholders, keys):
        lbl = ctk.CTkLabel(self.input_container, text=title, font=ctk.CTkFont(size=14), text_color=TEXT_COLOR)
        lbl.pack(pady=(10, 5), padx=20, anchor="w")
        row_frame = ctk.CTkFrame(self.input_container, fg_color="transparent")
        row_frame.pack(pady=(0, 10), padx=20, fill="x")
        for i in range(2):
            entry = NeonEntry(row_frame, placeholder_text=placeholders[i], height=35, justify="center")
            entry.pack(side="left", fill="x", expand=True, padx=(0 if i == 0 else 10, 0))
            self.entries[keys[i]] = entry

    def change_method_event(self, new_method):
        self.clean_inputs()
        self.title_label.configure(text=new_method)
        self.result_textbox.configure(state="normal")
        self.result_textbox.delete("1.0", "end")
        self.result_textbox.configure(state="disabled")

        if "Matrices de Rotación (Grados)" == new_method or "Matrices de Rotación (Radianes)" == new_method:
            self.create_horizontal_group("Vector Coordenadas (V):", ["x", "y", "z"], ["vec_x", "vec_y", "vec_z"])
            label_ang = "Ángulos (Grados):" if "Grados" in new_method else "Ángulos (Radianes):"
            self.create_horizontal_group(label_ang, ["α (Alpha)", "β (Beta)", "γ (Gamma)"], ["alpha", "beta", "gamma"])
            self.create_horizontal_group("Orden (escribe x, y, o z):", ["1ª Rotación", "2ª Rotación", "3ª Rotación"],
                                         ["rot_1", "rot_2", "rot_3"])

        elif "Matrices de Rotación 2D" in new_method:
            self.create_horizontal_pair("Vector 2D (V):", ["x", "y"], ["vec2d_x", "vec2d_y"])
            label_ang = "Ángulo de Rotación (Grados):" if "Grados" in new_method else "Ángulo de Rotación (Radianes):"
            self.create_entry(label_ang, "alpha_2d")

        elif new_method == "Descartes (Fórmula General)":
            self.create_entry("Polinomio (ej. x**2 + 5x + 9)", "polynomial")

        elif new_method == "Diferenciación Numérica":
            self.create_entry("Función f(x)", "func_diff")
            self.create_entry("Punto a evaluar (x)", "x_val")
            self.create_entry("Tamaño de paso (h)", "h_val")

        elif new_method in ["Newton", "Newton Modificado"]:
            self.create_entry("Función f(x)", "func")
            self.create_entry("Valor inicial x0", "x0")

    def format_matrix_string(self, name, matrix):
        try:
            mat_float = sp.N(matrix)
            s = f"--- {name} ---\n"
            rows = mat_float.rows
            cols = mat_float.cols
            for i in range(rows):
                line = "[ "
                for j in range(cols):
                    val = mat_float[i, j]
                    line += f"{float(val):>18.10f} "
                line += "]\n"
                s += line
            s += "\n"
            return s
        except Exception as e:
            return f"--- {name} ---\n{str(matrix)}\n"

    def append_result(self, text):
        self.result_textbox.configure(state="normal")
        self.result_textbox.insert("end", text + "\n")
        self.result_textbox.configure(state="disabled")
        self.result_textbox.see("end")

    def overwrite_result(self, text):
        self.result_textbox.configure(state="normal")
        self.result_textbox.delete("1.0", "end")
        self.result_textbox.insert("0.0", text + "\n")
        self.result_textbox.configure(state="disabled")

    def calculate_event(self):
        method = self.method_option_menu.get()
        try:
            # --- DIFERENCIACIÓN ---
            if method == "Diferenciación Numérica":
                f_str = self.entries["func_diff"].get()
                x_val = self.entries["x_val"].get()
                h_val = self.entries["h_val"].get()
                res = self.logic_derivada.calcular(f_str, x_val, h_val)
                self.overwrite_result(res)

            # --- MATRICES 2D (GRADOS Y RADIANES) ---
            elif "Matrices de Rotación 2D" in method:
                vx = float(self.entries["vec2d_x"].get())
                vy = float(self.entries["vec2d_y"].get())
                alpha = float(self.entries["alpha_2d"].get())

                # Seleccionar lógica según el nombre
                logic = self.logic_matrices_2d_deg if "Grados" in method else self.logic_matrices_2d_rad

                vector_dado = logic.crearVector(vx, vy)
                vector_rotado = logic.rotarMatriz(alpha, vector_dado)

                tipo = "Grados" if "Grados" in method else "Radianes"
                output = f"Rotación 2D ({tipo} - Ángulo: {alpha})\n\n"
                output += self.format_matrix_string("VECTOR ORIGINAL", vector_dado)
                output += self.format_matrix_string("VECTOR ROTADO", vector_rotado)

                modulo = logic.obtenerModulo(vector_rotado)
                output += f"\nMódulo: {modulo.evalf(30)}"
                self.overwrite_result(output)

            # --- MATRICES 3D (GRADOS Y RADIANES) ---
            elif "Matrices de Rotación" in method:
                vx = float(self.entries["vec_x"].get())
                vy = float(self.entries["vec_y"].get())
                vz = float(self.entries["vec_z"].get())
                alpha = float(self.entries["alpha"].get())
                beta = float(self.entries["beta"].get())
                gamma = float(self.entries["gamma"].get())
                r1 = self.entries["rot_1"].get().strip().lower()
                r2 = self.entries["rot_2"].get().strip().lower()
                r3 = self.entries["rot_3"].get().strip().lower()

                # Seleccionar lógica
                logic = self.logic_matrices_deg if "Grados" in method else self.logic_matrices_rad

                vector_dado = logic.crearVector(vx, vy, vz)
                vector_final = logic.rotarMatriz(r1, r2, r3, alpha, beta, gamma, vector_dado)

                tipo = "Grados" if "Grados" in method else "Radianes"
                output = f"Rotación 3D ({tipo})\nOrden: {r1} -> {r2} -> {r3}\n\n"
                output += self.format_matrix_string("VECTOR RESULTANTE", vector_final)
                modulo = logic.obtenerModulo(vector_final)
                output += f"\nMódulo: {modulo.evalf(30)}"
                self.overwrite_result(output)

            # --- NEWTON (MODIFICADO PARA 30 DECIMALES) ---
            elif method == "Newton":
                func_str = self.entries["func"].get()
                x0_str = self.entries["x0"].get()
                if func_str != self.last_func_n or x0_str != self.last_x0_n:
                    self.logic_newton.condicionInicial = float(x0_str)
                    self.logic_newton.cantidadIteraciones = 0
                    self.last_func_n = func_str
                    self.last_x0_n = x0_str
                    self.overwrite_result(f"--- NEWTON STANDARD ---\nInicio: x0 = {x0_str}")

                nuevo_valor = self.logic_newton.hacerIteracion(func_str)

                # Modificación para mostrar 30 decimales usando SymPy
                val_fmt = ""
                if hasattr(nuevo_valor, 'evalf'):
                    val_fmt = f"{nuevo_valor.evalf(40):.30f}"
                else:
                    val_fmt = f"{sp.Float(nuevo_valor, 40):.30f}"

                self.append_result(f"Iteración {self.logic_newton.cantidadIteraciones}: x = {val_fmt}")

            # --- NEWTON MODIFICADO (MODIFICADO PARA 30 DECIMALES) ---
            elif method == "Newton Modificado":
                func_str = self.entries["func"].get()
                x0_str = self.entries["x0"].get()
                if func_str != self.last_func_nm or x0_str != self.last_x0_nm:
                    self.logic_newton_mod.condicionInicial = float(x0_str)
                    self.logic_newton_mod.cantidadIteraciones = 0
                    self.last_func_nm = func_str
                    self.last_x0_nm = x0_str
                    self.overwrite_result(f"--- NEWTON MODIFICADO ---\nInicio: x0 = {x0_str}")

                nuevo_valor = self.logic_newton_mod.hacerIteracion(func_str)

                # Modificación para mostrar 30 decimales usando SymPy
                val_fmt = ""
                if hasattr(nuevo_valor, 'evalf'):
                    val_fmt = f"{nuevo_valor.evalf(40):.30f}"
                else:
                    val_fmt = f"{sp.Float(nuevo_valor, 40):.30f}"

                self.append_result(f"Iteración {self.logic_newton_mod.cantidadIteraciones}: x = {val_fmt}")

            # --- DESCARTES ---
            elif method == "Descartes (Fórmula General)":
                poly_str = self.entries["polynomial"].get()
                res = self.logic_descartes.hacerDescartes(poly_str)
                self.overwrite_result(res)

            else:
                self.overwrite_result("Método pendiente.")

        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error: {e}")


if __name__ == "__main__":
    app = NumericalMethodsApp()
    app.mainloop()