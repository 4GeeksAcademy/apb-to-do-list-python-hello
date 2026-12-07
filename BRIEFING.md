# Briefing: gestor de tareas para logística

## Contexto

En una pequeña empresa de logística, los coordinadores registran tareas pendientes en chats y notas dispersas. Parte de esa información se pierde. Se necesita una herramienta ligera que permita gestionar esas tareas desde la línea de comandos.

## Objetivo

Crear una herramienta ligera con interfaz web local y acceso por consola para mantener una lista de tareas pendientes en memoria y guardarla o cargarla desde `todos.csv`.

## Alcance funcional

- Agregar una tarea a partir de su título.
- Mostrar todas las tareas pendientes en orden, indicando su posición actual y su ID estable. La posición es solo informativa; para eliminar se utiliza el ID.
- Eliminar una tarea indicando su número de tarea (ID único y estable).
- Guardar la lista activa en `todos.csv`.
- Cargar las tareas de `todos.csv` en la lista activa.
- Permitir repetir operaciones, incluida la creación de varias tareas, durante una misma ejecución.
- Ofrecer una interfaz web accesible solo desde el equipo local, sin quitar la interfaz de consola.

La edición de una tarea existente queda fuera del alcance. Para cambiar un título, se elimina la tarea y se agrega otra.

## Funciones requeridas

- `add_one_task(title)`: agrega el título a la lista activa.
- `print_list()`: muestra las tareas con posiciones numéricas claras.
- `delete_task(number_to_delete)`: elimina la tarea cuyo ID coincide con el número indicado; no interpreta el número como posición actual.
- `save_todos()`: persiste la lista activa en `todos.csv`.
- `load_todos()`: carga las tareas de `todos.csv` en la lista activa.

## Interacción por terminal

Al iniciar normalmente, la aplicación carga automáticamente `todos.csv` si existe y presenta una interfaz web local ligada a `127.0.0.1`. La interfaz de consola sigue disponible mediante `python main.py --cli`; su menú permanece disponible hasta que el usuario elige salir y ofrece agregar, listar, eliminar, guardar, cargar y salir. En ambas interfaces se pueden repetir operaciones y registrar varias tareas durante una misma ejecución.

Guardar y cargar son opciones explícitas del menú. Agregar o eliminar modifica la lista en memoria; los cambios se escriben en el archivo cuando se elige guardar.

Cada tarea tiene un ID entero único que se conserva al guardar y cargar. `print_list()` muestra la posición actual, el ID y el título. La posición comienza en 1 y sirve para leer la lista; no identifica la tarea y puede cambiar al eliminar elementos. La eliminación se realiza por ID para que el usuario no actúe sobre otra tarea si cambia el orden. Aunque el nombre del parámetro requerido sea `number_to_delete`, su valor es el ID estable, no la posición. Un ID inexistente debe informarse sin modificar la lista.

Al salir, si hubo cambios desde el último guardado, la aplicación avisa al usuario y permite guardar, salir sin guardar o cancelar la salida.

## Persistencia y restricciones técnicas

- Usar únicamente la biblioteca estándar de Python para la CLI y la entrada/salida de archivos.
- Usar el módulo `csv` para leer y escribir el archivo.
- Usar el módulo `csv` con una primera fila `NEXT_ID,<siguiente_id>` y una fila por tarea con el formato `<id>,<titulo>`; no hay encabezado.
- Guardar el próximo ID disponible aunque no haya tareas.
- Asignar IDs enteros secuenciales que no cambian durante la vida de la tarea y no se reutilizan después de eliminarla.
- Persistir el próximo ID incluso cuando no quedan tareas, para que siga avanzando después de reiniciar.
- Usar `todos.csv` en el directorio desde el que se ejecuta la aplicación.
- Si el archivo no existe al iniciar, comenzar con una lista vacía y el ID disponible inicial.
- Una carga correcta reemplaza la lista activa y el próximo ID disponible por los valores del archivo.
- Si se solicita cargar un archivo inexistente o inválido, informar al usuario y conservar la lista activa.
- Rechazar títulos vacíos o compuestos solo por espacios.

## Fuera de alcance

- Editar tareas existentes.
- Fechas límite, prioridades, asignaciones o estados adicionales.
- Acceso desde otros equipos o por Internet.
- Base de datos o servicios externos.
- Dependencias de terceros.

Los IDs proporcionan una referencia estable, pero no constituyen un historial de quién realizó cada operación. Si varios operarios escriben simultáneamente en un mismo `todos.csv`, pueden producirse sobrescrituras; resolver la concurrencia requiere un mecanismo adicional y queda fuera de este alcance.

## Criterios de aceptación

- `add_one_task(title)` agrega correctamente nuevas tareas a la lista activa.
- `print_list()` muestra las tareas en orden con posiciones que el usuario puede referenciar.
- Cada tarea recibe un ID único que se mantiene después de guardar y cargar.
- `print_list()` muestra posición, ID y título para cada tarea.
- `delete_task(number_to_delete)` elimina la tarea con ese ID, aunque su posición haya cambiado.
- `save_todos()` guarda las tareas actuales en `todos.csv` con un formato reutilizable.
- `load_todos()` reconstruye correctamente las tareas desde `todos.csv`.
- El ID disponible después de guardar y cargar sigue siendo mayor que cualquier ID asignado anteriormente, incluso si se eliminaron todas las tareas.
- El flujo de CLI permite crear, listar, eliminar, guardar y cargar de forma consistente.
- Se pueden agregar múltiples tareas durante una misma ejecución.
- La aplicación carga al iniciar y avisa antes de salir si hay cambios sin guardar.
- Los títulos vacíos y los IDs inexistentes se rechazan con un mensaje claro y sin alterar la lista.
- La edición de tareas no está incluida.