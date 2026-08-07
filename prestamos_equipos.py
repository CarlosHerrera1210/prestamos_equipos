"""
Sistema de Préstamos de Equipos
--------------------------------
Aplicación en Python que gestiona el inventario, los préstamos y las
devoluciones de equipos de cómputo, implementada con Programación
Orientada a Objetos (POO).

Estructuras de datos aplicadas:
    - Diccionario -> inventario general (nombre_equipo -> objeto Equipo)
    - Lista       -> historial de préstamos dentro de cada Equipo
    - Tupla       -> datos inmutables (usuario, fecha) de cada préstamo
"""

from datetime import date


class Prestamo:
    """
    Representa un único préstamo realizado sobre un equipo.

    Los datos (usuario, fecha) se guardan internamente como una tupla,
    lo que garantiza que, una vez registrado, un préstamo no pueda ser
    modificado (inmutabilidad).
    """

    def __init__(self, usuario: str, fecha: str):
        # Tupla inmutable: (usuario, fecha)
        self._datos = (usuario, fecha)

    @property
    def usuario(self) -> str:
        return self._datos[0]

    @property
    def fecha(self) -> str:
        return self._datos[1]

    def __str__(self) -> str:
        return f"Usuario: {self.usuario} | Fecha: {self.fecha}"


class Equipo:
    """
    Representa un equipo de cómputo del inventario.

    Encapsula su propio estado de disponibilidad y su historial de
    préstamos (lista de objetos Prestamo), exponiendo únicamente los
    métodos necesarios para modificarlos de forma controlada.
    """

    def __init__(self, nombre: str):
        self._nombre = nombre
        self._disponible = True
        self._historial = []  # Lista de objetos Prestamo

    # ---------- Propiedades de solo lectura (encapsulación) ----------
    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def disponible(self) -> bool:
        return self._disponible

    @property
    def historial(self) -> list:
        return self._historial

    # ---------------------- Comportamiento ----------------------
    def prestar(self, usuario: str, fecha: str) -> Prestamo:
        """Registra un nuevo préstamo y cambia el estado del equipo."""
        if not self._disponible:
            raise ValueError(f"El equipo '{self._nombre}' ya está prestado.")
        prestamo = Prestamo(usuario, fecha)
        self._historial.append(prestamo)
        self._disponible = False
        return prestamo

    def devolver(self) -> None:
        """Marca el equipo como disponible nuevamente."""
        if self._disponible:
            raise ValueError(f"El equipo '{self._nombre}' ya está disponible.")
        self._disponible = True

    def __str__(self) -> str:
        estado = "Disponible" if self._disponible else "Prestado"
        return f"{self._nombre:<20} | {estado}"


class SistemaPrestamos:
    """
    Clase principal que administra el inventario completo de equipos
    (diccionario nombre -> Equipo) y ofrece el menú interactivo.
    """

    def __init__(self):
        self._equipos = {}  # Diccionario: nombre_equipo -> Equipo

    # ---------------------- Operaciones del sistema ----------------------
    def agregar_equipo(self) -> None:
        nombre = input("Nombre del nuevo equipo: ").strip()
        if nombre in self._equipos:
            print(f"⚠ El equipo '{nombre}' ya existe en el sistema.")
            return
        self._equipos[nombre] = Equipo(nombre)
        print(f"✔ Equipo '{nombre}' registrado exitosamente.")

    def mostrar_equipos(self) -> None:
        if not self._equipos:
            print("No hay equipos registrados todavía.")
            return
        print("\n--- Inventario de Equipos ---")
        for equipo in self._equipos.values():
            print(equipo)

    def registrar_prestamo(self) -> None:
        self.mostrar_equipos()
        nombre = input("\nNombre exacto del equipo a prestar: ").strip()
        equipo = self._equipos.get(nombre)

        if equipo is None:
            print(f"✘ El equipo '{nombre}' no existe en el sistema.")
            return
        if not equipo.disponible:
            print(f"✘ El equipo '{nombre}' ya está prestado.")
            return

        usuario = input("Nombre del usuario que solicita el préstamo: ").strip()
        fecha = date.today().isoformat()
        equipo.prestar(usuario, fecha)
        print(f"✔ Préstamo registrado: '{nombre}' -> {usuario} ({fecha})")

    def devolver_equipo(self) -> None:
        nombre = input("Nombre exacto del equipo a devolver: ").strip()
        equipo = self._equipos.get(nombre)

        if equipo is None:
            print(f"✘ El equipo '{nombre}' no existe en el sistema.")
            return
        if equipo.disponible:
            print(f"✘ El equipo '{nombre}' no se encuentra prestado actualmente.")
            return

        equipo.devolver()
        print(f"✔ Equipo '{nombre}' devuelto correctamente.")

    def ver_historial(self) -> None:
        if not self._equipos:
            print("No hay equipos registrados todavía.")
            return
        print("\n--- Historial de Préstamos ---")
        for equipo in self._equipos.values():
            print(f"\n{equipo.nombre}:")
            if not equipo.historial:
                print("  Sin préstamos registrados.")
            else:
                for prestamo in equipo.historial:
                    print(f"  {prestamo}")

    # ---------------------------- Menú ----------------------------
    def menu(self) -> None:
        opciones = {
            "1": self.mostrar_equipos,
            "2": self.registrar_prestamo,
            "3": self.devolver_equipo,
            "4": self.ver_historial,
            "5": self.agregar_equipo,
        }

        while True:
            print(
                "\n========= Sistema de Préstamos de Equipos =========\n"
                "1. Ver equipos disponibles\n"
                "2. Registrar préstamo\n"
                "3. Devolver equipo\n"
                "4. Ver historial de préstamos\n"
                "5. Agregar nuevo equipo\n"
                "6. Salir del programa\n"
                "====================================================="
            )
            opcion = input("Seleccione una opción: ").strip()

            if opcion == "6":
                print("Gracias por usar el sistema. ¡Hasta pronto!")
                break

            accion = opciones.get(opcion)
            if accion:
                accion()
            else:
                print("✘ Opción inválida, por favor intente nuevamente.")


if __name__ == "__main__":
    sistema = SistemaPrestamos()
    sistema.menu()