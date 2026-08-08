"""
Ejemplo replicado del material didáctico: Concepto teórico de clase y objeto.

Una clase es un molde que define atributos (datos) y métodos (comportamientos).
Un objeto es una instancia concreta de esa clase.
"""


class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def saludar(self):
        return f"Hola, mi nombre es {self.nombre} y tengo {self.edad} años."

    def __str__(self):
        return f"Persona({self.nombre}, {self.edad} años)"


if __name__ == "__main__":
    persona1 = Persona("Juan Camilo", 22)
    persona2 = Persona("Laura", 19)

    print(persona1.saludar())
    print(persona2.saludar())

    print(persona1)
    print(persona2)
