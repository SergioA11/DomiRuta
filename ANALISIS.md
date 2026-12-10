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
  en la Fase 2 los reemplaza una tabla hash.