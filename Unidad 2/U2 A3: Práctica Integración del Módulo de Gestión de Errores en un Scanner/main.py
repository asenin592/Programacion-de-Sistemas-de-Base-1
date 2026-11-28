import sys
from Scanner import Scanner
from error_handler import ErrorHandler
from error_reporter import ErrorReporter

def main():
    # Codigo con errores a proposito: '$' y '@' no existen en el lenguaje y la
    # cadena no se cierra. Las lineas 4 y 5 usan tabulador (\t) para probar
    # que el puntero ^ respeta los tabuladores
    code = '''lado = 100
vueltas = 4
velocidad(5)
color_lapiz(azul)
grosor_lapiz(3)
mientras vueltas > 0 y lado >= 50
    avanzar(lado)
    derecha(90°)
    vueltas = vueltas - 1
fin_mientras
area = lado ^ 2
si area >= 2500 | lado == 0 entonces
    color_lapiz(rojo)
    escribir('Cuadrado grande')
sino
    color_lapiz(verde)
fin_si
para i = 1; i <= 3; i = i + 1
    circulo(lado / 2 - 10 * i)
fin_para
repetir
    izquierda(45)
    avanzar(30)
fin_repetir
escribir("Fin del dibujo
'''

    print("--- INICIANDO ANÁLISIS LÉXICO ---")

    # 1. Instanciar el manejador de errores
    error_handler = ErrorHandler()

    # 2. Instanciar el Scanner pasando el error_handler
    scanner = Scanner(code, error_handler)

    # 3. Escanear tokens
    tokens = scanner.scan_tokens()

    # 4. Mostrar tokens reconocidos
    print("\n=== TOKENS GENERADOS ===")
    for token in tokens:
        print(token)

    # 5. Imprimir errores y advertencias formateados con contexto de código
    ErrorReporter.print_errors(
        error_handler.errores,
        error_handler.warnings,
        source_code=code
    )

    # 6. Resumen de estado
    if error_handler.has_errores:
        print("\n⚠ El análisis léxico encontró errores. La ejecución posterior se ha detenido.")
        sys.exit(1)  # detiene el programa con codigo de error
    else:
        print("\n✅ Análisis léxico completado sin errores.")
        print("HITO 1: Estructuras léxicas validadas con éxito.")

if __name__ == "__main__":
    main()