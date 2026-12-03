Gestión de Incidentes de Ciberseguridad

Objetivo

Aplicación académica desarrollada en Python para gestionar incidentes de ciberseguridad mediante programación orientada a objetos.

Requisitos

* Python 3 instalado.
* No requiere instalar librerías externas para ejecutar las pruebas.

Funcionalidades

* Agregar incidentes.
* Evitar folios duplicados.
* Listar incidentes.
* Generar reportes.
* Contar incidentes por gravedad.
* Cerrar y reabrir incidentes.
* Priorizar incidentes abiertos.
* Exportar reportes a CSV.

Instrucciones de ejecución

Abrir PowerShell en la carpeta clase12_Entrega.

Para ejecutar las pruebas automatizadas:

python -m unittest discover -s tests -p "test_*.py" -v

Estructura del proyecto

* 03_codigo/: código fuente y reportes CSV.
* tests/: pruebas automatizadas.
* README.md: documentación del proyecto.
* CHANGELOG.md: registro de cambios.

Datos utilizados

Los incidentes y registros incluidos son ficticios y se utilizan únicamente con fines académicos.

Versión

0.13