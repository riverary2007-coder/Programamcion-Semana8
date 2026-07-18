from modelos.producto import Producto


class Bebida(Producto):
    """
    Clase que representa una bebida.
    Hereda de Producto.
    """

    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float,
        disponible: bool,
        tamano: str,
        envase: str
    ) -> None:

        super().__init__(
            codigo,
            nombre,
            categoria,
            precio,
            disponible
        )

        self.tamano = tamano
        self.envase = envase

    @property
    def tamano(self) -> str:
        return self.__tamano

    @tamano.setter
    def tamano(self, valor: str) -> None:
        if valor.strip() == "":
            raise ValueError("El tamaño no puede estar vacío.")
        self.__tamano = valor

    @property
    def envase(self) -> str:
        return self.__envase

    @envase.setter
    def envase(self, valor: str) -> None:
        if valor.strip() == "":
            raise ValueError("El envase no puede estar vacío.")
        self.__envase = valor

    def mostrar_informacion(self) -> None:
        """
        Sobrescribe el método de Producto.
        """

        super().mostrar_informacion()

        print(f"Tamaño      : {self.tamano}")
        print(f"Envase      : {self.envase}")
        print("=" * 40)