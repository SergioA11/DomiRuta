from typing import Generic, Optional, TypeVar

T = TypeVar("T")


class Nodo(Generic[T]):
    """Nodo con un dato y una referencia al siguiente nodo."""

    def __init__(self, dato: T, siguiente: Optional["Nodo[T]"] = None) -> None:
        """Crea un nodo con su dato y, opcionalmente, su siguiente nodo."""
        self._dato: T = dato
        self._siguiente: Optional["Nodo[T]"] = siguiente

    def __str__(self) -> str:
        """Retorna el dato del nodo como texto."""
        return str(self._dato)