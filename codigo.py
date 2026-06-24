import datetime

class GymLog:
    def __init__(self):
        self.current_people = {}
        self.history = []

    def check_in(self, person_id, name):
        if person_id in self.current_people:
            return f"{name} (ID: {person_id}) ya está dentro."
        entry = {
            "person_id": person_id,
            "name": name,
            "action": "entrada",
            "timestamp": datetime.datetime.now(),
        }
        self.current_people[person_id] = entry
        self.history.append(entry)
        return f"Entrada registrada para {name} (ID: {person_id})."

    def check_out(self, person_id):
        if person_id not in self.current_people:
            return f"No se encontró a la persona con ID {person_id} dentro del gym."
        current = self.current_people.pop(person_id)
        exit_record = {
            "person_id": person_id,
            "name": current["name"],
            "action": "salida",
            "timestamp": datetime.datetime.now(),
        }
        self.history.append(exit_record)
        return f"Salida registrada para {exit_record['name']} (ID: {person_id})."

    def get_current(self):
        return list(self.current_people.values())

    def get_history(self):
        return list(self.history)

    def summary(self):
        lines = [f"Registros actuales: {len(self.current_people)}"]
        for record in self.current_people.values():
            lines.append(f"- {record['name']} (ID: {record['person_id']}) ingresó a las {record['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append(f"Historial total: {len(self.history)}")
        return "\n".join(lines)


def run_console():
    log = GymLog()
    while True:
        print("\nGym Registro de Entradas y Salidas")
        print("1. Registrar entrada")
        print("2. Registrar salida")
        print("3. Ver personas dentro")
        print("4. Ver historial")
        print("5. Salir")
        option = input("Seleccione una opción: ").strip()

        if option == "1":
            person_id = input("ID de la persona: ").strip()
            name = input("Nombre: ").strip()
            print(log.check_in(person_id, name))
        elif option == "2":
            person_id = input("ID de la persona: ").strip()
            print(log.check_out(person_id))
        elif option == "3":
            current = log.get_current()
            if not current:
                print("No hay personas dentro del gym.")
            else:
                for record in current:
                    print(f"{record['name']} (ID: {record['person_id']}) ingresó a las {record['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}")
        elif option == "4":
            for record in log.get_history():
                print(f"{record['timestamp'].strftime('%Y-%m-%d %H:%M:%S')} - {record['name']} (ID: {record['person_id']}) - {record['action']}")
        elif option == "5":
            print("Saliendo...")
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    run_console()
