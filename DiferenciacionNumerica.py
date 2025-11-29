import sympy as sp
from sympy.parsing.sympy_parser import standard_transformations, implicit_multiplication_application, convert_xor, \
    parse_expr


class DiferenciacionNumerica:
    def __init__(self):
        self.x = sp.Symbol('x')

    def _convertir(self, expresion_str):
        if "=" in expresion_str:
            expresion_str = expresion_str.split("=")[-1]

        try:
            transformations = (standard_transformations + (implicit_multiplication_application, convert_xor))
            f_locals = {
                'x': self.x,
                'e': sp.exp(1),
                'pi': sp.pi,
                'sin': sp.sin, 'cos': sp.cos, 'tan': sp.tan,
                'sqrt': sp.sqrt, 'log': sp.log, 'ln': sp.log, 'exp': sp.exp
            }
            return parse_expr(expresion_str, local_dict=f_locals, transformations=transformations)
        except Exception as e:
            raise ValueError(f"Error al leer la función: {e}")

    def calcular(self, func_str, valor_x, h):
        try:
            expr = self._convertir(func_str)
            x0 = float(valor_x)
            h_val = float(h)

            def f(val):
                return float(expr.subs(self.x, val).evalf())

            fx0 = f(x0)
            fx_p1 = f(x0 + h_val)  # x0 + h
            fx_p2 = f(x0 + 2 * h_val)  # x0 + 2h
            fx_m1 = f(x0 - h_val)  # x0 - h
            fx_m2 = f(x0 - 2 * h_val)  # x0 - 2h


            res_adelante_simple = (fx_p1 - fx0) / h_val


            res_atras_simple = (fx0 - fx_m1) / h_val


            res_adelante_3p = (-3 * fx0 + 4 * fx_p1 - fx_p2) / (2 * h_val)

            res_centrada_2p = (-fx_m1 + fx_p1) / (2 * h_val)

            res_atras_3p = (fx_m2 - 4 * fx_m1 + 3 * fx0) / (2 * h_val)

            res_centrada_5p = (fx_m2 - 8 * fx_m1 + 8 * fx_p1 - fx_p2) / (12 * h_val)

            expr_derivada = sp.diff(expr, self.x)
            valor_exacto = float(expr_derivada.subs(self.x, x0))

            #%Error
            def calc_err(aprox):
                if valor_exacto == 0: return 0.0
                return abs((valor_exacto - aprox) / valor_exacto) * 100

            res = f"--- DIFERENCIACIÓN NUMÉRICA ---\n"
            res += f"Función: {sp.pretty(expr)}\n"
            res += f"Derivada Real: {sp.pretty(expr_derivada)}\n"
            res += f"Valor Exacto (x={x0}): {valor_exacto:.15f}\n\n"

            res += "=== ADELANTE ===\n"
            res += f"1. Simple [x, x+h]:\n   {res_adelante_simple:.15f} (Err: {calc_err(res_adelante_simple):.15f}%)\n"
            res += f"2. 3 Puntos [x, x+2h]:\n   {res_adelante_3p:.15f} (Err: {calc_err(res_adelante_3p):.15f}%)\n\n"

            res += "=== ATRÁS ===\n"
            res += f"3. Simple [x-h, x]:\n   {res_atras_simple:.15f} (Err: {calc_err(res_atras_simple):.15f}%)\n"
            res += f"4. 3 Puntos [x-2h, x]:\n   {res_atras_3p:.15f} (Err: {calc_err(res_atras_3p):.15f}%)\n\n"

            res += "=== CENTRADA ===\n"
            res += f"5. 2 Puntos [x-h, x+h]:\n   {res_centrada_2p:.15f} (Err: {calc_err(res_centrada_2p):.15f}%)\n"
            res += f"6. 5 Puntos [x-2h, x+2h]:\n   {res_centrada_5p:.15f} (Err: {calc_err(res_centrada_5p):.15f}%)\n"

            return res

        except Exception as e:
            return f"Error matemático: {e}"