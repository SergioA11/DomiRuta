from typing import Generic, Optional, TypeVar

from estructuras.nodo import Nodo

T = TypeVar("T")


class Pila(Generic[T]):
    """Pila (LIFO) implementada con nodos enlazados."""

    def __init__(self) -> None:
        """Crea una pila vacía."""
        # empezamos con el lavaplatos vacío: no hay ningún plato arriba
        self._cima: Optional[Nodo[T]] = None
        self._tamano: int = 0

    def esta_vacia(self) -> bool:
        """Retorna True si la pila no tiene elementos."""
        return self._tamano == 0

    def __len__(self) -> int:
        """Retorna cuántos elementos hay en la pila."""
        return self._tamano

    def apilar(self, dato: T) -> None:
        """Agrega un elemento a la cima de la pila."""
        nuevo_nodo = Nodo(dato, self._cima)
        self._cima = nuevo_nodo
        self._tamano += 1

    def desapilar(self) -> Optional[T]:
        """Quita y retorna el elemento de la cima; lanza IndexError si está vacía."""
        if self.esta_vacia():
            raise IndexError("Pila vacía.")
        dato = self._cima._dato
        self._cima = self._cima._siguiente
        self._tamano -= 1
        return dato

    def cima(self) -> Optional[T]:
        """Retorna el elemento de la cima sin quitarlo; lanza IndexError si está vacía."""
        if self.esta_vacia():
            raise IndexError("Pila vacía.")
        return self._cima._dato