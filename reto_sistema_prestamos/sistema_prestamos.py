from equipo import Equipo
from usuario import Usuario
from prestamo import Prestamo


class SistemaPrestamos:
    """
    Clase gestora del sistema. Usa un diccionario para el inventario
    (nombre_equipo -> Equipo), y cada Equipo guarda internamente su
    historial de préstamos en una lista.
    """

    def __init__(self):
        self.equipos = {}  # nombre_equipo -> Equipo

    def mostrar_equipos(self):
        print("\n=== Equipos registrados ===")
        if not self.equipos:
            print("No hay equipos registrados.")
            return
        for equipo in self.equipos.values():
            print(equipo)

    def registrar_prestamo(self):
        self.mostrar_equipos()
        nombre_equipo = input("\nNombre exacto del equipo a prestar: ")
        equipo = self.equipos.get(nombre_equipo)

        if not equipo:
            print("Ese equipo no existe en el sistema.")
            return
        if not equipo.disponible:
            print(f"El equipo '{nombre_equipo}' no está disponible.")
            return

        nombre_usuario = input("Nombre del usuario que hace el préstamo: ")
        usuario = Usuario(nombre_usuario)
        prestamo = Prestamo(usuario)

        equipo.agregar_prestamo(prestamo)
        equipo.marcar_prestado()
        print(f"Préstamo registrado: '{nombre_equipo}' -> {usuario.nombre} ({prestamo.fecha})")

    def devolver_equipo(self):
        nombre_equipo = input("Nombre exacto del equipo a devolver: ")
        equipo = self.equipos.get(nombre_equipo)

        if not equipo:
            print("Ese equipo no existe en el sistema.")
            return
        if equipo.disponible:
            print(f"El equipo '{nombre_equipo}' ya está disponible.")
            return

        equipo.marcar_disponible()
        print(f"Equipo '{nombre_equipo}' devuelto correctamente.")

    def ver_historial(self):
        print("\n=== Historial de préstamos ===")
        if not self.equipos:
            print("No hay equipos registrados.")
            return
        for equipo in self.equipos.values():
            print(f"\n{equipo.nombre}:")
            if equipo.historial:
                for prestamo in equipo.historial:
                    print(f"  - {prestamo}")
            else:
                print("  Sin préstamos registrados")

    def agregar_equipo(self):
        nombre_equipo = input("Nombre del nuevo equipo: ")
        if nombre_equipo in self.equipos:
            print(f"El equipo '{nombre_equipo}' ya existe en el sistema.")
            return
        self.equipos[nombre_equipo] = Equipo(nombre_equipo)
        print(f"Equipo '{nombre_equipo}' registrado exitosamente.")

    def menu(self):
        opciones = {
            "1": self.mostrar_equipos,
            "2": self.registrar_prestamo,
            "3": self.devolver_equipo,
            "4": self.ver_historial,
            "5": self.agregar_equipo,
        }

        while True:
            print("\n===== Sistema de Préstamos de Equipos =====")
            print("1. Ver equipos disponibles")
            print("2. Registrar préstamo")
            print("3. Devolver equipo")
            print("4. Ver historial de préstamos")
            print("5. Agregar nuevo equipo")
            print("6. Salir del programa")

            opcion = input("Selecciona una opción: ")

            if opcion == "6":
                print("Saliendo del sistema. ¡Hasta luego!")
                break
            elif opcion in opciones:
                opciones[opcion]()
            else:
                print("Opción no válida, intenta de nuevo.")
