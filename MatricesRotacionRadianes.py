import sympy as sp
from sympy.parsing.sympy_parser import standard_transformations, implicit_multiplication_application, convert_xor, \
    parse_expr


class MatrizRotacionRadianes:
    def __init__(self, matriz):
        self.matriz = matriz
        self.x = sp.symbols('x')
        self.y = sp.symbols('y')
        self.z = sp.symbols('z')

    def rotarMatriz(self, rotacionUno, rotacionDos, rotacionTres, valorAlfa, valorBeta, valorGamma, vectorDado):
        if rotacionUno == 'x':
            matrizRotacionUno = self.matriX(valorAlfa)
        elif rotacionUno == 'y':
            matrizRotacionUno = self.matriY(valorBeta)
        else:
            matrizRotacionUno = self.matriZ(valorGamma)

        if rotacionDos == 'x':
            matrizRotacionDos = self.matriX(valorAlfa)
        elif rotacionDos == 'y':
            matrizRotacionDos = self.matriY(valorBeta)
        else:
            matrizRotacionDos = self.matriZ(valorGamma)

        if rotacionTres == 'x':
            matrizRotacionTres = self.matriX(valorAlfa)
        elif rotacionTres == 'y':
            matrizRotacionTres = self.matriY(valorBeta)
        else:
            matrizRotacionTres = self.matriZ(valorGamma)


        coordenadas = matrizRotacionTres*matrizRotacionDos*matrizRotacionUno*vectorDado
        return coordenadas

    def obtenerModulo(self, coordenadas):
        return sp.sqrt(coordenadas[0]**2 + coordenadas[1]**2 + coordenadas[2]**2)


    def crearVector(self, magnitudX, magnitudY, magnitudZ):
        matriz = sp.zeros(3, 1)
        matriz[0, 0] = magnitudX
        matriz[1, 0] = magnitudY
        matriz[2, 0] = magnitudZ
        return matriz

    def _convertirASimbolica(self, expresion):
        try:
            transformations = (standard_transformations + (implicit_multiplication_application, convert_xor))

            f_locals = {
                'x': self.x,
                'y': self.y,
                'z': self.z,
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
        matriz = sp.zeros(3, 3)
        matriz[0, 0] = 1
        matriz[1, 1] = sp.cos(sp.rad(valorAlfa))
        matriz[2, 1] = sp.sin(sp.rad(valorAlfa))
        matriz[1, 2] = (-1)*(sp.sin(sp.rad(valorAlfa)))
        matriz[2, 2] = sp.cos(sp.rad(valorAlfa))
        return matriz

    def matriY(self, valorBeta):
        matriz = sp.zeros(3, 3)
        matriz[0, 0] = sp.cos(sp.rad(valorBeta))
        matriz[2, 0] = (-1)*(sp.sin(sp.rad(valorBeta)))
        matriz[1, 1] = 1
        matriz[0, 2] = sp.sin(sp.rad(valorBeta))
        matriz[2, 2] = sp.cos(sp.rad(valorBeta))
        return matriz

    def matriZ(self, valorGamma):
        matriz = sp.zeros(3, 3)
        matriz[0, 0] = sp.cos(sp.rad(valorGamma))
        matriz[1, 0] = sp.sin(sp.rad(valorGamma))
        matriz[0, 1] = (-1)*(sp.sin(sp.rad(valorGamma)))
        matriz[1, 1] = sp.cos(sp.rad(valorGamma))
        matriz[2, 2] = 1

        return matriz
