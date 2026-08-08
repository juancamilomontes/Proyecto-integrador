class Equipo:
    """Representa un equipo del inventario, con su disponibilidad y su historial de préstamos."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.__disponible = True   # atributo sensible, encapsulado
        self.__historial = []      # lista de objetos Prestamo

    @property
    def disponible(self):
        return self.__disponible

    @property
    def historial(self):
        return self.__historial

    def marcar_prestado(self):
        self.__disponible = False

    def marcar_disponible(self):
        self.__disponible = True

    def agregar_prestamo(self, prestamo):
        self.__historial.append(prestamo)

    def __str__(self):
        estado = "Disponible" if self.__disponible else "Prestado"
        return f"{self.nombre} - {estado}"
