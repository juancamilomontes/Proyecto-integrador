class CuentaBancaria:
    def __init__(self, titular, saldo=0):
        self._titular = titular
        self._saldo = saldo

    @property
    def titular(self):
        return self._titular

    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, nuevo_saldo):
        if nuevo_saldo < 0:
            raise ValueError("El saldo no puede ser negativo")
        self._saldo = nuevo_saldo

    def depositar(self, cantidad):
        if cantidad > 0:
            self._saldo += cantidad
            return True
        return False

    def retirar(self, cantidad):
        if 0 < cantidad <= self._saldo:
            self._saldo -= cantidad
            return True
        return False


def main():
    cuenta = CuentaBancaria("Juan Camilo", 100000)

    print("=== Datos iniciales ===")
    print(f"Titular: {cuenta.titular}")
    print(f"Saldo: {cuenta.saldo}")

    print("\n=== Intento de modificar el titular (no debe permitirse) ===")
    try:
        cuenta.titular = "Otro nombre"
    except AttributeError as e:
        print(f"Error: {e}")

    print("\n=== Depósitos ===")
    print(f"Depositar 50000: {cuenta.depositar(50000)}")
    print(f"Depositar -1000 (inválido): {cuenta.depositar(-1000)}")
    print(f"Saldo actual: {cuenta.saldo}")

    print("\n=== Retiros ===")
    print(f"Retirar 30000: {cuenta.retirar(30000)}")
    print(f"Retirar 1000000 (sin fondos): {cuenta.retirar(1000000)}")
    print(f"Saldo actual: {cuenta.saldo}")

    print("\n=== Modificar saldo directamente vía la propiedad ===")
    cuenta.saldo = 200000
    print(f"Saldo actualizado: {cuenta.saldo}")

    print("\n=== Intento de establecer saldo negativo ===")
    try:
        cuenta.saldo = -500
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
