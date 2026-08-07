# Sistema de Préstamos de Equipos (POO)

Aplicación en Python que gestiona el inventario, los préstamos y las devoluciones de equipos de cómputo de una institución, aplicando **Programación Orientada a Objetos**.

## Cómo ejecutarlo

```bash
python3 prestamos_equipos.py
```

---

## Diseño de clases y encapsulación

El sistema se organiza en tres clases con responsabilidades separadas:

### `Prestamo`

Representa un único préstamo. Guarda internamente los datos `(usuario, fecha)` como **tupla**, dentro de un atributo "privado" `_datos`. No se exponen setters: solo hay `properties` de solo lectura (`usuario`, `fecha`), por lo que un préstamo, una vez creado, no puede alterarse desde fuera de la clase. Esto reproduce la inmutabilidad que pedía el diseño original con tuplas, pero ahora encapsulada en un objeto.

### `Equipo`

Representa un equipo del inventario. Encapsula dos datos sensibles:

- `_disponible` (bool): el estado del equipo.
- `_historial` (list de objetos `Prestamo`): el historial de préstamos.

Estos atributos son privados (prefijo `_`) y solo se exponen mediante `properties` de **solo lectura**. La única forma de modificarlos desde fuera es a través de los métodos `prestar()` y `devolver()`, que además validan las reglas de negocio (no prestar un equipo ya prestado, no devolver uno que ya está disponible) lanzando `ValueError` si se viola la regla. Esto es encapsulación real: nadie puede poner `equipo._disponible = True` sin pasar por la validación de la clase.

### `SistemaPrestamos`

Es la clase "orquestadora". Contiene el **diccionario** principal (`_equipos`: nombre → objeto `Equipo`) y expone los métodos que antes eran funciones sueltas: `mostrar_equipos()`, `registrar_prestamo()`, `devolver_equipo()`, `ver_historial()`, `agregar_equipo()` y `menu()`. Cada método maneja la interacción con el usuario (`input`/`print`) y delega la lógica de negocio a los objetos `Equipo`/`Prestamo` correspondientes, en vez de manipular diccionarios y tuplas sueltas directamente.

### Resumen de la relación con las estructuras de datos originales

| Estructura pedida             | Dónde vive ahora            |
| ----------------------------- | --------------------------- |
| Diccionario de inventario     | `SistemaPrestamos._equipos` |
| Lista de historial por equipo | `Equipo._historial`         |
| Tupla `(usuario, fecha)`      | `Prestamo._datos`           |

---

## Ejemplo de ejecución (consola)

```
========= Sistema de Préstamos de Equipos =========
1. Ver equipos disponibles
2. Registrar préstamo
3. Devolver equipo
4. Ver historial de préstamos
5. Agregar nuevo equipo
6. Salir del programa
=====================================================
Seleccione una opción: 5
Nombre del nuevo equipo: Portátil Dell
✔ Equipo 'Portátil Dell' registrado exitosamente.

Seleccione una opción: 2

--- Inventario de Equipos ---
Portátil Dell        | Disponible

Nombre exacto del equipo a prestar: Portátil Dell
Nombre del usuario que solicita el préstamo: Carlos Herrera
✔ Préstamo registrado: 'Portátil Dell' -> Carlos Herrera (2026-08-07)

Seleccione una opción: 3
Nombre exacto del equipo a devolver: Portátil Dell
✔ Equipo 'Portátil Dell' devuelto correctamente.

Seleccione una opción: 4

--- Historial de Préstamos ---

Portátil Dell:
  Usuario: Carlos Herrera | Fecha: 2026-08-07
```

1. **Menú Principal:** ![En esta imagen aparecera el menu principal.](image-6.png)
2. **Ver equipos disponibles:** ![En esta imagen aparecera los equipos disponibles.](image.png)
3. **Resgistrar prestamo:** ![En esta imagen aparecera Registrar prestamo.](image-1.png)
4. **Devolver equipo:** ![En esta imagen aparecera los equipos devueltos ](image-2.png)
5. **Historial de prestamo** ![En esta imagen aparecera el historial de prestamo.](image-3.png)
6. **Agregar nuevo equipo** ![En esta imagen aparecera un nuevo equipo registrado](image-4.png)
7. **Salir del programa** ![En esta imagen aparecera que salimos del programa](image-5.png)

---

## Reflexión personal

Migrar el sistema de funciones sueltas a POO cambió principalmente el "dueño" de los datos: antes cualquier función podía tocar directamente el diccionario de equipos y las tuplas de préstamo; ahora esa responsabilidad quedó encerrada dentro de `Equipo` y `Prestamo`, que son los únicos que pueden cambiar su propio estado, y solo si se cumplen las reglas de negocio.

El reto principal fue decidir qué tan "encapsulado" dejar cada dato: exponer `historial` como property de solo lectura mantiene la lista protegida de reasignaciones externas, aunque técnicamente sigue siendo la misma lista mutable por dentro (una limitación consciente, no un descuido). Ese tipo de decisiones —hasta dónde encapsular sin sobrediseñar un ejercicio de clase— fue el aprendizaje más útil del ejercicio, más allá de la sintaxis de clases en sí.
