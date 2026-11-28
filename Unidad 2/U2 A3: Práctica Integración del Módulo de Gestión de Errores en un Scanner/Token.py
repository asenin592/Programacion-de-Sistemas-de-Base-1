from dataclasses import dataclass
from typing import Any
from TokenTypes import TokenType

@dataclass
class Token:
    type: TokenType
    value: Any
    linea: int
    columna: int = 1
    posicion: int = 0

    def __str__(self) -> str:
        return f"Token({self.type}, {repr(self.value)}, linea={self.linea}, col={self.columna})"

    def __repr__(self) -> str:
        return (f"Token(type={self.type}, value={self.value!r}, "
                f"linea={self.linea}, columna={self.columna}, posicion={self.posicion})")

    def __eq__(self, other) -> bool:
        if not isinstance(other, Token):
            return False
        return self.type == other.type and self.value == other.value

    # token.is_type(TokenType.NUMERO)
    def is_type(self, token_type: TokenType) -> bool:
        return self.type == token_type

    # token.has_value("avanzar")
    def has_value(self, expected_value: Any) -> bool:
        return self.value == expected_value

    # token.matches(TokenType.NUMERO, 100)
    def matches(self, token_type: TokenType, value: Any = None) -> bool:
        if value is None:
            return self.is_type(token_type)
        return self.is_type(token_type) and self.has_value(value)

    # Métodos específicos para tipos comunes
    def is_sentence(self) -> bool:
        return self.is_type(TokenType.SENTENCIA)

    def is_numeric(self) -> bool:
        return self.is_type(TokenType.NUMERO)

    def is_identifier(self) -> bool:
        return self.is_type(TokenType.ID)

    def is_string(self) -> bool:
        return self.is_type(TokenType.CADENA)

    def is_boolean(self) -> bool:
        return self.is_type(TokenType.BOOLEANO)

    def is_keyword(self) -> bool:
        return self.type in [
            TokenType.SI,
            TokenType.ENTONCES,
            TokenType.SINO,
            TokenType.FIN_SI,
            TokenType.MIENTRAS,
            TokenType.FIN_MIENTRAS,
            TokenType.PARA,
            TokenType.FIN_PARA,
            TokenType.REPETIR,
            TokenType.FIN_REPETIR,
            TokenType.FUNCION,
        ]

    def is_operator(self) -> bool:
        return self.type in [
            TokenType.ASIGNACION,
            TokenType.SUMA,
            TokenType.RESTA,
            TokenType.MULTIPLICACION,
            TokenType.DIVISION,
            TokenType.MODULO,
            TokenType.IGUAL,
            TokenType.DIFERENTE,
            TokenType.MENOR,
            TokenType.MAYOR,
            TokenType.MENOR_IGUAL,
            TokenType.MAYOR_IGUAL,
            TokenType.AND,
            TokenType.OR,
            TokenType.NOT,
        ]

    def is_comparison_operator(self) -> bool:
        return self.type in [
            TokenType.IGUAL,
            TokenType.DIFERENTE,
            TokenType.MENOR,
            TokenType.MAYOR,
            TokenType.MENOR_IGUAL,
            TokenType.MAYOR_IGUAL,
        ]

    def is_arithmetic_operator(self) -> bool:
        return self.type in [
            TokenType.SUMA,
            TokenType.ASIGNACION,
            TokenType.RESTA,
            TokenType.MULTIPLICACION,
            TokenType.DIVISION,
            TokenType.MODULO,
        ]

    def is_logical_operator(self) -> bool:
        return self.type in [
            TokenType.AND,
            TokenType.OR,
            TokenType.NOT,
        ]
    #clase 10 de septiembre

    def is_delimiter(self) -> bool:
        return self.type in [
            TokenType.DOSPUNTOS,
            TokenType.COMA,
            TokenType.PUNTO,
            TokenType.PUNTO_COMA,
        ]

    def is_grouping(self) -> bool:
        return self.type in [
            TokenType.CORCHETE_IZQ,
            TokenType.CORCHETE_DER,
            TokenType.PAREN_IZQ,
            TokenType.PAREN_DER,
            TokenType.LLAVE_IZQ,
            TokenType.LLAVE_DER,
        ]

    def is_color(self) -> bool:
        return self.is_type(TokenType.COLOR)

    def is_direction(self) -> bool:
        return self.is_type(TokenType.DIRECCION)

    def is_eof(self) -> bool:
        return self.is_type(TokenType.EOF)

    def is_comment(self) -> bool:
        return self.is_type(TokenType.COMENTARIO)

    # Métodos adicionales para estructuras de control específicas
    def is_if(self) -> bool:
        return self.matches(TokenType.SI, "si")

    def is_else(self) -> bool:
        return self.matches(TokenType.SINO, "sino")

    def is_while(self) -> bool:
        return self.matches(TokenType.MIENTRAS, "mientras")

    def is_for(self) -> bool:
        return self.matches(TokenType.PARA, "para")

    def is_repeat(self) -> bool:
        return self.matches(TokenType.REPETIR, "repetir")

    # Tarea
    #is_operator
    def is_asignacion(self) -> bool:
        return self.is_type(TokenType.ASIGNACION)

    def is_suma(self) -> bool:
        return self.is_type(TokenType.SUMA)

    def is_resta(self) -> bool:
        return self.is_type(TokenType.RESTA)

    def is_multiplicacion(self) -> bool:
        return self.is_type(TokenType.MULTIPLICACION)

    def is_division(self) -> bool:
        return self.is_type(TokenType.DIVISION)

    def is_modulo(self) -> bool:
        return self.is_type(TokenType.MODULO)

    def is_igual(self) -> bool:
        return self.is_type(TokenType.IGUAL)

    def is_diferente(self) -> bool:
        return self.is_type(TokenType.DIFERENTE)

    def is_menor(self) -> bool:
        return self.is_type(TokenType.MENOR)

    def is_mayor(self) -> bool:
        return self.is_type(TokenType.MAYOR)

    def is_menor_igual(self) -> bool:
        return self.is_type(TokenType.MENOR_IGUAL)

    def is_mayor_igual(self) -> bool:
        return self.is_type(TokenType.MAYOR_IGUAL)

    def is_and(self) -> bool:
        return self.is_type(TokenType.AND)

    def is_or(self) -> bool:
        return self.is_type(TokenType.OR)

    def is_not(self) -> bool:
        return self.is_type(TokenType.NOT)

    #is_delimiter
    def is_dos_puntos(self) -> bool:
        return self.is_type(TokenType.DOSPUNTOS)

    def is_coma(self) -> bool:
        return self.is_type(TokenType.COMA)

    def is_punto(self) -> bool:
        return self.is_type(TokenType.PUNTO)

    def is_punto_coma(self) -> bool:
        return self.is_type(TokenType.PUNTO_COMA)

    #is_grouping
    def is_corchete_izq(self) -> bool:
        return self.is_type(TokenType.CORCHETE_IZQ)

    def is_corchete_der(self) -> bool:
        return self.is_type(TokenType.CORCHETE_DER)

    def is_paren_izq(self) -> bool:
        return self.is_type(TokenType.PAREN_IZQ)

    def is_paren_der(self) -> bool:
        return self.is_type(TokenType.PAREN_DER)

    def is_llave_izq(self) -> bool:
        return self.is_type(TokenType.LLAVE_IZQ)

    def is_llave_der(self) -> bool:
        return self.is_type(TokenType.LLAVE_DER)

    #is_closing_keyword
    # se revisa el tipo y el lexema para confirmar que cada palabra
    # de cierre quedo ligada a su TokenType
    def is_fin_si(self) -> bool:
        return self.matches(TokenType.FIN_SI, "fin_si")

    def is_fin_mientras(self) -> bool:
        return self.matches(TokenType.FIN_MIENTRAS, "fin_mientras")

    def is_fin_para(self) -> bool:
        return self.matches(TokenType.FIN_PARA, "fin_para")

    def is_fin_repetir(self) -> bool:
        return self.matches(TokenType.FIN_REPETIR, "fin_repetir")

    def is_closing_keyword(self) -> bool:
        return (self.is_fin_si() or self.is_fin_mientras()
                or self.is_fin_para() or self.is_fin_repetir())
    #Fin de la tarea

    #14/09/2026
