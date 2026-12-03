class GestorIncidentes:
    def __init__(self):
        self.incidentes = []

    def agregar(self, incidente):
        """Agrega un incidente al gestor y evita folios duplicados."""
        for existente in self.incidentes:
           if existente.id == incidente.id:
             raise ValueError("Ya existe un incidente con ese ID.")

        self.incidentes.append(incidente)
        print("Incidente agregado correctamente.")
        return True

    def listar(self):
        return self.incidentes.copy()

    def generar_reportes(self):
        for incidente in self.incidentes:
            print(incidente.generar_reporte())

    def contar_por_gravedad(self):
        gravedades = ["Critica", "Alta", "Media", "Baja"]

        for gravedad in gravedades:
            cantidad = 0

            for incidente in self.incidentes:
                if incidente.gravedad == gravedad:
                    cantidad += 1

            print(f"{gravedad}: {cantidad}")

    def quitar(self, id):
        for incidente in self.incidentes:
            if incidente.id == id:
                self.incidentes.remove(incidente)
                print("Incidente eliminado del gestor.")
                return incidente

        print("No se encontró el incidente.")
        return None

    def cerrar_incidente(self, incidente, notificador):
        incidente.cerrar()
        notificador.enviar(incidente)

    def reabrir_incidente(self, incidente):
        incidente.reabrir()
        print("Incidente reabierto correctamente.")

    def pendientes_priorizados(self):
        """Devuelve los incidentes abiertos ordenados por gravedad."""
        prioridad = {
            "Critica": 0,
            "Alta": 1,
            "Media": 2,
            "Baja": 3
        }

        abiertos = [
            incidente
            for incidente in self.incidentes
            if incidente.estado == "Abierto"
        ]

        return sorted(
            abiertos,
            key=lambda incidente: prioridad[incidente.gravedad]
        )