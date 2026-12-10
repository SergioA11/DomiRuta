from enum import Enum


class EstadoPedido(Enum):
    """Estados posibles de un pedido."""
    EN_ESPERA = 1
    ASIGNADO = 2
    ENTREGADO = 3
    CANCELADO = 4


class Pedido:
    """Pedido de un cliente."""

    def __init__(self, id: int, codigo_cliente: int, descripcion: str,
                 valor: float, barrio_destino: str, urgente: bool) -> None:
        """Crea un pedido; el estado inicial es EN_ESPERA."""
        self._id: int = id
        self._codigo_cliente: int = codigo_cliente
        self._descripcion: str = descripcion
        self._valor: float = valor
        self._barrio_destino: str = barrio_destino
        self._urgente: bool = urgente
        self._estado: EstadoPedido = EstadoPedido.EN_ESPERA

    def __str__(self) -> str:
        """Resumen del pedido en una línea."""
        return f"Pedido {self._id}: {self._descripcion} - ${self._valor} ({self._estado.name})"