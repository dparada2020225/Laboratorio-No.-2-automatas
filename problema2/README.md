# Problema 2 — Balanceo de expresiones infix

Algoritmo que usa una **pila** para verificar si los símbolos de agrupación
`(` `)`, `[` `]`, `{` `}` de una expresión (en este caso, expresiones
regulares en formato infix) están correctamente balanceados.

## Cómo funciona

Se recorre la línea carácter por carácter:

- Si el carácter es un símbolo de apertura (`(`, `[`, `{`) y no está
  escapado con `\`, se hace **push** a la pila.
- Si es un símbolo de cierre (`)`, `]`, `}`) y no está escapado, se revisa
  el **tope** de la pila:
  - Si coincide con su apertura correspondiente, se hace **pop**.
  - Si no coincide, o la pila está vacía, la expresión queda marcada como
    no balanceada de inmediato.
- Al terminar de recorrer la línea, si quedó algo en la pila, la expresión
  tampoco está balanceada.

Cada push/pop se imprime junto con el estado completo de la pila en ese
momento, para poder mostrar el procedimiento paso a paso.

## Ejecución

```bash
python balanceador.py ejemplos_infix.txt
```

Si no se indica archivo, usa por defecto `ejemplos_infix.txt` (incluido,
con los 5 ejemplos de la página 2 del enunciado).

## Resultado esperado con el archivo de ejemplo

| Línea | Expresión | Resultado |
|---|---|---|
| 1 | `a(a \| b)*b + a?` | BALANCEADA |
| 2 | `A(a \| b)bB*[az]b]` | NO BALANCEADA (sobra un `]`) |
| 3 | `(a*b*c*d*(a \| e \| i \| o \| u))e*f*g*h)1,2` | NO BALANCEADA (sobra un `)`) |
| 4 | `[aZ].com5,30` | BALANCEADA |
| 5 | `([[az][AZ]](((((. \|; ) \|; ) \| .) \| .) \| .)10,20)*+` | BALANCEADA |
