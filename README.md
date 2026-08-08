# GA1-220501093-04-AA1-EV04 – Clases, Objetos y Encapsulación

Actividad de POO en Python del programa ADSO (SENA).

## Estructura

```
ejemplos_material/       # Ejemplos del material: clase/objeto y encapsulación
taller_clases_objetos/   # Taller: clase Libro
taller_encapsulacion/    # Taller: clase CuentaBancaria (atributos privados y @property)
reto_sistema_prestamos/  # Reto: Sistema de Préstamos de Equipos con menú interactivo
```

## Cómo ejecutar

```bash
python3 ejemplos_material/clases_objetos.py
python3 ejemplos_material/encapsulacion.py
python3 taller_clases_objetos/main.py
python3 taller_encapsulacion/main.py
cd reto_sistema_prestamos && python3 main.py
```

## Explicación

- **Taller de Clases y Objetos**: clase `Libro` con `prestar()`, `devolver()` e
  `informacion()`, probada con dos objetos.
- **Taller de Encapsulación**: clase `CuentaBancaria` con `_titular` (solo
  lectura) y `_saldo` (con validación vía `@property.setter`, lanza
  `ValueError` si es negativo), y métodos `depositar`/`retirar` que devuelven
  `True`/`False`.
- **Reto (Sistema de Préstamos de Equipos)**: el proyecto original pedía usar
  listas, tuplas y diccionarios. Aquí se traduce a POO:
  - `Equipo`: encapsula su disponibilidad (`__disponible`) y su historial de
    préstamos (lista de objetos `Prestamo`).
  - `Usuario`: representa a quien pide el préstamo.
  - `Prestamo`: equivale a la tupla inmutable `(usuario, fecha)` — una vez
    creado no se puede modificar, solo se lee vía propiedades.
  - `SistemaPrestamos`: gestiona el inventario con un diccionario
    (`nombre_equipo -> Equipo`) y expone los mismos métodos del enunciado:
    `mostrar_equipos`, `registrar_prestamo`, `devolver_equipo`,
    `ver_historial`, `agregar_equipo` y `menu` (menú interactivo por consola).

## Reflexión

Traducir el proyecto original (basado en listas/tuplas/diccionarios) a POO
significó decidir qué guardaba cada clase: el diccionario pasó a ser el
inventario de objetos `Equipo`, la tupla `(usuario, fecha)` se convirtió en la
clase inmutable `Prestamo`, y la lista de historial quedó encapsulada dentro
de cada `Equipo`. Esto deja el estado protegido: nada fuera de las clases
puede cambiar directamente si un equipo está disponible o alterar su
historial, todo pasa por métodos controlados.
