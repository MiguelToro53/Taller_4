"""
Integrantes:
    - Miguel Angel Toro
    - Stefania Concha Caceres
"""


class Paciente:

    def __init__(self, nombre, id_paciente, edad, bpm, spo2, temperatura):
        self._nombre      = nombre
        self._id          = id_paciente
        self._edad        = edad
        self._bpm         = bpm
        self._spo2        = spo2
        self._temperatura = temperatura

#------------------------------------------------------------------

    def get_nombre(self):
        return self._nombre

    def get_id(self):
        return self._id

    def get_edad(self):
        return self._edad

    def get_bpm(self):
        return self._bpm

    def get_spo2(self):
        return self._spo2

    def get_temperatura(self):
        return self._temperatura

#------------------------------------------------------------------

    def set_nombre(self, valor):
        self._nombre = valor

    def set_id(self, valor):
        self._id = valor

    def set_edad(self, valor):
        self._edad = valor

    def set_bpm(self, valor):
        self._bpm = valor

    def set_spo2(self, valor):
        self._spo2 = valor

    def set_temperatura(self, valor):
        self._temperatura = valor

#------------------------------------------------------------------

    def calcular_riesgo(self):
        """Calcula el nivel de riesgo del paciente según sus signos vitales."""

        # Condicion crítica
        if (self._spo2 < 90 or
                self._bpm < 40 or self._bpm > 150 or
                self._temperatura > 39.5 or self._temperatura < 35):
            return "Crítico"

        # Condicion de alerta
        if (self._spo2 < 95 or
                self._bpm < 50 or self._bpm > 120 or
                self._temperatura > 38 or self._temperatura < 36):
            return "Alerta"

        return "Normal"

    def to_lista(self):
        """Retorna los datos del paciente como lista para mostrar en tabla."""
        return [
            self._id,
            self._nombre,
            self._edad,
            self._bpm,
            self._spo2,
            self._temperatura,
            self.calcular_riesgo()
        ]
