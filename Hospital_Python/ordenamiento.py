from estructuras import ListaDoble


def burbuja_expediente(lista):
    """Ordena una copia enlazada por número de expediente."""
    copia = lista.ordenar_copia()
    if copia.cabeza is None:
        return copia
    cambio = True
    while cambio:
        cambio = False
        actual = copia.cabeza
        while actual.siguiente is not None:
            if actual.dato.expediente > actual.siguiente.dato.expediente:
                actual.dato, actual.siguiente.dato = actual.siguiente.dato, actual.dato
                cambio = True
            actual = actual.siguiente
    return copia


def insercion_prioridad(lista):
    """Ordena una copia enlazada por prioridad ascendente (1 es más urgente)."""
    resultado = ListaDoble()
    actual = lista.cabeza
    while actual is not None:
        paciente = actual.dato
        nuevo = ListaDoble()
        insertado = False
        recorrido = resultado.cabeza
        while recorrido is not None:
            if not insertado and paciente.prioridad < recorrido.dato.prioridad:
                nuevo.insertar_final(paciente)
                insertado = True
            nuevo.insertar_final(recorrido.dato)
            recorrido = recorrido.siguiente
        if not insertado:
            nuevo.insertar_final(paciente)
        resultado = nuevo
        actual = actual.siguiente
    return resultado
