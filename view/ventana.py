
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QFormLayout, QLineEdit, QPushButton, QTableWidget,
    QTableWidgetItem, QLabel, QHeaderView, QGroupBox,
    QMessageBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor


# Colores para cada nivel de riesgo
COLORES_RIESGO = {
    "Normal"  : "#2ecc71",   # verde
    "Alerta"  : "#f39c12",   # naranja
    "Crítico" : "#e74c3c",   # rojo
}


class VentanaPrincipal(QMainWindow):
    """Ventana principal de BioMonitor."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("BioMonitor – Signos Vitales")
        self.setMinimumSize(900, 600)
        self._construir_ui()

    def _construir_ui(self):
        """Construye y organiza todos los widgets de la ventana."""
        widget_central = QWidget()
        self.setCentralWidget(widget_central)
        layout_principal = QHBoxLayout(widget_central)

        # Panel izquierdo: formulario + tabla
        panel_izquierdo = QVBoxLayout()
        panel_izquierdo.addWidget(self._crear_formulario())
        panel_izquierdo.addWidget(self._crear_tabla())

        # Panel derecho: detalles del paciente
        panel_derecho = self._crear_panel_detalles()

        layout_principal.addLayout(panel_izquierdo, stretch=2)
        layout_principal.addWidget(panel_derecho, stretch=1)

    # ------------------------------------------------------------------

    def _crear_formulario(self):
        grupo = QGroupBox("Registro de Paciente")
        layout = QFormLayout()

        self.campo_nombre      = QLineEdit()
        self.campo_id          = QLineEdit()
        self.campo_edad        = QLineEdit()
        self.campo_bpm         = QLineEdit()
        self.campo_spo2        = QLineEdit()
        self.campo_temperatura = QLineEdit()

        self.campo_nombre.setPlaceholderText("Ej: Juan Pérez")
        self.campo_id.setPlaceholderText("Ej: 1001")
        self.campo_edad.setPlaceholderText("Ej: 45")
        self.campo_bpm.setPlaceholderText("Ej: 72")
        self.campo_spo2.setPlaceholderText("Ej: 98")
        self.campo_temperatura.setPlaceholderText("Ej: 36.5")

        layout.addRow("Nombre:",       self.campo_nombre)
        layout.addRow("ID:",           self.campo_id)
        layout.addRow("Edad:",         self.campo_edad)
        layout.addRow("BPM:",          self.campo_bpm)
        layout.addRow("SpO2 (%):",     self.campo_spo2)
        layout.addRow("Temperatura:",  self.campo_temperatura)

        # Botones
        fila_botones = QHBoxLayout()
        self.boton_agregar  = QPushButton("Agregar Paciente")
        self.boton_limpiar  = QPushButton("Limpiar")
        self.boton_exportar = QPushButton("Exportar Reporte PDF")

        self.boton_agregar.setStyleSheet("background-color: #2980b9; color: white; padding: 6px;")
        self.boton_limpiar.setStyleSheet("background-color: #7f8c8d; color: white; padding: 6px;")
        self.boton_exportar.setStyleSheet("background-color: #8e44ad; color: white; padding: 6px;")

        fila_botones.addWidget(self.boton_agregar)
        fila_botones.addWidget(self.boton_limpiar)
        fila_botones.addWidget(self.boton_exportar)
        layout.addRow(fila_botones)

        grupo.setLayout(layout)
        return grupo

    # ------------------------------------------------------------------

    def _crear_tabla(self):
        grupo = QGroupBox("Pacientes Registrados")
        layout = QVBoxLayout()

        self.tabla = QTableWidget()
        self.tabla.setColumnCount(7)
        self.tabla.setHorizontalHeaderLabels([
            "ID", "Nombre", "Edad", "BPM", "SpO2 (%)", "Temp (°C)", "Riesgo"
        ])
        self.tabla.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.tabla.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        layout.addWidget(self.tabla)
        grupo.setLayout(layout)
        return grupo

    # ------------------------------------------------------------------

    def _crear_panel_detalles(self):
        grupo = QGroupBox("Detalles del Paciente")
        layout = QVBoxLayout()

        self.etiqueta_nombre      = QLabel("Nombre: —")
        self.etiqueta_id          = QLabel("ID: —")
        self.etiqueta_edad        = QLabel("Edad: —")
        self.etiqueta_bpm         = QLabel("BPM: —")
        self.etiqueta_spo2        = QLabel("SpO2: —")
        self.etiqueta_temperatura = QLabel("Temperatura: —")
        self.etiqueta_riesgo      = QLabel("Estado: —")

        self.etiqueta_riesgo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.etiqueta_riesgo.setStyleSheet("font-size: 16px; font-weight: bold; padding: 10px;")

        for etiqueta in [
            self.etiqueta_nombre, self.etiqueta_id, self.etiqueta_edad,
            self.etiqueta_bpm, self.etiqueta_spo2, self.etiqueta_temperatura
        ]:
            etiqueta.setStyleSheet("font-size: 13px; padding: 3px;")
            layout.addWidget(etiqueta)

        layout.addSpacing(20)
        layout.addWidget(self.etiqueta_riesgo)
        layout.addStretch()

        grupo.setLayout(layout)
        return grupo

    # ------------------------------------------------------------------

    def agregar_fila_tabla(self, datos):
        """Agrega una fila con los datos del paciente a la tabla."""
        fila = self.tabla.rowCount()
        self.tabla.insertRow(fila)
        for col, valor in enumerate(datos):
            item = QTableWidgetItem(str(valor))
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            # Colorear celda de riesgo
            if col == 6:
                color = COLORES_RIESGO.get(str(valor), "#ffffff")
                item.setBackground(QColor(color))
                item.setForeground(QColor("white"))
            self.tabla.setItem(fila, col, item)

    def actualizar_panel_detalles(self, paciente):
        """Actualiza el panel derecho con los datos del paciente seleccionado."""
        riesgo = paciente.calcular_riesgo()
        color  = COLORES_RIESGO.get(riesgo, "#ffffff")

        self.etiqueta_nombre.setText(f"Nombre: {paciente.get_nombre()}")
        self.etiqueta_id.setText(f"ID: {paciente.get_id()}")
        self.etiqueta_edad.setText(f"Edad: {paciente.get_edad()} años")
        self.etiqueta_bpm.setText(f"BPM: {paciente.get_bpm()}")
        self.etiqueta_spo2.setText(f"SpO2: {paciente.get_spo2()}%")
        self.etiqueta_temperatura.setText(f"Temperatura: {paciente.get_temperatura()}°C")
        self.etiqueta_riesgo.setText(f"Estado: {riesgo}")
        self.etiqueta_riesgo.setStyleSheet(
            f"font-size: 16px; font-weight: bold; padding: 10px;"
            f"background-color: {color}; color: white; border-radius: 6px;"
        )

    def limpiar_formulario(self):
        """Borra todos los campos del formulario."""
        self.campo_nombre.clear()
        self.campo_id.clear()
        self.campo_edad.clear()
        self.campo_bpm.clear()
        self.campo_spo2.clear()
        self.campo_temperatura.clear()

    def mostrar_error(self, mensaje):
        """Muestra una ventana de error al usuario."""
        QMessageBox.critical(self, "Error", mensaje)

    def mostrar_mensaje(self, mensaje):
        """Muestra una ventana de información al usuario."""
        QMessageBox.information(self, "BioMonitor", mensaje)

