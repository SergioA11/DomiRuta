# DomiRuta Manizales

Proyecto final de Estructuras de datos aplicadas (230G8F), Universidad de Caldas.
Sistema de domicilios hecho con estructuras de datos propias (nodos enlazados),
sin `list`, `dict`, `set`, `tuple`, `collections` ni librerías externas.

## Integrantes
- Sergio Alejandro Cañon Amaya
- Leonardo Parra Galeano

## Requisitos
- Python 3.14 (probado con 3.14.6). No hay que instalar paquetes.

## Cómo ejecutar
```
py main.py          # menú de consola
py pruebas.py       # pruebas
py experimento.py   # lista enlazada vs tabla hash
```

## Menú
1. Registrar cliente (tabla hash y árbol BST)
2. Buscar cliente por código (tabla hash)
3. Crear pedido (normal o urgente)
4. Asignar siguiente pedido (los urgentes primero)
5. Cancelar pedido
6. Ver cola de espera
7. Ver historial y total de un cliente (recursivo)
8. Deshacer última operación (pila)
9. Reporte: clientes ordenados por código (inorden)
10. Reporte: clientes en un rango de códigos (con poda)
0. Salir

## Estructura
- `estructuras/`: Nodo, ListaEnlazada, Pila, Cola, ColaPrioridad, TablaHash, ArbolBST
- `modelo/`: Cliente, Pedido, Operacion
- `servicios/`: GestorPedidos, DirectorioClientes
- `util/`: funciones recursivas
- `pruebas.py`: casos de prueba
- `experimento.py`: experimento lista vs tabla hash
- `ANALISIS.md`: experimentos y decisiones de diseño

## Versiones (tags)
- `v1-listas`: Fase 1
- `v2-lineales`: Fase 2
- `v3-arboles`: Fase 3