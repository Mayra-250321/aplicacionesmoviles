class Paciente:
    def __init__(self, expediente, nombre, edad, motivo, prioridad):
        self.expediente = expediente
        self.nombre = nombre
        self.edad = edad
        self.motivo = motivo
        self.prioridad = prioridad
        self.cama = None
        self.estado = "En urgencias"

    def __str__(self):
        cama = self.cama if self.cama is not None else "Sin asignar"
        return (f"Expediente: {self.expediente} | Nombre: {self.nombre} | "
                f"Edad: {self.edad} | Motivo: {self.motivo} | "
                f"Prioridad: {self.prioridad} | Cama: {cama} | Estado: {self.estado}")


class Medico:
    def __init__(self, clave, nombre, especialidad):
        self.clave = clave
        self.nombre = nombre
        self.especialidad = especialidad

    def __str__(self):
        return f"{self.clave} - Dr(a). {self.nombre} ({self.especialidad})"
