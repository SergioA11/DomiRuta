from typing import Any


class Operacion:
    """Operación del operador, que se apila para poder deshacerla."""

    def __init__(self, tipo: str, dato_afectado: Any, estado_anterior: Any) -> None:
        """Crea una operación con su tipo, el dato afectado y el estado previo."""
        self._tipo: str = tipo
        self._dato_afectado: Any = dato_afectado
        self._estado_anterior: Any = estado_anterior

    def __str__(self) -> str:
        """Resumen de la operación en una línea."""
        return f"{self._tipo}: {self._dato_afectado}"