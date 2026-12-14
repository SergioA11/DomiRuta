# Análisis

## 1. Límite de recursión de Python

Python limita la recursión con `sys.getrecursionlimit()`, que por defecto
vale **1000 llamadas**. Si se supera, lanza `RecursionError`.

Las cuatro funciones de `util/recursion.py` hacen una llamada por nodo,
así que un historial de cerca de 1000 pedidos o más las hace fallar.
Se midió con `sumar_valores` (Python 3.14.6):

| Pedidos en el historial | Resultado |
|---|---|
| 500 | Suma correcta (500.0) |
| 900 | Suma correcta (900.0) |
| 990 | Suma correcta (990.0) |
| 1000 | `RecursionError` |
| 2000 | `RecursionError` |

- `sumar_valores`, `contar_urgentes` e `invertir_lista`: recursión **lineal**.
- `buscar_recursivo`: recursión **de cola** (Python igual no la optimiza).

En la práctica un cliente no tiene miles de pedidos, por lo que la
recursión es aceptable. Para listas muy largas sería mejor usar un ciclo.

## 2. Decisiones de diseño (Fase 1)

- **`insertar_final` en O(1):** la lista guarda su último nodo (`_cola`).
- **`__len__` en O(1):** se mantiene un contador (`_tamano`).
- **Clientes (temporal):** viven en una `ListaEnlazada` con búsqueda O(n);

## 3. Experimento: lista enlazada vs. tabla hash

Se cargaron 10 000 clientes con códigos aleatorios y se midió, con
`time.perf_counter()`, el tiempo de 1 000 búsquedas por código en cada
estructura (`experimento.py`, semilla 42).

| Estructura | Tiempo de 1 000 búsquedas (s) |
|---|---|
| ListaEnlazada | 0.245153 s |
| TablaHash | 0.000432 s |

La tabla hash fue 512 veces más rápida. Al final, la tabla quedó con
capacidad 25717 y factor de carga 0.389.

### Interpretación
- La lista recorre nodo por nodo: la búsqueda es O(n). Con 10 000
  clientes, en promedio revisa unos 5 000 nodos por búsqueda.
- La tabla hash calcula la posición con `codigo % capacidad` y solo
  revisa la cadena de esa posición: O(1) en promedio.
- El redimensionamiento mantiene el factor de carga por debajo de 0.75,
  así que las cadenas se mantienen cortas.
- La ventaja de la tabla se reduce si hay muchas colisiones.
- A cambio, la tabla no guarda los datos ordenados; por eso en la
  Fase 3 se usa un árbol para los reportes ordenados.
## 4. ColaPrioridad
Dos colas internas (urgentes y normales): encolar y desencolar en O(1) y orden de
llegada dentro de cada prioridad. Una lista ordenada costaría O(n) por inserción.

## 5. Árbol BST de clientes
- Los clientes se guardan en un `ArbolBST` ordenado por código (`__lt__` y `__eq__`).
- **Reporte ordenado:** recorrido inorden, O(n).
- **Reporte por rango:** inorden con poda; no baja por las ramas que no pueden tener
  códigos del rango. En una prueba de 1023 nodos y 11 clientes en el rango, hizo
  73 comparaciones en vez de recorrer todo.
- **Hash vs árbol:** la tabla busca en O(1) promedio pero sin orden; el árbol da el
  orden gratis y busca en O(log n) si está equilibrado. Se usan las dos.

## 6. Límite de recursión en el árbol
Con códigos en orden ascendente el BST se vuelve una cadena y `insertar` (recursivo)
falla con `RecursionError`. Medido en Python 3.14.6 (límite 1000): falló al insertar
el código 999. Con códigos desordenados la altura es cercana a log n y no ocurre.
Se solucionaría con un árbol balanceado (AVL) o con inserción iterativa.