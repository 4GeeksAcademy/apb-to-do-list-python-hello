import contextlib
import csv
import io
import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlsplit


TODO_FILE = Path("todos.csv")
WEB_FILE = Path(__file__).with_name("index.html")
todos = []
next_id = 1
has_unsaved_changes = False


def add_one_task(title):
	global next_id, has_unsaved_changes

	if not isinstance(title, str) or not title.strip():
		print("El título no puede estar vacío.")
		return False

	todos.append({"id": next_id, "title": title.strip()})
	print(f"Tarea añadida con ID {next_id}.")
	next_id += 1
	has_unsaved_changes = True
	return True


def print_list():
	if not todos:
		print("No hay tareas pendientes.")
		return

	print("Tareas pendientes:")
	for position, task in enumerate(todos, start=1):
		print(f"{position}. [ID {task['id']}] {task['title']}")


def delete_task(number_to_delete):
	global has_unsaved_changes

	try:
		task_id = int(number_to_delete)
	except (TypeError, ValueError):
		print("El ID debe ser un número entero.")
		return False

	for index, task in enumerate(todos):
		if task["id"] == task_id:
			deleted_task = todos.pop(index)
			print(f"Tarea {task_id} eliminada: {deleted_task['title']}")
			has_unsaved_changes = True
			return True

	print(f"No existe ninguna tarea con el ID {task_id}.")
	return False


def save_todos():
	global has_unsaved_changes

	try:
		with TODO_FILE.open("w", newline="", encoding="utf-8") as csv_file:
			writer = csv.writer(csv_file)
			writer.writerow(["NEXT_ID", next_id])
			for task in todos:
				writer.writerow([task["id"], task["title"]])
	except (OSError, csv.Error) as error:
		print(f"No se pudieron guardar las tareas: {error}")
		return False

	has_unsaved_changes = False
	print(f"Tareas guardadas en {TODO_FILE}.")
	return True


def load_todos():
	global todos, next_id, has_unsaved_changes

	try:
		with TODO_FILE.open("r", newline="", encoding="utf-8") as csv_file:
			rows = list(csv.reader(csv_file))
	except (OSError, csv.Error, UnicodeError) as error:
		print(f"No se pudieron cargar las tareas: {error}")
		return False

	if not rows or len(rows[0]) != 2 or rows[0][0] != "NEXT_ID":
		print("El archivo de tareas tiene un formato inválido.")
		return False

	try:
		loaded_next_id = int(rows[0][1])
	except ValueError:
		print("El siguiente ID del archivo no es válido.")
		return False

	if loaded_next_id < 1:
		print("El siguiente ID del archivo debe ser positivo.")
		return False

	loaded_todos = []
	seen_ids = set()
	for row in rows[1:]:
		if len(row) != 2:
			print("El archivo de tareas tiene una fila inválida.")
			return False

		try:
			task_id = int(row[0])
		except ValueError:
			print("El archivo contiene un ID que no es válido.")
			return False

		title = row[1]
		if task_id < 1 or task_id in seen_ids or not title.strip():
			print("El archivo contiene un ID duplicado o una tarea inválida.")
			return False

		seen_ids.add(task_id)
		loaded_todos.append({"id": task_id, "title": title})

	if seen_ids and loaded_next_id <= max(seen_ids):
		print("El siguiente ID debe ser mayor que todos los IDs guardados.")
		return False

	todos = loaded_todos
	next_id = loaded_next_id
	has_unsaved_changes = False
	print(f"Se cargaron {len(todos)} tareas desde {TODO_FILE}.")
	return True


def _confirm_exit():
	while has_unsaved_changes:
		choice = input(
			"Hay cambios sin guardar: [g]uardar, [s]alir sin guardar o [c]ancelar: "
		).strip().lower()

		if choice == "g":
			if save_todos():
				return True
		elif choice == "s":
			print("Saliendo sin guardar los cambios.")
			return True
		elif choice == "c":
			return False
		else:
			print("Opción no válida.")

	return True


def main():
	if TODO_FILE.exists():
		load_todos()

	while True:
		print("\nGestor de tareas")
		print("1. Añadir tarea")
		print("2. Mostrar tareas")
		print("3. Eliminar tarea por ID")
		print("4. Guardar tareas")
		print("5. Cargar tareas")
		print("6. Salir")

		try:
			choice = input("Elige una opción: ").strip()

			if choice == "1":
				add_one_task(input("Título de la tarea: "))
			elif choice == "2":
				print_list()
			elif choice == "3":
				delete_task(input("ID de la tarea que quieres eliminar: "))
			elif choice == "4":
				save_todos()
			elif choice == "5":
				load_todos()
			elif choice == "6":
				if _confirm_exit():
					break
			else:
				print("Opción no válida.")
		except EOFError:
			print()
			if has_unsaved_changes:
				print("Entrada finalizada; hay cambios sin guardar.")
			break


class TodoRequestHandler(BaseHTTPRequestHandler):
	def _send_json(self, status, payload):
		body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
		self.send_response(status)
		self.send_header("Content-Type", "application/json; charset=utf-8")
		self.send_header("Content-Length", str(len(body)))
		self.send_header("Cache-Control", "no-store")
		self.end_headers()
		self.wfile.write(body)

	def _state(self):
		return {
			"todos": todos,
			"nextId": next_id,
			"dirty": has_unsaved_changes,
		}

	def _read_json(self):
		try:
			content_length = int(self.headers.get("Content-Length", "0"))
			if content_length <= 0 or content_length > 65536:
				return None
			return json.loads(self.rfile.read(content_length).decode("utf-8"))
		except (ValueError, UnicodeError, json.JSONDecodeError):
			return None

	def do_GET(self):
		path = urlsplit(self.path).path
		if path == "/api/todos":
			self._send_json(200, self._state())
			return

		if path != "/":
			self._send_json(404, {"error": "No encontrado."})
			return

		try:
			body = WEB_FILE.read_bytes()
		except OSError:
			self._send_json(500, {"error": "No se pudo cargar la interfaz web."})
			return

		self.send_response(200)
		self.send_header("Content-Type", "text/html; charset=utf-8")
		self.send_header("Content-Length", str(len(body)))
		self.send_header("Cache-Control", "no-store")
		self.end_headers()
		self.wfile.write(body)

	def do_POST(self):
		path = urlsplit(self.path).path
		if path == "/api/todos":
			data = self._read_json()
			if not isinstance(data, dict) or not isinstance(data.get("title"), str):
				self._send_json(400, {"error": "Envía un título válido."})
				return

			with contextlib.redirect_stdout(io.StringIO()):
				added = add_one_task(data["title"])
			if not added:
				self._send_json(400, {"error": "El título no puede estar vacío."})
				return

			self._send_json(201, self._state())
			return

		if path == "/api/save":
			with contextlib.redirect_stdout(io.StringIO()):
				saved = save_todos()
			if not saved:
				self._send_json(500, {"error": "No se pudieron guardar las tareas."})
				return
			self._send_json(200, self._state())
			return

		if path == "/api/load":
			with contextlib.redirect_stdout(io.StringIO()) as output:
				loaded = load_todos()
			if not loaded:
				self._send_json(400, {"error": output.getvalue().strip()})
				return
			self._send_json(200, self._state())
			return

		self._send_json(404, {"error": "No encontrado."})

	def do_DELETE(self):
		path = urlsplit(self.path).path
		prefix = "/api/todos/"
		if not path.startswith(prefix):
			self._send_json(404, {"error": "No encontrado."})
			return

		try:
			task_id = int(path[len(prefix):])
		except ValueError:
			self._send_json(400, {"error": "El ID debe ser un número entero."})
			return

		with contextlib.redirect_stdout(io.StringIO()) as output:
			deleted = delete_task(task_id)
		if not deleted:
			self._send_json(404, {"error": output.getvalue().strip()})
			return

		self._send_json(200, self._state())

	def log_message(self, format_string, *args):
		print(f"[web] {self.address_string()} - {format_string % args}")


def run_web():
	if TODO_FILE.exists():
		load_todos()

	server = None
	for port in range(8000, 8011):
		try:
			server = HTTPServer(("127.0.0.1", port), TodoRequestHandler)
			break
		except OSError:
			continue

	if server is None:
		print("No se encontró un puerto libre entre 8000 y 8010.")
		return

	print(f"Gestor de tareas disponible en http://127.0.0.1:{server.server_port}")
	print("Pulsa Ctrl+C para detener el servidor.")
	try:
		server.serve_forever()
	except KeyboardInterrupt:
		print("\nServidor detenido.")
	finally:
		server.server_close()


if __name__ == "__main__":
	if "--cli" in sys.argv[1:]:
		main()
	else:
		run_web()