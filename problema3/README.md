# Problema 3 — Shunting Yard (infix a postfix)

## ¿Qué es y cómo funciona el algoritmo de Shunting Yard?

El algoritmo de **Shunting Yard**, propuesto por Edsger Dijkstra, convierte
una expresión en notación **infix** (donde los operadores van entre sus
operandos, como en `a | b`) a notación **postfix** (donde los operadores
van después de sus operandos, como en `ab|`), sin necesidad de paréntesis
para indicar precedencia.

La idea central es usar una **pila auxiliar** para "retener" operadores
temporalmente hasta el momento correcto de colocarlos en la salida:

1. Se recorre la expresión token por token.
2. Si el token es un **operando** (una letra, dígito, clase de caracteres,
   etc.), se manda directamente a la salida (no interfiere con la
   precedencia de operadores).
3. Si el token es `(`, se apila: marca el inicio de un grupo y actúa como
   una "pared" que ningún operador posterior puede atravesar.
4. Si el token es `)`, se van sacando (pop) operadores de la pila hacia la
   salida hasta encontrar el `(` que abrió ese grupo; ese paréntesis se
   descarta (nunca llega a la salida).
5. Si el token es un **operador** (`|`, concatenación, `*`, `+`, `?`), se
   comparan precedencias: mientras el operador en el tope de la pila tenga
   precedencia **mayor o igual** a la del operador actual, se saca (pop) a
   la salida; luego se apila el operador actual.
6. Al terminar de recorrer todos los tokens, se vacía el resto de la pila
   hacia la salida.

De esta forma, un operador solo llega a la salida cuando ya se sabe que
todos sus operandos —y cualquier operador de mayor o igual precedencia que
lo precede— ya fueron colocados antes que él, lo cual es exactamente la
definición de notación postfix.

### Adaptaciones para expresiones regulares

El [pseudocódigo de referencia](../pseudocodigo_shunting_yard) sirvió como
guía, pero se le hicieron ajustes necesarios para este laboratorio:

- **Concatenación implícita:** en regex, dos símbolos seguidos sin operador
  (`ab`) representan una concatenación. El pseudocódigo original usaba
  `'.'` como marcador interno de esa concatenación, lo cual chocaba con
  expresiones donde `.` es un carácter **literal** (p. ej. `[ae03]+.(com...`).
  Aquí se usa un símbolo interno distinto (`~`, que no aparece en ninguna
  expresión de entrada) para marcar la concatenación, dejando el `.` libre
  para tratarse como cualquier otro carácter literal.
- **Operandos van directo a la salida:** en el pseudocódigo original, todos
  los caracteres que no fueran `(`/`)` se empujaban a la pila comparando
  precedencia — pero eso solo tiene sentido para operadores, no para
  operandos (letras, dígitos, etc.). Aquí los operandos se mandan
  directamente a la salida, y solo los operadores (`|`, `~`, `*`, `+`, `?`)
  pasan por la lógica de precedencia de la pila.
- **Verificador de escapes (`\`):** una secuencia `\x` se detecta y se
  trata como un único token literal (por ejemplo `\(` es un paréntesis
  literal, no una apertura de grupo).
- **Clases de caracteres:** una secuencia `[...]` se agrupa como un solo
  token literal (por ejemplo `[ae03]` es un símbolo, no una apertura de
  grupo con `|`).
- **Cuantificadores `+` y `?`:** se tratan como operadores unarios postfijos
  (misma precedencia que `*`), igual que en el pseudocódigo original.

## Ejecución

```bash
python shunting_yard.py expresiones_problema1.txt
```

Si no se indica archivo, usa por defecto `expresiones_problema1.txt`
(incluido, con las 8 expresiones del Problema 1 del enunciado).

Por cada línea el programa muestra:

1. Los tokens detectados (incluyendo escapes y clases de caracteres como
   un solo token).
2. La expresión con la concatenación explícita insertada (`~`).
3. La tabla paso a paso del algoritmo (token procesado, acción, estado de
   la pila, estado de la salida).
4. La expresión final en formato **postfix**.

> Nota: `~` en la salida representa el operador de concatenación interno,
> no un carácter de la expresión original.
