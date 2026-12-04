from modelos.incidente import Incidente
from modelos.incidente_malware import IncidenteMalware
from modelos.incidente_acceso import IncidenteAcceso
from servicios.gestor_incidentes import GestorIncidentes
from exportador_csv import ExportadorCSV


gestor = GestorIncidentes()
exportador = ExportadorCSV()


def registrar_incidente():
    print("\n--- REGISTRAR INCIDENTE ---")

    folio = input("Folio: ").strip()

    if not folio:
        print("Error: el folio no puede estar vacío.")
        return

    descripcion = input("Descripción: ").strip()

    if not descripcion:
        print("Error: la descripción no puede estar vacía.")
        return

    print("\nTipo de incidente:")
    print("1. General")
    print("2. Malware")
    print("3. Acceso")

    tipo = input("Selecciona el tipo: ").strip()

    print("\nGravedad:")
    print("1. Baja")
    print("2. Media")
    print("3. Alta")
    print("4. Critica")

    opciones = {
        "1": "Baja",
        "2": "Media",
        "3": "Alta",
        "4": "Critica"
    }

    gravedad = opciones.get(input("Selecciona la gravedad: ").strip())

    if gravedad is None:
        print("Error: gravedad no válida.")
        return

    try:
        if tipo == "1":
            incidente = Incidente(folio, descripcion, gravedad)

        elif tipo == "2":
            familia = input("Familia del malware: ").strip()
            if not familia:
                print("Error: debes indicar la familia del malware.")
                return
            incidente = IncidenteMalware(
                folio, descripcion, gravedad, familia
            )

        elif tipo == "3":
            usuario = input("Usuario afectado: ").strip()
            intentos = int(input("Intentos detectados: "))
            incidente = IncidenteAcceso(
                folio, descripcion, gravedad, usuario, intentos
            )

        else:
            print("Error: tipo no válido.")
            return

        gestor.agregar(incidente)

    except ValueError as error:
        print("Error:", error)


def listar_incidentes():
    print("\n--- LISTA DE INCIDENTES ---")

    incidentes = gestor.listar()

    if not incidentes:
        print("No hay incidentes registrados.")
        return

    gestor.generar_reportes()


def cambiar_estado():
    print("\n--- CAMBIAR ESTADO ---")

    folio = input("Escribe el folio del incidente: ").strip()

    incidente = next(
        (i for i in gestor.listar() if str(i.id) == folio),
        None
    )

    if incidente is None:
        print("No se encontró el incidente.")
        return

    print("1. Cerrar incidente")
    print("2. Reabrir incidente")

    opcion = input("Selecciona una opción: ").strip()

    if opcion == "1":
        incidente.cerrar()
        print("Incidente cerrado correctamente.")

    elif opcion == "2":
        gestor.reabrir_incidente(incidente)

    else:
        print("Opción no válida.")


def mostrar_pendientes():
    print("\n--- INCIDENTES PENDIENTES PRIORIZADOS ---")

    pendientes = gestor.pendientes_priorizados()

    if not pendientes:
        print("No hay incidentes pendientes.")
        return

    for incidente in pendientes:
        print(incidente.generar_reporte())


def exportar_pendientes():
    print("\n--- EXPORTAR INCIDENTES PENDIENTES ---")

    pendientes = gestor.pendientes_priorizados()

    destino = "reporte_pendientes.csv"
    exportador.exportar(pendientes, destino)

    print("Archivo CSV generado:", destino)


def menu():
    while True:
        print("\n===== GESTIÓN DE INCIDENTES DE CIBERSEGURIDAD =====")
        print("1. Registrar incidente")
        print("2. Listar incidentes")
        print("3. Cerrar o reabrir incidente")
        print("4. Consultar pendientes priorizados")
        print("5. Exportar pendientes a CSV")
        print("6. Salir")

        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            registrar_incidente()
        elif opcion == "2":
            listar_incidentes()
        elif opcion == "3":
            cambiar_estado()
        elif opcion == "4":
            mostrar_pendientes()
        elif opcion == "5":
            exportar_pendientes()
        elif opcion == "6":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    menu()