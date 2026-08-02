"""
Shunting Yard adaptado para expresiones regulares: convierte infix a postfix.

Se basa en el pseudocodigo de referencia (pseudocodigo_shunting_yard) pero
corrige dos problemas de esa version:

  1. No procesaba el caracter '.' porque lo reutilizaba como marcador interno
     de concatenacion. Aqui la concatenacion se marca con el simbolo interno
     CONCAT ('~'), que nunca aparece en las expresiones de entrada, dejando
     al '.' libre para usarse como caracter literal (p. ej. dominios .com).
  2. Los operandos (letras, digitos, clases de caracteres [..], secuencias
     escapadas \\x) se mandan directo a la salida en vez de empujarlos a la
     pila junto con los operadores: son valores, no operadores, y por eso no
     deben competir por precedencia.

Ademas se implementa un verificador de caracteres escapados con '\\' y un
tokenizador que agrupa clases de caracteres [..] como un solo simbolo.
"""

import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

CONCAT = "~"  # operador interno de concatenacion (no aparece en las entradas)

OPERADORES_BINARIOS = {"|", CONCAT}
OPERADORES_POSTFIJOS = {"*", "+", "?"}
OPERADORES = OPERADORES_BINARIOS | OPERADORES_POSTFIJOS

PRECEDENCIA = {
    "|": 1,
    CONCAT: 2,
    "*": 3,
    "+": 3,
    "?": 3,
}


def tokenizar(regex):
    """Convierte el string en una lista de tokens.

    Un token puede ser: un caracter estructural ( ) |, un operador postfijo
    * + ?, un caracter literal suelto, una secuencia escapada de 2
    caracteres (\\x), o una clase de caracteres completa [..].
    """
    tokens = []
    i = 0
    n = len(regex)

    while i < n:
        c = regex[i]

        if c.isspace():
            i += 1
            continue

        if c == "\\":
            if i + 1 >= n:
                raise ValueError(f"Backslash de escape incompleto en la posicion {i}")
            tokens.append(regex[i:i + 2])
            i += 2
            continue

        if c == "[":
            fin = regex.find("]", i + 1)
            if fin == -1:
                raise ValueError(f"Clase de caracteres sin cerrar en la posicion {i}")
            tokens.append(regex[i:fin + 1])
            i = fin + 1
            continue

        tokens.append(c)
        i += 1

    return tokens


def es_operando(token):
    """Un token es operando si no es exactamente uno de los simbolos de control
    ni el operador interno de concatenacion."""
    return token not in ("(", ")", "|", "*", "+", "?", CONCAT)


def insertar_concatenacion(tokens):
    """Inserta el operador interno CONCAT donde una expresion regular
    normalmente concatena dos sub-expresiones consecutivas sin operador
    explicito entre ellas (equivalente a formatRegEx del pseudocodigo)."""
    resultado = []
    for i, tok in enumerate(tokens):
        resultado.append(tok)
        if i + 1 == len(tokens):
            continue

        siguiente = tokens[i + 1]

        izquierda_termina_expresion = tok not in ("(", "|")
        derecha_inicia_expresion = siguiente not in (")", "|", "*", "+", "?")

        if izquierda_termina_expresion and derecha_inicia_expresion:
            resultado.append(CONCAT)

    return resultado


def a_postfix(tokens):
    """Algoritmo Shunting Yard: recorre los tokens formateados y produce
    la expresion en postfix junto con la traza paso a paso."""
    salida = []
    pila = []
    pasos = []

    def registrar(token, accion):
        pasos.append({
            "token": token,
            "accion": accion,
            "pila": " ".join(pila) if pila else "(vacia)",
            "salida": "".join(salida) if salida else "(vacia)",
        })

    for tok in tokens:
        if es_operando(tok):
            salida.append(tok)
            registrar(tok, "operando -> directo a la salida")

        elif tok == "(":
            pila.append(tok)
            registrar(tok, "'(' -> push a la pila")

        elif tok == ")":
            while pila and pila[-1] != "(":
                salida.append(pila.pop())
                registrar(tok, "pop por ')' -> a la salida")
            if not pila:
                raise ValueError("Parentesis desbalanceados en la expresion")
            pila.pop()
            registrar(tok, "')' -> descarta el '(' correspondiente")

        else:  # operador: |, CONCAT, *, +, ?
            while (
                pila
                and pila[-1] != "("
                and PRECEDENCIA.get(pila[-1], 0) >= PRECEDENCIA[tok]
            ):
                salida.append(pila.pop())
                registrar(tok, f"pop por precedencia (>= '{tok}') -> a la salida")
            pila.append(tok)
            registrar(tok, f"'{tok}' -> push a la pila")

    while pila:
        if pila[-1] == "(":
            raise ValueError("Parentesis desbalanceados en la expresion")
        salida.append(pila.pop())
        registrar("(fin)", "vaciar resto de la pila -> a la salida")

    return salida, pasos


def procesar_linea(linea):
    tokens = tokenizar(linea)
    tokens_concat = insertar_concatenacion(tokens)
    postfix, pasos = a_postfix(tokens_concat)
    return tokens, tokens_concat, postfix, pasos


def imprimir_tabla(pasos):
    encabezado = f"{'Token':<8} | {'Accion':<40} | {'Pila':<20} | Salida"
    print(encabezado)
    print("-" * len(encabezado))
    for paso in pasos:
        print(f"{paso['token']:<8} | {paso['accion']:<40} | {paso['pila']:<20} | {paso['salida']}")


def main():
    archivo = sys.argv[1] if len(sys.argv) > 1 else "expresiones_problema1.txt"

    try:
        with open(archivo, encoding="utf-8") as f:
            lineas = [linea.rstrip("\n") for linea in f if linea.strip() != ""]
    except FileNotFoundError:
        print(f"No se encontro el archivo: {archivo}")
        sys.exit(1)

    for numero, linea in enumerate(lineas, start=1):
        print("=" * 90)
        print(f"Linea {numero} (infix):  {linea}")
        print("-" * 90)

        try:
            tokens, tokens_concat, postfix, pasos = procesar_linea(linea)
        except ValueError as error:
            print(f"ERROR: {error}")
            continue

        print("Tokens detectados:      ", tokens)
        print("Con concatenacion (~):  ", " ".join(tokens_concat))
        print("-" * 90)
        imprimir_tabla(pasos)
        print("-" * 90)
        print("Postfix:", "".join(postfix))

    print("=" * 90)


if __name__ == "__main__":
    main()
