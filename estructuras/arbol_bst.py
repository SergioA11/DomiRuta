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

    def eliminar(self, dato: T) -> bool:
        """Elimina un dato; retorna False si no existía."""
        tamano_antes = self._tamano
        self._raiz = self._eliminar(self._raiz, dato)
        return self._tamano < tamano_antes

    def _eliminar(self, nodo: Optional[NodoArbol[T]], dato: T) -> Optional[NodoArbol[T]]:
        """Elimina el dato del subárbol de nodo y retorna la nueva raíz del subárbol."""
        # Caso base: el dato no está en este camino.
        if nodo is None:
            return None
        if dato < nodo._dato:
            nodo._izquierdo = self._eliminar(nodo._izquierdo, dato)
            return nodo
        if nodo._dato < dato:
            nodo._derecho = self._eliminar(nodo._derecho, dato)
            return nodo
        # Encontrado. Caso 1 (hoja) y caso 2 (un hijo): lo reemplaza su hijo.
        if nodo._izquierdo is None:
            self._tamano -= 1
            return nodo._derecho
        if nodo._derecho is None:
            self._tamano -= 1
            return nodo._izquierdo
        # Caso 3 (dos hijos): toma el sucesor inorden (el menor del subárbol
        # derecho) y luego elimina ese sucesor de donde estaba.
        sucesor = nodo._derecho
        while sucesor._izquierdo is not None:
            sucesor = sucesor._izquierdo
        nodo._dato = sucesor._dato
        nodo._derecho = self._eliminar(nodo._derecho, sucesor._dato)
        return nodo

    def altura(self) -> int:
        """Retorna la altura: cantidad de niveles (árbol vacío: 0, un nodo: 1)."""
        return self._altura(self._raiz)

    def _altura(self, nodo: Optional[NodoArbol[T]]) -> int:
        """Altura del subárbol de nodo, de forma recursiva."""
        # Caso base: subárbol vacío.
        if nodo is None:
            return 0
        altura_izquierda = self._altura(nodo._izquierdo)
        altura_derecha = self._altura(nodo._derecho)
        if altura_izquierda > altura_derecha:
            return 1 + altura_izquierda
        return 1 + altura_derecha

    def contar_nodos(self) -> int:
        """Retorna la cantidad de nodos, de forma recursiva."""
        return self._contar_nodos(self._raiz)

    def _contar_nodos(self, nodo: Optional[NodoArbol[T]]) -> int:
        """Cuenta los nodos del subárbol de nodo."""
        if nodo is None:
            return 0
        return 1 + self._contar_nodos(nodo._izquierdo) + self._contar_nodos(nodo._derecho)

    def contar_hojas(self) -> int:
        """Retorna la cantidad de hojas (nodos sin hijos), de forma recursiva."""
        return self._contar_hojas(self._raiz)

    def _contar_hojas(self, nodo: Optional[NodoArbol[T]]) -> int:
        """Cuenta las hojas del subárbol de nodo."""
        if nodo is None:
            return 0
        if nodo._izquierdo is None and nodo._derecho is None:
            return 1
        return self._contar_hojas(nodo._izquierdo) + self._contar_hojas(nodo._derecho)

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