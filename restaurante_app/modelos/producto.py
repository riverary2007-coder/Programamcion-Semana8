class Producto:
    """
    Clase que representa un producto del restaurante.
    """

    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float,
        disponible: bool
    ) -> None:

        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    @property
    def codigo(self) -> str:
        return self.__codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        if valor.strip() == "":
            raise ValueError("El código no puede estar vacío.")
        self.__codigo = valor

    @property
    def nombre(self) -> str:
        return self.__nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if valor.strip() == "":
            raise ValueError("El nombre no puede estar vacío.")
        self.__nombre = valor

    @property
    def categoria(self) -> str:
        return self.__categoria

    @categoria.setter
    def categoria(self, valor: str) -> None:
        if valor.strip() == "":
            raise ValueError("La categoría no puede estar vacía.")
        self.__categoria = valor

    @property
    def precio(self) -> float:
        return self.__precio

    @precio.setter
    def precio(self, valor: float) -> None:
        if valor <= 0:
            raise ValueError("El precio debe ser mayor que cero.")
        self.__precio = valor

    def mostrar_informacion(self) -> None:
        estado = "Sí" if self.disponible else "No"

        print("=" * 40)
        print("PRODUCTO")
        print("=" * 40)
        print(f"Código      : {self.codigo}")
        print(f"Nombre      : {self.nombre}")
        print(f"Categoría   : {self.categoria}")
        print(f"Precio      : ${self.precio:.2f}")
        print(f"Disponible  : {estado}")