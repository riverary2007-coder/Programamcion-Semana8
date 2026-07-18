from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """
    Clase que administra los productos y clientes del restaurante.
    """

    def __init__(self) -> None:
        self.productos: list[Producto] = []
        self.clientes: list[Cliente] = []

    # ==========================
    # PRODUCTOS
    # ==========================

    def registrar_producto(self, producto: Producto) -> None:
        """
        Registra un nuevo producto.
        """

        for p in self.productos:
            if p.codigo == producto.codigo:
                print("Error: Ya existe un producto con ese código.")
                return

        self.productos.append(producto)
        print("Producto registrado correctamente.")

    def listar_productos(self) -> None:

        if len(self.productos) == 0:
            print("No existen productos registrados.")
            return

        print("\n===== LISTA DE PRODUCTOS =====\n")

        for producto in self.productos:
            producto.mostrar_informacion()

    def buscar_producto(self, codigo: str):

        for producto in self.productos:
            if producto.codigo == codigo:
                return producto

        return None

    # ==========================
    # CLIENTES
    # ==========================

    def registrar_cliente(self, cliente: Cliente) -> None:
        """
        Registra un nuevo cliente.
        """

        for c in self.clientes:
            if c.identificacion == cliente.identificacion:
                print("Error: Ya existe un cliente con esa identificación.")
                return

        self.clientes.append(cliente)
        print("Cliente registrado correctamente.")

    def listar_clientes(self) -> None:

        if len(self.clientes) == 0:
            print("No existen clientes registrados.")
            return

        print("\n===== LISTA DE CLIENTES =====\n")

        for cliente in self.clientes:
            cliente.mostrar_informacion()

    def buscar_cliente(self, identificacion: str):

        for cliente in self.clientes:
            if cliente.identificacion == identificacion:
                return cliente

        return None