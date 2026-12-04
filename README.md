Gestión de Incidentes de Ciberseguridad

Descripción

Aplicación académica desarrollada en Python para registrar, consultar y administrar incidentes de ciberseguridad mediante programación orientada a objetos.

Funcionalidades

* Registrar incidentes generales, de tipo Malware y de tipo Acceso.
* Validar que el folio no esté vacío y evitar folios duplicados.
* Validar la gravedad de los incidentes.
* Mostrar reportes mediante polimorfismo.
* Cerrar y reabrir incidentes.
* Consultar incidentes pendientes ordenados por gravedad.
* Exportar los incidentes pendientes a un archivo CSV.

Tecnologías utilizadas

* Python 3
* Programación orientada a objetos
* Módulos de la biblioteca estándar de Python
* CSV
* unittest

Estructura del proyecto

* src/main.py: menú principal de la aplicación.
* src/modelos/: clases de incidentes y usuarios.
* src/servicios/: gestión de incidentes y notificaciones.
* src/exportador_csv.py: exportación de reportes CSV.
* src/pruebas/: pruebas automatizadas.

Ejecución del programa

Desde la carpeta principal del proyecto, ejecutar:

$env:PYTHONPATH="src"
python src/main.py

Opciones del menú

1. Registrar incidente.
2. Listar incidentes.
3. Cerrar o reabrir incidente.
4. Consultar pendientes priorizados.
5. Exportar pendientes a CSV.
6. Salir.

Ejecución de las pruebas

Desde la carpeta principal, ejecutar:

$env:PYTHONPATH="src"
python -m unittest discover -s src/pruebas -v

El proyecto cuenta actualmente con 19 pruebas automatizadas, todas aprobadas.

Archivo CSV

La opción de exportación genera el archivo reporte_pendientes.csv con los campos:

* folio
* tipo
* gravedad
* estado

Objetivo académico

Aplicar los conceptos de programación orientada a objetos, incluyendo clases, herencia, polimorfismo, asociación, validaciones, manejo de estados, organización del código y pruebas automatizadas.