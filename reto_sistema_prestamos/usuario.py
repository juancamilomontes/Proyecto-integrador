class Usuario:
    """Representa a la persona que solicita el préstamo de un equipo."""

    def __init__(self, nombre):
        self.nombre = nombre

    def __str__(self):
        return self.nombre
