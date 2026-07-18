class Cliente:
    """
    Clase que representa un cliente del restaurante.
    """

    def __init__(
        self,
        identificacion: str,
        nombre: str,
        correo: str
    ) -> None:

        self.identificacion = identificacion
        self.nombre = nombre
        self.correo = correo

    @property
    def identificacion(self) -> str:
        return self.__identificacion

    @identificacion.setter
    def identificacion(self, valor: str) -> None:
        if valor.strip() == "":
            raise ValueError("La identificación no puede estar vacía.")
        self.__identificacion = valor

    @property
    def nombre(self) -> str:
        return self.__nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if valor.strip() == "":
            raise ValueError("El nombre no puede estar vacío.")
        self.__nombre = valor

    @property
    def correo(self) -> str:
        return self.__correo

    @correo.setter
    def correo(self, valor: str) -> None:
        if "@" not in valor or "." not in valor:
            raise ValueError("Correo electrónico inválido.")
        self.__correo = valor

    def mostrar_informacion(self) -> None:
        print("=" * 40)
        print("CLIENTE")
        print("=" * 40)
        print(f"Identificación : {self.identificacion}")
        print(f"Nombre         : {self.nombre}")
        print(f"Correo         : {self.correo}")
        print("=" * 40)