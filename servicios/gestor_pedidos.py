from estructuras.cola_prioridad import ColaPrioridad
from estructuras.lista_enlazada import ListaEnlazada
from estructuras.pila import Pila
from modelo.cliente import Cliente
from modelo.operacion import Operacion
from modelo.pedido import EstadoPedido, Pedido


class GestorPedidos:
    """Gestiona la creación, asignación, cancelación y deshacer de pedidos."""

    def __init__(self) -> None:
        """Crea el gestor con la cola de espera, los pedidos y la pila de operaciones."""
        self._cola_espera: ColaPrioridad[Pedido] = ColaPrioridad()
        self._pedidos: ListaEnlazada[Pedido] = ListaEnlazada()
        self._operaciones: Pila[Operacion] = Pila()
        self._siguiente_id: int = 1

    def crear_pedido(self, cliente: Cliente, descripcion: str, valor: float,
                     barrio_destino: str, urgente: bool) -> Pedido:
        """Crea un pedido, lo agrega al historial del cliente y a la cola de espera."""
        pedido = Pedido(self._siguiente_id, cliente._codigo, descripcion,
                        valor, barrio_destino, urgente)
        self._siguiente_id += 1
        cliente.agregar_pedido(pedido)
        self._pedidos.insertar_final(pedido)
        self._cola_espera.encolar(pedido, urgente)
        self._operaciones.apilar(Operacion("CREAR_PEDIDO", pedido, None))
        return pedido

    def asignar_siguiente(self) -> Pedido | None:
        """Asigna el siguiente pedido de la cola; retorna None si no hay ninguno."""
        if self._cola_espera.esta_vacia():
            return None
        pedido = self._cola_espera.desencolar()
        pedido._estado = EstadoPedido.ASIGNADO
        self._operaciones.apilar(
            Operacion("ASIGNAR_PEDIDO", pedido, EstadoPedido.EN_ESPERA))
        return pedido

    def cancelar_pedido(self, id_pedido: int) -> bool:
        """Cancela un pedido en espera; retorna False si no existe o no se puede."""
        actual = self._pedidos._cabeza
        while actual is not None:
            pedido = actual._dato
            if pedido._id == id_pedido:
                if pedido._estado != EstadoPedido.EN_ESPERA:
                    return False
                pedido._estado = EstadoPedido.CANCELADO
                self._cola_espera.eliminar(pedido)
                self._operaciones.apilar(
                    Operacion("CANCELAR_PEDIDO", pedido, EstadoPedido.EN_ESPERA))
                return True
            actual = actual._siguiente
        return False

    def deshacer(self) -> Operacion | None:
        """Revierte la última operación; retorna None si no hay ninguna."""
        if self._operaciones.esta_vacia():
            return None
        operacion = self._operaciones.desapilar()
        pedido = operacion._dato_afectado
        if operacion._tipo == "CREAR_PEDIDO":
            self._cola_espera.eliminar(pedido)
            pedido._estado = EstadoPedido.CANCELADO
        else:
            # CANCELAR_PEDIDO y ASIGNAR_PEDIDO: vuelve a EN_ESPERA y a la cola
            pedido._estado = operacion._estado_anterior
            self._cola_espera.encolar(pedido, pedido._urgente)
        return operacion

    def ver_cola(self) -> str:
        """Retorna la cola de espera como texto."""
        return str(self._cola_espera)