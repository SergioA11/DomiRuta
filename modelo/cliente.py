from estructuras.lista_enlazada import ListaEnlazada
from modelo.pedido import Pedido


class Cliente:
    """Cliente de DomiRuta con su historial de pedidos."""

    def __init__(self, codigo: int, nombre: str, telefono: str, barrio: str) -> None:
        """Crea un cliente con el historial vacío."""
        self._codigo: int = codigo
        self._nombre: str = nombre
        self._telefono: str = telefono
        self._barrio: str = barrio
        self._historial: ListaEnlazada[Pedido] = ListaEnlazada()

    def agregar_pedido(self, pedido: Pedido) -> None:
        """Agrega un pedido al historial del cliente."""
        self._historial.insertar_final(pedido)

    def __str__(self) -> str:
        """Resumen del cliente en una línea."""
        return f"[{self._codigo}] {self._nombre} - {self._telefono} ({self._barrio})"

    def __lt__(self, otro: "Cliente") -> bool:
        """Un cliente es menor que otro si su código es menor."""
        return self._codigo < otro._codigo

    def __eq__(self, otro: object) -> bool:
        """Dos clientes son iguales si tienen el mismo código."""
        if not isinstance(otro, Cliente):
            return NotImplemented
        return self._codigo == otro._codigo