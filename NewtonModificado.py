import sympy as sp
from sympy.parsing.sympy_parser import standard_transformations, implicit_multiplication_application, convert_xor, \
    parse_expr


class NewtonModificado:
    def __init__(self):
        # Usamos None de Python, no el de sympy
        self.condicionInicial = None
        self.x = sp.symbols('x')
        self.y = sp.symbols('y')
        self.cantidadIteraciones = 0

        # Guardamos las funciones simbólicas para no recalcularlas
        self.f_expr = None
        self.df_expr = None
        self.d2f_expr = None

    def _convertirASimbolica(self, expresion):
        try:
            transformations = (standard_transformations + (implicit_multiplication_application, convert_xor))
            f_locals = {'x': self.x, 'y': self.y, 'e': sp.exp(1)}
            return parse_expr(expresion, local_dict=f_locals, transformations=transformations)
        except Exception as e:
            raise ValueError(f"Error al interpretar la función: {e}")

    # Nuevo método para preparar las derivadas UNA SOLA VEZ
    def prepararFunciones(self, expresionTexto):
        # Solo recalculamos si la función cambió o es la primera vez
        nueva_f = self._convertirASimbolica(expresionTexto)

        if self.f_expr != nueva_f:
            self.f_expr = nueva_f
            self.df_expr = sp.diff(self.f_expr, self.x)
            self.d2f_expr = sp.diff(self.df_expr, self.x)
            self.cantidadIteraciones = 0  # Reiniciar contador si cambia la función

    def hacerIteracion(self, expresionTexto):
        # 1. Aseguramos que las derivadas estén listas
        self.prepararFunciones(expresionTexto)

        # 2. Convertimos la condición inicial a Alta Precisión (SymPy Float)
        # Esto es CRUCIAL para tus 30 decimales.
        # Si x0 es int o float nativo, lo convertimos a sp.Float con 50 dígitos de precisión interna.
        x0_high_prec = sp.Float(self.condicionInicial, 50)

        # 3. Sustituimos usando el valor de alta precisión
        funSust = self.f_expr.subs(self.x, x0_high_prec)
        funcDerivadaSust = self.df_expr.subs(self.x, x0_high_prec)
        funcSegundaDerivadaSust = self.d2f_expr.subs(self.x, x0_high_prec)

        # 4. Verificación de seguridad para evitar NaN (División por cero)
        denominador = (funcDerivadaSust ** 2) - (funSust * funcSegundaDerivadaSust)

        if denominador == 0:
            return sp.nan  # Retornamos Not a Number controlado

        # 5. Aplicamos la fórmula de Newton Modificado
        # x_new = x - (f * f') / ((f')^2 - f * f'')
        numerador = funSust * funcDerivadaSust
        iteracion = x0_high_prec - (numerador / denominador)

        # Actualizamos el estado
        self.condicionInicial = iteracion
        self.cantidadIteraciones += 1

        return iteracion