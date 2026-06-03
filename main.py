"""
Punto de entrada del sistema BioMonitor.

Integrantes:
    - Miguel Angel Toro
    - Stefania Concha Caceres
"""

import sys
from PyQt6.QtWidgets import QApplication
from view.ventana import VentanaPrincipal
from controller.controlador import Controlador


def main():
    app        = QApplication(sys.argv)
    ventana    = VentanaPrincipal()
    controlador = Controlador(ventana)
    ventana.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()