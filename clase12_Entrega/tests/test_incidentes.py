import sys
import unittest
import csv
from tempfile import TemporaryDirectory
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "03_codigo"))
from exportador_csv import ExportadorCSV

from incidente import Incidente
from gestor_incidentes import GestorIncidentes


class TestIncidentes(unittest.TestCase):

    def test_gravedad_invalida(self):
        with self.assertRaises(ValueError):
            Incidente(999, "Prueba de gravedad", "Urgente")

    def test_folio_duplicado(self):
        gestor = GestorIncidentes()
        gestor.agregar(Incidente(101, "Primer incidente", "Alta"))

        with self.assertRaises(ValueError):
            gestor.agregar(Incidente(101, "Incidente duplicado", "Baja"))

    def test_priorizacion_con_empate(self):
        gestor = GestorIncidentes()
        gestor.agregar(Incidente(101, "Primer incidente", "Alta"))
        gestor.agregar(Incidente(102, "Segundo incidente", "Alta"))
        gestor.agregar(Incidente(103, "Tercer incidente", "Alta"))

        resultado = gestor.pendientes_priorizados()

        self.assertEqual([incidente.id for incidente in resultado], [101, 102, 103])

    def test_filtrado_no_incluye_incidente_cerrado(self):
        gestor = GestorIncidentes()

        primero = Incidente(201, "Primer incidente", "Alta")
        cerrado = Incidente(202, "Incidente cerrado", "Critica")
        tercero = Incidente(203, "Tercer incidente", "Media")

        cerrado.cerrar()

        gestor.agregar(primero)
        gestor.agregar(cerrado)
        gestor.agregar(tercero)

        resultado = gestor.pendientes_priorizados()

        self.assertEqual(
            [incidente.id for incidente in resultado],
            [201, 203]
        )

    def test_filtrado_no_incluye_cerrado_entre_abiertos(self):
        gestor = GestorIncidentes()

        primero = Incidente(301, "Incidente abierto", "Baja")
        cerrado = Incidente(302, "Incidente cerrado", "Alta")
        segundo = Incidente(303, "Otro incidente abierto", "Media")

        cerrado.cerrar()

        gestor.agregar(primero)
        gestor.agregar(cerrado)
        gestor.agregar(segundo)

        resultado = gestor.pendientes_priorizados()
        folios = [incidente.id for incidente in resultado]

        self.assertNotIn(302, folios)
        self.assertEqual(len(resultado), 2)

    def test_listar_devuelve_copia_y_conserva_orden(self):
    	gestor = GestorIncidentes()
    	primero = Incidente(401, "Primer incidente", "Alta")
    	segundo = Incidente(402, "Segundo incidente", "Baja")

    	gestor.agregar(primero)
    	gestor.agregar(segundo)

    	antes = [incidente.id for incidente in gestor.incidentes]
    	copia = gestor.listar()
    	copia.pop()

    	despues = [incidente.id for incidente in gestor.incidentes]

    	self.assertEqual(antes, [401, 402])
    	self.assertEqual(despues, [401, 402])
    	self.assertIsNot(copia, gestor.incidentes)


    def test_exportacion_csv_con_dos_incidentes(self):
        incidentes = [
            Incidente(501, "Phishing", "Alta"),
            Incidente(502, "Malware", "Media")
        ]

        exportador = ExportadorCSV()

        with TemporaryDirectory() as carpeta:
            destino = Path(carpeta) / "reporte.csv"
            exportador.exportar(incidentes, destino)

            with destino.open(
                "r", encoding="utf-8-sig", newline=""
            ) as archivo:
                lector = csv.DictReader(archivo)
                filas = list(lector)
                encabezados = lector.fieldnames

        self.assertEqual(
            encabezados,
            ["folio", "tipo", "gravedad", "estado"]
        )
        self.assertEqual(len(filas), 2)
        self.assertEqual(filas[0]["folio"], "501")
        self.assertEqual(filas[0]["tipo"], "Phishing")
        self.assertEqual(filas[1]["folio"], "502")
        self.assertEqual(filas[1]["tipo"], "Malware")

    def test_exportacion_csv_lista_vacia(self):
        with TemporaryDirectory() as carpeta:
            destino = Path(carpeta) / "reporte_vacio.csv"

            ExportadorCSV().exportar([], destino)

            self.assertTrue(destino.exists())

            with destino.open(
                encoding="utf-8-sig", newline=""
            ) as archivo:
                lector = csv.DictReader(archivo)
                filas = list(lector)

            self.assertEqual(
                lector.fieldnames,
                ["folio", "tipo", "gravedad", "estado"]
            )
            self.assertEqual(filas, [])

if __name__ == "__main__":
    unittest.main()