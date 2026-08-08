from datetime import date


class Prestamo:
    

    def __init__(self, usuario, fecha=None):
        self.__usuario = usuario
        self.__fecha = fecha or date.today()

    @property
    def usuario(self):
        return self.__usuario

    @property
    def fecha(self):
        return self.__fecha

    def __str__(self):
        return f"{self.__usuario.nombre} - {self.__fecha}"
