from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():

    restaurante = Restaurante()

    # ==========================
    # PRODUCTOS
    # ==========================

    producto1 = Producto(
        "P001",
        "Hamburguesa Clásica",
        "Comida",
        5.50,
        True
    )

    producto2 = Producto(
        "P002",
        "Pizza Personal",
        "Comida",
        8.75,
        True
    )

    bebida1 = Bebida(
        "B001",
        "Coca Cola",
        "Bebida",
        2.00,
        True,
        "500 ml",
        "Botella"
    )

    bebida2 = Bebida(
        "B002",
        "Jugo de Naranja",
        "Bebida",
        2.50,
        True,
        "400 ml",
        "Vaso"
    )

    restaurante.registrar_producto(producto1)
    restaurante.registrar_producto(producto2)
    restaurante.registrar_producto(bebida1)
    restaurante.registrar_producto(bebida2)

    # ==========================
    # CLIENTES
    # ==========================

    cliente1 = Cliente(
        "1723456789",
        "Juan Pérez",
        "juan@gmail.com"
    )

    cliente2 = Cliente(
        "1712345678",
        "María López",
        "maria@gmail.com"
    )

    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)

    # ==========================
    # LISTAR PRODUCTOS
    # ==========================

    print("\n")
    restaurante.listar_productos()

    # ==========================
    # LISTAR CLIENTES
    # ==========================

    print("\n")
    restaurante.listar_clientes()

    # ==========================
    # BUSCAR PRODUCTO
    # ==========================

    print("\n===== BUSCAR PRODUCTO =====")

    producto = restaurante.buscar_producto("B001")

    if producto:
        producto.mostrar_informacion()
    else:
        print("Producto no encontrado.")

    # ==========================
    # BUSCAR CLIENTE
    # ==========================

    print("\n===== BUSCAR CLIENTE =====")

    cliente = restaurante.buscar_cliente("1723456789")

    if cliente:
        cliente.mostrar_informacion()
    else:
        print("Cliente no encontrado.")


if __name__ == "__main__":
    main()