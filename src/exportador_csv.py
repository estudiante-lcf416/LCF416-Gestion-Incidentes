class ExportadorCSV:
    CAMPOS = ("folio", "tipo", "gravedad", "estado")

    def construir_filas(self, incidentes):
        filas = []

        for incidente in incidentes:
            if isinstance(incidente, IncidenteMalware):
                tipo = "Malware"
            elif isinstance(incidente, IncidenteAcceso):
                tipo = "Acceso"
            else:
                tipo = "General"

            filas.append({
                "folio": str(incidente.id),
                "tipo": tipo,
                "gravedad": incidente.gravedad,
                "estado": incidente.estado
            })

        return filas

    def exportar(self, incidentes, destino):
        import csv
        from pathlib import Path

        destino = Path(destino)

        with destino.open("w", encoding="utf-8-sig", newline="") as archivo:
            escritor = csv.DictWriter(
                archivo,
                fieldnames=self.CAMPOS
            )
            escritor.writeheader()
            escritor.writerows(self.construir_filas(incidentes))

        return destino


from modelos.incidente_malware import IncidenteMalware
from modelos.incidente_acceso import IncidenteAcceso