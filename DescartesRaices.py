import sympy as sp
from sympy.parsing.sympy_parser import standard_transformations, implicit_multiplication_application, convert_xor, \
    parse_expr


class DescartesRaices:
    def __init__(self):
        self.x = sp.Symbol('x')
        self.y = sp.Symbol('y')
        self.raices = []
        self.expresionDescartes = 0

    def hacerDescartes(self, expresion_str):
        try:
            self.expresionDescartes = self._convertirASimbolica(expresion_str)

            poly_pos = sp.Poly(self.expresionDescartes, self.x)
            grado = poly_pos.degree()

            coeffs_pos = poly_pos.coeffs()
            cambios_pos = self._contar_cambios(coeffs_pos)

            expr_neg = self.expresionDescartes.subs(self.x, -self.x)
            poly_neg = sp.Poly(expr_neg, self.x)
            coeffs_neg = poly_neg.coeffs()
            cambios_neg = self._contar_cambios(coeffs_neg)

            diccionario_raices = sp.roots(poly_pos)

            self.raices = []

            if diccionario_raices:

                for raiz, multiplicidad in diccionario_raices.items():
                    for _ in range(multiplicidad):
                        self.raices.append(raiz)
            else:
                self.raices = sp.solve(self.expresionDescartes, self.x)


            resultado = f"--- ANÁLISIS DESCARTES ---\n"
            resultado += f"Expresión: {self.expresionDescartes}\n"
            resultado += f"Grado del Polinomio: {grado}\n\n"

            resultado += "Posibles Casos (Combinaciones de Raíces):\n"

            posibles_p = range(cambios_pos, -1, -2)
            posibles_n = range(cambios_neg, -1, -2)

            contador_opcion = 1
            for p in posibles_p:
                for n in posibles_n:
                    complejas = grado - (p + n)
                    if complejas >= 0 and complejas % 2 == 0:
                        resultado += f"   Opción {contador_opcion}: {p} Positivas, {n} Negativas, {complejas} Complejas\n"
                        contador_opcion += 1

            resultado += f"\nSoluciones Exactas Calculadas:\n"
            if not self.raices:
                resultado += "   No se encontraron raíces exactas."
            else:
                for i, r in enumerate(self.raices):
                    nota = ""
                    if diccionario_raices and r in diccionario_raices:
                        mult = diccionario_raices[r]
                        if mult > 1:
                            nota = f" (Multiplicidad: {mult})"

                    resultado += f"   x{i + 1} = {sp.N(r)}{nota}\n"

            return resultado

        except Exception as e:
            return f"Error al analizar: {e}"

    def _contar_cambios(self, lista_coeficientes):
        cambios = 0
        lista = [n for n in lista_coeficientes if n != 0]

        for i in range(len(lista) - 1):
            if lista[i] * lista[i + 1] < 0:
                cambios += 1
        return cambios

    def obtenerRaices(self, expresion_str):
        self.expresionDescartes = self._convertirASimbolica(expresion_str)
        self.raices = sp.roots(self.expresionDescartes)
        return self.raices

    def _convertirASimbolica(self, expresion):
        try:
            transformations = (standard_transformations + (implicit_multiplication_application, convert_xor))
            f_locals = {
                'x': self.x,
                'y': self.y,
                'e': sp.exp(1)
            }
            funcion_simbolica = parse_expr(expresion,
                                           local_dict=f_locals,
                                           transformations=transformations)
            return funcion_simbolica
        except Exception as e:
            print(f"Error al analizar la función complementaria: {e}")
            raise