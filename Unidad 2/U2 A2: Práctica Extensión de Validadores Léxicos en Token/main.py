from Scanner import Scanner
from Token import Token
from TokenTypes import TokenType

# Programa de prueba: usa todos los operadores, delimitadores, simbolos de
# agrupacion y las cuatro palabras clave de cierre
pseudocode = '''lado = 100
contador = 0
mientras contador < 4 y lado >= 50
    avanzar(lado);
    girar(90);
    contador = contador + 1
fin_mientras
si (lado % 2 == 0) o !(lado != 100) entonces
    color_lapiz(rojo)
sino
    color_lapiz(azul)
fin_si
para i = 1; i <= 3; i = i + 1
    circulo(lado / 2 - 10 * i)
fin_para
repetir
    tortuga.derecha(45)
fin_repetir
datos = {lista: [1, 2, 3]}
si lado > 0 entonces
    escribir("listo")
fin_si
'''


def clasificar(token: Token) -> str:
    """Usa los metodos auxiliares de Token para decir a que grupo pertenece"""
    if token.is_asignacion():
        return "Asignacion"
    if token.is_arithmetic_operator():
        return "Operador aritmetico"
    if token.is_comparison_operator():
        return "Operador de comparacion"
    if token.is_logical_operator():
        return "Operador logico"
    if token.is_grouping():
        return "Agrupacion"
    if token.is_delimiter():
        return "Delimitador"
    if token.is_closing_keyword():
        return "Palabra clave de cierre"
    if token.is_keyword():
        return "Palabra clave"
    if token.is_identifier():
        return "Identificador"
    if token.is_numeric():
        return "Numero"
    if token.is_string():
        return "Cadena"
    if token.is_boolean():
        return "Booleano"
    if token.is_sentence():
        return "Instruccion turtle"
    if token.is_color():
        return "Color"
    if token.is_direction():
        return "Direccion"
    if token.is_eof():
        return "Fin de archivo"
    return ""


def escanear(lexema: str):
    return Scanner(lexema).scan_tokens()


# Cada prueba: lexema, tipo esperado, validador especifico, validador del grupo
pruebas = [
    # Operadores aritmeticos
    ("+", TokenType.SUMA, Token.is_suma, Token.is_arithmetic_operator),
    ("-", TokenType.RESTA, Token.is_resta, Token.is_arithmetic_operator),
    ("*", TokenType.MULTIPLICACION, Token.is_multiplicacion, Token.is_arithmetic_operator),
    ("/", TokenType.DIVISION, Token.is_division, Token.is_arithmetic_operator),
    ("%", TokenType.MODULO, Token.is_modulo, Token.is_arithmetic_operator),
    # Operadores de comparacion
    ("==", TokenType.IGUAL, Token.is_igual, Token.is_comparison_operator),
    ("!=", TokenType.DIFERENTE, Token.is_diferente, Token.is_comparison_operator),
    ("<", TokenType.MENOR, Token.is_menor, Token.is_comparison_operator),
    (">", TokenType.MAYOR, Token.is_mayor, Token.is_comparison_operator),
    ("<=", TokenType.MENOR_IGUAL, Token.is_menor_igual, Token.is_comparison_operator),
    (">=", TokenType.MAYOR_IGUAL, Token.is_mayor_igual, Token.is_comparison_operator),
    # Operadores logicos
    ("y", TokenType.AND, Token.is_and, Token.is_logical_operator),
    ("o", TokenType.OR, Token.is_or, Token.is_logical_operator),
    ("!", TokenType.NOT, Token.is_not, Token.is_logical_operator),
    # Agrupacion
    ("(", TokenType.PAREN_IZQ, Token.is_paren_izq, Token.is_grouping),
    (")", TokenType.PAREN_DER, Token.is_paren_der, Token.is_grouping),
    ("{", TokenType.LLAVE_IZQ, Token.is_llave_izq, Token.is_grouping),
    ("}", TokenType.LLAVE_DER, Token.is_llave_der, Token.is_grouping),
    ("[", TokenType.CORCHETE_IZQ, Token.is_corchete_izq, Token.is_grouping),
    ("]", TokenType.CORCHETE_DER, Token.is_corchete_der, Token.is_grouping),
    # Delimitadores
    (",", TokenType.COMA, Token.is_coma, Token.is_delimiter),
    (".", TokenType.PUNTO, Token.is_punto, Token.is_delimiter),
    (";", TokenType.PUNTO_COMA, Token.is_punto_coma, Token.is_delimiter),
    (":", TokenType.DOSPUNTOS, Token.is_dos_puntos, Token.is_delimiter),
    # Palabras clave de cierre
    ("fin_si", TokenType.FIN_SI, Token.is_fin_si, Token.is_closing_keyword),
    ("fin_mientras", TokenType.FIN_MIENTRAS, Token.is_fin_mientras, Token.is_closing_keyword),
    ("fin_para", TokenType.FIN_PARA, Token.is_fin_para, Token.is_closing_keyword),
    ("fin_repetir", TokenType.FIN_REPETIR, Token.is_fin_repetir, Token.is_closing_keyword),
]

# Casos que NO deben entrar en el grupo (para revisar que no se mezclen)
pruebas_negativas = [
    ("=", "no es operador de comparacion (eso es '==')", Token.is_comparison_operator),
    ("si", "no es palabra de cierre", Token.is_closing_keyword),
    ("fin", "no es palabra de cierre (es ID)", Token.is_closing_keyword),
    ("(", "no es delimitador (es agrupacion)", Token.is_delimiter),
    (",", "no es agrupacion (es delimitador)", Token.is_grouping),
    ("<", "no es operador logico", Token.is_logical_operator),
]

palabras_cierre = {
    "fin_si": TokenType.FIN_SI,
    "fin_mientras": TokenType.FIN_MIENTRAS,
    "fin_para": TokenType.FIN_PARA,
    "fin_repetir": TokenType.FIN_REPETIR,
}


def main():
    # 1. Escanear el programa completo y clasificar cada token
    scanner = Scanner(pseudocode)
    tokens = scanner.scan_tokens()

    print("=== FLUJO DE TOKENS DEL SCANNER ===")
    print(f"{'LIN:COL':<9}{'TIPO':<16}{'VALOR':<16}CLASIFICACION")
    for token in tokens:
        if token.is_type(TokenType.NUEVA_LINEA):
            continue  # no se imprimen para que la tabla sea mas corta
        valor = repr(token.value)
        posicion = f"{token.linea}:{token.columna}"
        print(f"{posicion:<9}{token.type.name:<16}{valor:<16}{clasificar(token)}")

    total = 0
    correctas = 0

    # 2. Palabras de cierre registradas en el Scanner y ligadas a su TokenType
    print("\n=== PALABRAS CLAVE DE CIERRE REGISTRADAS ===")
    for palabra, tipo in palabras_cierre.items():
        total += 1
        registrada = scanner.keywords.get(palabra) == tipo
        correctas += registrada
        print(f"{'OK' if registrada else 'FALLA':<7}{palabra:<14}-> {tipo}")

    # 3. Cada lexema por separado: tipo, validador especifico y validador de grupo
    print("\n=== VALIDADORES DE TOKEN ===")
    for lexema, tipo, especifico, grupo in pruebas:
        total += 1
        resultado = escanear(lexema)
        token = resultado[0]
        # un solo token + EOF, para confirmar que '<=' no se parte en '<' y '='
        ok = (len(resultado) == 2 and token.type == tipo
              and especifico(token) and grupo(token))
        correctas += ok
        print(f"{'OK' if ok else 'FALLA':<7}{lexema!r:<16}{token.type.name:<16}"
              f"{especifico.__name__}() / {grupo.__name__}()")

    print("\n=== CASOS QUE NO DEBEN CLASIFICARSE ===")
    for lexema, descripcion, validador in pruebas_negativas:
        total += 1
        token = escanear(lexema)[0]
        ok = not validador(token)
        correctas += ok
        print(f"{'OK' if ok else 'FALLA':<7}{lexema!r:<9}{descripcion}")

    print(f"\nPruebas correctas: {correctas}/{total}")
    if correctas == total:
        print("Analisis lexico completado sin errores")


if __name__ == "__main__":
    main()
