import sympy as sp
from sympy.parsing.sympy_parser import standard_transformations, implicit_multiplication_application, convert_xor, \
    parse_expr


class MatrizRotacion2DRadianes:
    def __init__(self, matriz):
        self.matriz = matriz
        self.x = sp.symbols('x')
        self.y = sp.symbols('y')

    def rotarMatriz(self,valorAlfa, vectorDado):

        matrizRotacionUno = self.matriX(valorAlfa)

        coordenadas = matrizRotacionUno*vectorDado
        return coordenadas

    def obtenerModulo(self, coordenadas):
        return sp.sqrt(coordenadas[0]**2 + coordenadas[1]**2)


    def crearVector(self, magnitudX, magnitudY):
        matriz = sp.zeros(2, 1)
        matriz[0, 0] = magnitudX
        matriz[1, 0] = magnitudY
        return matriz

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

    def matriX(self, valorAlfa):
        matriz = sp.zeros(2, 2)
        matriz[0, 0] = sp.cos(sp.rad(valorAlfa))
        matriz[0, 1] = (-1)*(sp.sin(sp.rad(valorAlfa)))
        matriz[1, 0] = sp.sin(sp.rad(valorAlfa))
        matriz[1, 1] = sp.cos(sp.rad(valorAlfa))
        return matriz