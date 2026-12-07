# Plan de implementación

## Objetivo

Implementar una herramienta local con interfaz web y acceso por consola para gestionar tareas pendientes de logística, según `BRIEFING.md`.

## Decisiones de diseño

- Mantener las tareas en memoria durante la ejecución, cada una con `id` entero y `title`.
- Asignar IDs secuenciales desde 1. Cada alta consume el siguiente ID disponible; borrar tareas no cambia ni reutiliza IDs.
- Mostrar posición actual, ID estable y título. La posición es informativa; `delete_task(number_to_delete)` busca por ID, no por posición.
- Persistir en `todos.csv` usando solo la biblioteca estándar. La primera fila será `NEXT_ID,<siguiente_id>` y las siguientes tendrán `<id>,<titulo>`, sin encabezado. El módulo `csv` gestionará comas y comillas en los títulos.
- Cargar automáticamente al inicio si existe `todos.csv`. Una carga válida reemplaza la lista y el contador. Una carga inválida informa del error y no sustituye el estado activo.
- Guardar solo mediante la opción explícita Guardar o al elegir Guardar en el aviso de salida. Si hay cambios pendientes, Salir ofrecerá guardar, salir sin guardar o cancelar.
- No añadir dependencias externas, edición de tareas, base de datos ni mecanismos de concurrencia.
- Servir la interfaz desde Python estándar en `127.0.0.1`; conservar la consola mediante `--cli`.

## Fases

### 1. Estado y operaciones de tareas

Definir el estado en memoria para la lista, el siguiente ID y la condición de cambios sin guardar. Implementar alta con validación de título, listado con posición e ID, y eliminación por ID.

### 2. Persistencia CSV

Implementar guardado y carga con `csv`. Validar la fila `NEXT_ID`, los IDs, la estructura de cada fila y los títulos antes de reemplazar el estado. Mantener el estado actual si la carga falla y limpiar el indicador de cambios solo después de guardar o cargar correctamente.

### 3. Menú y ciclo de vida de consola

Añadir el menú repetible para agregar, listar, eliminar, guardar, cargar y salir. Cargar al iniciar si el archivo existe. Gestionar entradas inválidas y el aviso de salida con las opciones acordadas.

### 4. Interfaz web local

Servir `index.html` y una API local para las mismas operaciones, mostrando la posición y el ID estable. Avisar antes de cerrar o descartar una lista con cambios sin guardar.

### 5. Verificación

Ejecutar comprobaciones enfocadas para ambas interfaces, altas repetidas, eliminación por ID, persistencia y errores de entrada/archivo. No se requieren cambios de dependencias.

## Archivos previstos

- `main.py`: funciones requeridas, estado en memoria y bucle de la CLI.
- `index.html`: interfaz web y llamadas a la API local.
- `todos.csv`: archivo de datos creado o actualizado en el directorio de ejecución; no se versiona como código fuente.
- `plan.md` e `implementation-tasks.md`: documentos de planificación y seguimiento.
- `pyproject.toml`: sin cambios previstos; el proyecto no necesita dependencias adicionales.

## Criterio de finalización

La implementación estará completa cuando se cumplan los criterios de aceptación de `BRIEFING.md`, incluyendo que los IDs sobrevivan a guardar/cargar y que el siguiente ID no se reutilice aunque se hayan borrado todas las tareas.
