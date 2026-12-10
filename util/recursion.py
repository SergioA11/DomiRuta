from typing import Any, Optional
from estructuras.nodo import Nodo

def sumar_valores(nodo: Optional[Nodo[Any]]) -> float:
    # Recursión lineal: después de la llamada aún falta sumar.
    """Suma el valor de todos los pedidos desde este nodo en adelante."""
    # Caso base: nodo vacío, la suma es 0. 
    if nodo is None:
        return 0.0

    # Caso recursivo: valor de este pedido + suma del resto.
    return nodo._dato._valor + sumar_valores(nodo._siguiente)


def contar_urgentes(nodo: Optional[Nodo[Any]]) -> int:
    # Recursión lineal: después de la llamada aún falta sumar.
    """Cuenta los pedidos urgentes desde este nodo en adelante."""
    # Caso base: nodo vacío, no hay urgentes.
    if nodo is None:
        return 0
    # Caso recursivo: cuenta este nodo (1 si es urgente) + el resto.
    if nodo._dato._urgente:
        return 1 + contar_urgentes(nodo._siguiente)
    return contar_urgentes(nodo._siguiente)

def buscar_recursivo(nodo: Optional[Nodo[Any]],dato: Any) -> bool:
    # Recursión de cola: la llamada es lo último que se hace.
    """Indica si el dato está en la lista desde este nodo en adelante."""
    # Caso base 1: llegamos al final sin encontrarlo.
    if nodo is None:
        return False
    # Caso base 2: encontramos el dato.
    if nodo._dato == dato:
        return True
    # Caso recursivo: buscar en el resto de la lista.
    return buscar_recursivo(nodo._siguiente, dato)

def invertir_lista(nodo: Optional[Nodo[Any]]) -> Optional[Nodo[Any]]:
    # Recursión lineal: después de la llamada aún se reenlazan nodos
    """Invierte la lista y retorna la nueva cabeza."""
    # Caso base: lista vacía o un solo nodo, ya está invertida.
    if nodo is None or nodo._siguiente is None:
        return nodo
    # Caso recursivo: invertir el resto y colgar este nodo al final.
    nueva_cabeza = invertir_lista(nodo._siguiente)
    nodo._siguiente._siguiente = nodo
    nodo._siguiente = None
    return nueva_cabeza
