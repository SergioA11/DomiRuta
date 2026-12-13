from typing import Generic, Optional, TypeVar

T = TypeVar("T")


class NodoArbol(Generic[T]):
    """Nodo de un árbol binario con un dato y dos hijos."""

    def __init__(self, dato: T) -> None:
        """Crea un nodo sin hijos."""
        self._dato: T = dato
        self._izquierdo: Optional["NodoArbol[T]"] = None
        self._derecho: Optional["NodoArbol[T]"] = None


class ArbolBST(Generic[T]):
    """Árbol binario de búsqueda; los datos deben ser comparables con <."""

    def __init__(self) -> None:
        """Crea un árbol vacío."""
        self._raiz: Optional[NodoArbol[T]] = None
        self._tamano: int = 0

    def esta_vacio(self) -> bool:
        """Retorna True si el árbol no tiene nodos."""
        return self._raiz is None

    def __len__(self) -> int:
        """Retorna cuántos datos hay en el árbol."""
        return self._tamano

    def insertar(self, dato: T) -> bool:
        """Inserta un dato; retorna False si ya existía (no se aceptan duplicados)."""
        tamano_antes = self._tamano
        self._raiz = self._insertar(self._raiz, dato)
        return self._tamano > tamano_antes

    def _insertar(self, nodo: Optional[NodoArbol[T]], dato: T) -> NodoArbol[T]:
        """Inserta el dato en el subárbol de nodo y retorna la raíz del subárbol."""
        # Caso base: lugar vacío, aquí va el nuevo nodo.
        if nodo is None:
            self._tamano += 1
            return NodoArbol(dato)
        if dato < nodo._dato:
            nodo._izquierdo = self._insertar(nodo._izquierdo, dato)
        elif nodo._dato < dato:
            nodo._derecho = self._insertar(nodo._derecho, dato)
        # Si ninguno es menor, el dato ya existe y no se hace nada.
        return nodo

    def buscar(self, dato: T) -> T | None:
        """Retorna el dato almacenado que coincide con el buscado, o None."""
        actual = self._raiz
        while actual is not None:
            if dato < actual._dato:
                actual = actual._izquierdo
            elif actual._dato < dato:
                actual = actual._derecho
            else:
                return actual._dato
        return None

    def minimo(self) -> T:
        """Retorna el dato menor; lanza IndexError si el árbol está vacío."""
        if self._raiz is None:
            raise IndexError("Árbol vacío")
        actual = self._raiz
        while actual._izquierdo is not None:
            actual = actual._izquierdo
        return actual._dato

    def maximo(self) -> T:
        """Retorna el dato mayor; lanza IndexError si el árbol está vacío."""
        if self._raiz is None:
            raise IndexError("Árbol vacío")
        actual = self._raiz
        while actual._derecho is not None:
            actual = actual._derecho
        return actual._dato