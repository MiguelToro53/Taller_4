from model.paciente import Paciente
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from datetime import datetime


class Controlador:

    def __init__(self, vista):
        self.vista     = vista
        self.pacientes = []
        self._conectar_eventos()


    # Conexión de eventos

    def _conectar_eventos(self):

        self.vista.boton_agregar.clicked.connect(self._agregar_paciente)
        self.vista.boton_limpiar.clicked.connect(self.vista.limpiar_formulario)
        self.vista.boton_exportar.clicked.connect(self._exportar_pdf)
        self.vista.tabla.cellClicked.connect(self._seleccionar_paciente)


    # Agregar paciente


    def _agregar_paciente(self):

        try:
            nombre      = self.vista.campo_nombre.text().strip()
            id_paciente = self.vista.campo_id.text().strip()
            edad        = int(self.vista.campo_edad.text().strip())
            bpm         = int(self.vista.campo_bpm.text().strip())
            spo2        = float(self.vista.campo_spo2.text().strip())
            temperatura = float(self.vista.campo_temperatura.text().strip())

            # Validaciones básicas
            if not nombre or not id_paciente:
                self.vista.mostrar_error("El nombre y el ID son obligatorios.")
                return

            if edad <= 0 or edad > 120:
                self.vista.mostrar_error("Ingrese una edad válida (1-120).")
                return

            if bpm <= 0 or bpm > 300:
                self.vista.mostrar_error("Ingrese un BPM válido (1-300).")
                return

            if spo2 < 0 or spo2 > 100:
                self.vista.mostrar_error("SpO2 debe estar entre 0 y 100.")
                return

            if temperatura < 30 or temperatura > 45:
                self.vista.mostrar_error("Temperatura debe estar entre 30 y 45°C.")
                return

            # Crear paciente y agregarlo
            paciente = Paciente(nombre, id_paciente, edad, bpm, spo2, temperatura)
            self.pacientes.append(paciente)
            self.vista.agregar_fila_tabla(paciente.to_lista())
            self.vista.limpiar_formulario()

        except ValueError:
            self.vista.mostrar_error(
                "Edad y BPM deben ser números enteros.\n"
                "SpO2 y Temperatura deben ser números decimales."
            )


    # Seleccionar paciente en la tabla


    def _seleccionar_paciente(self, fila, _columna):
        """Actualiza el panel de detalles con el paciente seleccionado."""
        try:
            paciente = self.pacientes[fila]
            self.vista.actualizar_panel_detalles(paciente)
        except IndexError:
            self.vista.mostrar_error("No se pudo cargar el paciente seleccionado.")


    # Exportar reporte PDF 

    def _exportar_pdf(self):

        if not self.pacientes:
            self.vista.mostrar_error("No hay pacientes registrados para exportar.")
            return

        try:
            timestamp    = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_arch  = f"reporte_biomonitor_{timestamp}.pdf"
            pagina       = canvas.Canvas(nombre_arch, pagesize=letter)
            ancho, alto  = letter

            # Encabezado
            pagina.setFont("Helvetica-Bold", 18)
            pagina.drawString(50, alto - 50, "BioMonitor – Reporte de Pacientes")

            pagina.setFont("Helvetica", 11)
            pagina.drawString(50, alto - 75,
                              f"Generado el: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")

            # Línea separadora
            pagina.line(50, alto - 85, ancho - 50, alto - 85)

            # Encabezados de columnas
            y = alto - 110
            pagina.setFont("Helvetica-Bold", 10)
            columnas = ["ID", "Nombre", "Edad", "BPM", "SpO2(%)", "Temp(°C)", "Estado"]
            posiciones = [50, 110, 240, 290, 340, 400, 460]

            for pos, col in zip(posiciones, columnas):
                pagina.drawString(pos, y, col)

            pagina.line(50, y - 5, ancho - 50, y - 5)
            y -= 20

            # Datos de cada paciente
            pagina.setFont("Helvetica", 10)
            for paciente in self.pacientes:
                datos = paciente.to_lista()
                for pos, dato in zip(posiciones, datos):
                    pagina.drawString(pos, y, str(dato))
                y -= 18

                # Nueva página si se acaba el espacio
                if y < 80:
                    pagina.showPage()
                    y = alto - 50
                    pagina.setFont("Helvetica", 10)

            pagina.save()
            self.vista.mostrar_mensaje(f"Reporte exportado exitosamente:\n{nombre_arch}")

        except Exception as e:
            self.vista.mostrar_error(f"Error al exportar el PDF:\n{str(e)}")

