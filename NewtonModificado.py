import sympy as sp
from sympy.codegen.ast import none
from sympy.parsing.sympy_parser import standard_transformations, implicit_multiplication_application, convert_xor, \
    parse_expr


class NewtonModificado:
    def __init__(self):
        self.raices = none
        self.x = sp.symbols('x')
        self.y = sp.symbols('y')
        self.cantidadIteraciones = 0
        self.condicionInicial = none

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

    def derivarFuncion(self, expresion):
        funcion = self._convertirASimbolica(expresion)
        funcionDerivada = sp.diff(funcion, self.x)
        return funcionDerivada

    def hacerIteracion(self, expresionTexto):
        func = self._convertirASimbolica(expresionTexto)
        funcDerivada = self.derivarFuncion(expresionTexto)
        funcSegundaDerivada = sp.diff(funcDerivada, self.x)

        funSust = func.subs(self.x, self.condicionInicial)
        funcDerivadaSust = funcDerivada.subs(self.x, self.condicionInicial)
        funcSegundaDerivadasust = funcSegundaDerivada.subs(self.x, self.condicionInicial)
        iteracion = self.condicionInicial - (funSust*funcDerivadaSust)/((funcDerivadaSust**2)-funSust*funcSegundaDerivadasust)

        self.condicionInicial = iteracion
        self.cantidadIteraciones += 1
        return iteracion