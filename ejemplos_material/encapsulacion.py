"""
Ejemplo replicado del material didáctico: Encapsulación.

La encapsulación protege los atributos sensibles de una clase,
restringiendo el acceso directo y controlando su modificación
mediante métodos (getters y setters) o propiedades (@property).

Convenciones en Python:
- atributo público   -> nombre
- atributo protegido -> _nombre (convención, acceso interno/subclases)
- atributo privado   -> __nombre (name mangling, no accesible desde fuera)
"""


class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.__saldo = saldo_inicial  # atributo privado

    # Getter
    @property
    def saldo(self):
        return self.__saldo

    def depositar(self, monto):
        if monto <= 0:
            print("El monto a depositar debe ser mayor a 0.")
            return
        self.__saldo += monto
        print(f"Depósito exitoso. Saldo actual: {self.__saldo}")

    def retirar(self, monto):
        if monto <= 0:
            print("El monto a retirar debe ser mayor a 0.")
            return
        if monto > self.__saldo:
            print("Fondos insuficientes.")
            return
        self.__saldo -= monto
        print(f"Retiro exitoso. Saldo actual: {self.__saldo}")


if __name__ == "__main__":
    cuenta = CuentaBancaria("Juan Camilo", 100000)

    print(f"Saldo inicial: {cuenta.saldo}")
    cuenta.depositar(50000)
    cuenta.retirar(30000)
    cuenta.retirar(1000000)  # fondos insuficientes

    # Intento de acceso directo al atributo privado (fallaría):
    # print(cuenta.__saldo)  -> AttributeError
    print(f"Saldo final (vía propiedad): {cuenta.saldo}")
