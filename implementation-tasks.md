# Tareas de implementación

Checklist de trabajo derivada de `BRIEFING.md` y `plan.md`. Estas tareas describen cambios futuros; este documento no implementa código.

## Estado y funciones

- [X] Definir el estado en memoria de las tareas, con `id` y `title`, el siguiente ID disponible y el indicador de cambios sin guardar.
- [X] Implementar `add_one_task(title)`: rechazar títulos vacíos o con solo espacios; asignar el ID siguiente y marcar cambios pendientes.
- [X] Implementar `print_list()`: mostrar una lista vacía con un mensaje claro; si hay tareas, mostrar posición actual desde 1, ID estable y título.
- [X] Implementar `delete_task(number_to_delete)`: buscar por ID, eliminar la tarea correspondiente y marcar cambios pendientes; si el ID no existe, informar sin cambiar el estado.

## Persistencia

- [X] Implementar `save_todos()` usando el módulo estándar `csv` y `todos.csv` en el directorio de ejecución.
- [X] Escribir la primera fila `NEXT_ID,<siguiente_id>` y luego una fila `<id>,<titulo>` por tarea, sin encabezado.
- [X] Conservar correctamente títulos con comas, comillas u otros caracteres CSV.
- [X] Limpiar el indicador de cambios solo cuando el guardado termine correctamente; informar de errores sin presentar los datos como guardados.
- [X] Implementar `load_todos()` para validar el contador, la estructura, los IDs únicos y los títulos antes de reemplazar la lista activa.
- [X] Si la carga falla o el archivo no existe durante una carga manual, informar y conservar la lista, el siguiente ID y el estado de cambios sin guardar.
- [X] Si la carga es válida, reemplazar la lista activa y el siguiente ID por los del archivo.
- [X] Comprobar que el siguiente ID se guarda y carga aunque no queden tareas, y que los IDs eliminados no se reutilizan.

## CLI y ciclo de vida

- [X] Cargar automáticamente al iniciar si `todos.csv` existe; si no existe, iniciar con una lista vacía y el ID inicial 1.
- [X] Añadir un menú de terminal que permita repetir operaciones: agregar, listar, eliminar, guardar, cargar y salir.
- [X] Validar las opciones del menú y las entradas de ID sin terminar inesperadamente el programa.
- [X] Al salir con cambios pendientes, ofrecer guardar, salir sin guardar o cancelar la salida.
- [X] Si el guardado elegido al salir falla, mantener los cambios pendientes y permitir reintentar o cancelar la salida.

## Verificación manual

- [X] Agregar varias tareas en una ejecución y comprobar que reciben IDs distintos.
- [X] Borrar una tarea por ID y verificar que las posiciones visibles pueden cambiar, pero los IDs restantes no.
- [X] Guardar, reiniciar y cargar; comprobar que tareas e IDs se conservan y que el siguiente ID avanza.
- [X] Eliminar todas las tareas, guardar y reiniciar; comprobar que el siguiente ID no vuelve a 1.
- [X] Probar título vacío, ID inexistente y CSV inválido; confirmar mensajes claros y que no se corrompa el estado activo.
- [X] Probar las opciones guardar, salir sin guardar y cancelar al salir con cambios pendientes.
- [X] Ejecutar `python -m py_compile main.py` tras completar la implementación.

## Fuera de alcance

- Editar tareas existentes.
- Historial de quién creó o eliminó tareas.
- Sincronización o bloqueo para escrituras simultáneas de varios operarios.
- Dependencias externas o cambios en `pyproject.toml`.

## Interfaz web local

- [X] Servir la interfaz web desde `127.0.0.1` usando el servidor HTTP de la biblioteca estándar.
- [X] Añadir operaciones web para listar, crear, eliminar por ID, guardar y cargar usando las funciones existentes.
- [X] Mantener la interfaz de consola mediante `python main.py --cli`.
- [X] Mostrar posición informativa e ID estable, y avisar antes de descartar cambios sin guardar en el navegador.
- [X] Verificar la entrega de la página y las operaciones principales de la API con un CSV temporal.
- [ ] Revisar visualmente y probar las interacciones en un navegador.
