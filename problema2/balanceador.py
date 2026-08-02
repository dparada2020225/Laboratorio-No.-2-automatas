"""
Balanceador de simbolos en expresiones infix.

Lee un archivo de texto (una expresion por linea) y usa una pila para
verificar si los simbolos de agrupacion ( ), [ ], { } estan correctamente
balanceados en cada linea. Muestra el detalle paso a paso de la pila.
"""

import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

PARES_CIERRE = {')': '(', ']': '[', '}': '{'}
APERTURAS = set(PARES_CIERRE.values())
CIERRES = set(PARES_CIERRE.keys())


def esta_escapado(linea, indice):
    """Cuenta backslashes consecutivos antes de 'indice'; impar = escapado."""
    barras = 0
    i = indice - 1
    while i >= 0 and linea[i] == '\\':
        barras += 1
        i -= 1
    return barras % 2 == 1


def balancear(linea):
    """Procesa una linea con una pila y devuelve (balanceada, pasos)."""
    pila = []
    pasos = []

    for pos, char in enumerate(linea):
        if char == '\\':
            continue

        if char in APERTURAS and not esta_escapado(linea, pos):
            pila.append(char)
            pasos.append(f"{f'Push {char!r} (col {pos})':<32} | Pila -> {pila}")

        elif char in CIERRES and not esta_escapado(linea, pos):
            if not pila:
                pasos.append(
                    f"{f'ERROR {char!r} (col {pos}) sin apertura previa':<32} | Pila -> {pila}"
                )
                return False, pasos

            tope = pila[-1]
            if tope == PARES_CIERRE[char]:
                pila.pop()
                pasos.append(
                    f"{f'Pop {tope!r} con {char!r} (col {pos})':<32} | Pila -> {pila}"
                )
            else:
                pasos.append(
                    f"{f'ERROR {char!r} (col {pos}) no cierra {tope!r}':<32} | Pila -> {pila}"
                )
                return False, pasos

    if pila:
        pasos.append(f"{'Quedan simbolos sin cerrar':<32} | Pila -> {pila}")
        return False, pasos

    return True, pasos


def main():
    archivo = sys.argv[1] if len(sys.argv) > 1 else "ejemplos_infix.txt"

    try:
        with open(archivo, encoding="utf-8") as f:
            lineas = [linea.rstrip("\n") for linea in f if linea.strip() != ""]
    except FileNotFoundError:
        print(f"No se encontro el archivo: {archivo}")
        sys.exit(1)

    for numero, linea in enumerate(lineas, start=1):
        print("=" * 72)
        print(f"Linea {numero}: {linea}")
        print("-" * 72)

        balanceada, pasos = balancear(linea)

        if not pasos:
            print("(No hay simbolos de agrupacion en esta linea)")
        for paso in pasos:
            print(paso)

        resultado = "BALANCEADA" if balanceada else "NO BALANCEADA"
        print(f"Resultado: {resultado}")

    print("=" * 72)


if __name__ == "__main__":
    main()
