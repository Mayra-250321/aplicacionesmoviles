from nodos import NodoSimple, NodoDoble


class MatrizCamas:
    # La matriz es la única estructura que utiliza listas de Python.
    def __init__(self, pisos, habitaciones):
        self.pisos = pisos
        self.habitaciones = habitaciones
        self.celdas = [[None for _ in range(habitaciones)] for _ in range(pisos)]

    def asignar_cama(self, paciente):
        for piso in range(self.pisos):
            for habitacion in range(self.habitaciones):
                if self.celdas[piso][habitacion] is None:
                    self.celdas[piso][habitacion] = paciente
                    paciente.cama = f"Piso {piso + 1}, cama {habitacion + 1}"
                    paciente.estado = "Hospitalizado"
                    return True
        return False

    def liberar_cama(self, paciente):
        for piso in range(self.pisos):
            for habitacion in range(self.habitaciones):
                if self.celdas[piso][habitacion] is paciente:
                    self.celdas[piso][habitacion] = None
                    paciente.cama = None
                    return True
        return False

    def mostrar(self):
        print("\\n--- MATRIZ DE CAMAS ---")
        for piso in range(self.pisos):
            print(f"Piso {piso + 1}: ", end="")
            for habitacion in range(self.habitaciones):
                paciente = self.celdas[piso][habitacion]
                if paciente is None:
                    print(f"[Cama {habitacion + 1}: Libre] ", end="")
                else:
                    print(f"[Cama {habitacion + 1}: {paciente.nombre}] ", end="")
            print()


class ListaSimple:
    def __init__(self):
        self.cabeza = None

    def insertar_final(self, dato):
        nuevo = NodoSimple(dato)
        if self.cabeza is None:
            self.cabeza = nuevo
            return
        actual = self.cabeza
        while actual.siguiente is not None:
            actual = actual.siguiente
        actual.siguiente = nuevo

    def buscar(self, expediente):
        actual = self.cabeza
        while actual is not None:
            if actual.dato.expediente == expediente:
                return actual.dato
            actual = actual.siguiente
        return None

    def mostrar(self):
        print("\\n--- HISTORIAL DE ALTAS ---")
        actual = self.cabeza
        if actual is None:
            print("No hay altas registradas.")
            return
        while actual is not None:
            print(actual.dato)
            actual = actual.siguiente


class ListaDoble:
    def __init__(self):
        self.cabeza = None
        self.cola = None

    def insertar_final(self, dato):
        nuevo = NodoDoble(dato)
        if self.cabeza is None:
            self.cabeza = nuevo
            self.cola = nuevo
        else:
            nuevo.anterior = self.cola
            self.cola.siguiente = nuevo
            self.cola = nuevo

    def buscar(self, expediente):
        actual = self.cabeza
        while actual is not None:
            if actual.dato.expediente == expediente:
                return actual
            actual = actual.siguiente
        return None

    def eliminar(self, expediente):
        nodo = self.buscar(expediente)
        if nodo is None:
            return None
        if nodo.anterior is not None:
            nodo.anterior.siguiente = nodo.siguiente
        else:
            self.cabeza = nodo.siguiente
        if nodo.siguiente is not None:
            nodo.siguiente.anterior = nodo.anterior
        else:
            self.cola = nodo.anterior
        nodo.siguiente = None
        nodo.anterior = None
        return nodo.dato

    def mostrar_adelante(self):
        print("\\n--- PACIENTES HOSPITALIZADOS (INICIO A FIN) ---")
        actual = self.cabeza
        if actual is None:
            print("No hay pacientes hospitalizados.")
            return
        while actual is not None:
            print(actual.dato)
            actual = actual.siguiente

    def mostrar_atras(self):
        print("\\n--- PACIENTES HOSPITALIZADOS (FIN A INICIO) ---")
        actual = self.cola
        if actual is None:
            print("No hay pacientes hospitalizados.")
            return
        while actual is not None:
            print(actual.dato)
            actual = actual.anterior

    def ordenar_copia(self):
        # Copia enlazada para ordenar sin listas dinámicas de Python.
        copia = ListaDoble()
        actual = self.cabeza
        while actual is not None:
            copia.insertar_final(actual.dato)
            actual = actual.siguiente
        return copia


class ListaCircular:
    def __init__(self):
        self.ultimo = None
        self.actual = None

    def insertar(self, dato):
        nuevo = NodoSimple(dato)
        if self.ultimo is None:
            self.ultimo = nuevo
            nuevo.siguiente = nuevo
            self.actual = nuevo
        else:
            nuevo.siguiente = self.ultimo.siguiente
            self.ultimo.siguiente = nuevo
            self.ultimo = nuevo

    def siguiente_turno(self):
        if self.actual is None:
            return None
        medico = self.actual.dato
        self.actual = self.actual.siguiente
        return medico

    def mostrar(self):
        print("\\n--- PERSONAL MÉDICO (TURNO CIRCULAR) ---")
        if self.ultimo is None:
            print("No hay médicos registrados.")
            return
        primero = self.ultimo.siguiente
        actual = primero
        while True:
            marca = " <- turno actual" if actual is self.actual else ""
            print(str(actual.dato) + marca)
            actual = actual.siguiente
            if actual is primero:
                break


class Cola:
    def __init__(self):
        self.frente = None
        self.final = None

    def is_empty(self):
        return self.frente is None

    def enqueue(self, dato):
        nuevo = NodoSimple(dato)
        if self.is_empty():
            self.frente = nuevo
            self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo

    def dequeue(self):
        if self.is_empty():
            return None
        dato = self.frente.dato
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        return dato

    def peek(self):
        return None if self.is_empty() else self.frente.dato

    def mostrar(self):
        print("\\n--- COLA DE URGENCIAS ---")
        actual = self.frente
        if actual is None:
            print("La cola está vacía.")
            return
        while actual is not None:
            print(actual.dato)
            actual = actual.siguiente


class Pila:
    def __init__(self):
        self.tope = None

    def is_empty(self):
        return self.tope is None

    def push(self, dato):
        nuevo = NodoSimple(dato)
        nuevo.siguiente = self.tope
        self.tope = nuevo

    def pop(self):
        if self.is_empty():
            return None
        dato = self.tope.dato
        self.tope = self.tope.siguiente
        return dato

    def peek(self):
        return None if self.is_empty() else self.tope.dato

    def mostrar(self):
        print("\\n--- INSUMOS QUIRÚRGICOS (DEL ÚLTIMO AL PRIMERO) ---")
        actual = self.tope
        if actual is None:
            print("No hay insumos registrados.")
            return
        while actual is not None:
            print(actual.dato)
            actual = actual.siguiente
