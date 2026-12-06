from modelos import Paciente, Medico
from estructuras import MatrizCamas, ListaSimple, ListaDoble, ListaCircular, Cola, Pila
from ordenamiento import burbuja_expediente, insercion_prioridad


class Hospital:
    def __init__(self):
        self.camas = MatrizCamas(3, 4)
        self.urgencias = Cola()
        self.hospitalizados = ListaDoble()
        self.medicos = ListaCircular()
        self.insumos = Pila()
        self.altas = ListaSimple()
        self.cargar_datos()

    def cargar_datos(self):
        # Diez registros de prueba precargados.
        datos = (
            (1008, "Ana López", 34, "Dolor abdominal", 2),
            (1003, "Carlos Pérez", 52, "Dificultad respiratoria", 1),
            (1010, "María García", 21, "Fractura", 2),
            (1001, "José Hernández", 67, "Dolor torácico", 1),
            (1006, "Lucía Martínez", 29, "Fiebre alta", 3),
            (1005, "Pedro Sánchez", 45, "Herida", 3),
            (1009, "Elena Cruz", 38, "Deshidratación", 2),
            (1002, "Miguel Torres", 73, "Caída", 2),
            (1007, "Sofía Ramírez", 19, "Alergia", 3),
            (1004, "Jorge Díaz", 60, "Presión alta", 1)
        )
        for dato in datos:
            self.urgencias.enqueue(Paciente(*dato))

        self.medicos.insertar(Medico("M01", "Laura Gómez", "Urgencias"))
        self.medicos.insertar(Medico("M02", "Andrés Ruiz", "Cirugía"))
        self.medicos.insertar(Medico("M03", "Patricia León", "Medicina interna"))

        self.insumos.push("Gasas")
        self.insumos.push("Guantes")
        self.insumos.push("Material de curación")

    def registrar_paciente(self):
        try:
            expediente = int(input("Número de expediente: "))
            if self.buscar_paciente(expediente) is not None:
                print("Ese expediente ya existe.")
                return
            nombre = input("Nombre: ").strip()
            edad = int(input("Edad: "))
            motivo = input("Motivo de atención: ").strip()
            prioridad = int(input("Prioridad (1=alta, 2=media, 3=baja): "))
            if not nombre or not motivo or edad < 0 or prioridad not in (1, 2, 3):
                print("Datos no válidos.")
                return
            paciente = Paciente(expediente, nombre, edad, motivo, prioridad)
            self.urgencias.enqueue(paciente)
            print("Paciente registrado y agregado a urgencias.")
        except ValueError:
            print("Error: captura números válidos en expediente, edad y prioridad.")

    def buscar_paciente(self, expediente):
        paciente = self.hospitalizados.buscar(expediente)
        if paciente is not None:
            return paciente.dato
        paciente = self.altas.buscar(expediente)
        if paciente is not None:
            return paciente
        actual = self.urgencias.frente
        while actual is not None:
            if actual.dato.expediente == expediente:
                return actual.dato
            actual = actual.siguiente
        return None

    def atender_urgencias(self):
        paciente = self.urgencias.dequeue()
        if paciente is None:
            print("No hay pacientes en urgencias.")
            return
        print("Paciente llamado:", paciente.nombre)
        if self.camas.asignar_cama(paciente):
            self.hospitalizados.insertar_final(paciente)
            print("Se asignó cama y se agregó a hospitalizados.")
        else:
            paciente.estado = "Pendiente de cama"
            self.urgencias.enqueue(paciente)
            print("No hay camas disponibles. El paciente volvió a la cola.")

    def dar_alta(self):
        try:
            expediente = int(input("Expediente del paciente que recibirá alta: "))
            paciente = self.hospitalizados.eliminar(expediente)
            if paciente is None:
                print("No se encontró en la lista de hospitalizados.")
                return
            self.camas.liberar_cama(paciente)
            paciente.estado = "Alta médica"
            self.altas.insertar_final(paciente)
            print("Alta registrada y cama liberada.")
        except ValueError:
            print("El expediente debe ser numérico.")

    def mostrar_reportes(self):
        self.camas.mostrar()
        self.urgencias.mostrar()
        self.hospitalizados.mostrar_adelante()
        self.altas.mostrar()

    def menu(self):
        while True:
            print("\\n========== HOSPITAL REGIONAL ==========")
            print("1. Registrar paciente")
            print("2. Mostrar cola de urgencias")
            print("3. Atender siguiente paciente y asignar cama")
            print("4. Mostrar matriz de camas")
            print("5. Mostrar hospitalizados hacia adelante")
            print("6. Mostrar hospitalizados hacia atrás")
            print("7. Cambiar al siguiente médico de turno")
            print("8. Mostrar personal médico")
            print("9. Agregar insumo quirúrgico")
            print("10. Retirar último insumo")
            print("11. Mostrar insumos")
            print("12. Dar alta a paciente")
            print("13. Mostrar historial de altas")
            print("14. Ordenar hospitalizados por expediente (burbuja)")
            print("15. Ordenar hospitalizados por prioridad (inserción)")
            print("16. Mostrar todos los reportes")
            print("0. Salir")
            opcion = input("Selecciona una opción: ").strip()

            if opcion == "1":
                self.registrar_paciente()
            elif opcion == "2":
                self.urgencias.mostrar()
            elif opcion == "3":
                self.atender_urgencias()
            elif opcion == "4":
                self.camas.mostrar()
            elif opcion == "5":
                self.hospitalizados.mostrar_adelante()
            elif opcion == "6":
                self.hospitalizados.mostrar_atras()
            elif opcion == "7":
                medico = self.medicos.siguiente_turno()
                print("Siguiente médico:", medico if medico else "No hay médicos.")
            elif opcion == "8":
                self.medicos.mostrar()
            elif opcion == "9":
                insumo = input("Nombre del insumo: ").strip()
                if insumo:
                    self.insumos.push(insumo)
                    print("Insumo agregado.")
                else:
                    print("El nombre no puede quedar vacío.")
            elif opcion == "10":
                insumo = self.insumos.pop()
                print("Insumo retirado:", insumo if insumo else "La pila está vacía.")
            elif opcion == "11":
                self.insumos.mostrar()
            elif opcion == "12":
                self.dar_alta()
            elif opcion == "13":
                self.altas.mostrar()
            elif opcion == "14":
                ordenada = burbuja_expediente(self.hospitalizados)
                print("\\n--- ORDEN POR EXPEDIENTE ---")
                actual = ordenada.cabeza
                if actual is None:
                    print("No hay pacientes hospitalizados.")
                while actual is not None:
                    print(actual.dato)
                    actual = actual.siguiente
            elif opcion == "15":
                ordenada = insercion_prioridad(self.hospitalizados)
                print("\\n--- ORDEN POR PRIORIDAD ---")
                actual = ordenada.cabeza
                if actual is None:
                    print("No hay pacientes hospitalizados.")
                while actual is not None:
                    print(actual.dato)
                    actual = actual.siguiente
            elif opcion == "16":
                self.mostrar_reportes()
            elif opcion == "0":
                print("Sistema finalizado.")
                break
            else:
                print("Opción no válida. Intenta nuevamente.")


if __name__ == "__main__":
    Hospital().menu()
