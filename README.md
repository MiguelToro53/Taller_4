# Taller_4

# BioMonitor – Gestión de Signos Vitales

**Informática 2: Unidad 4 – Programación de Interfaces y Arquitectura MVC**  
Universidad de Antioquia – Facultad de Ingeniería

**Integrantes:**
- Miguel Angel Toro
- Stefania Concha Caceres

---

## Descripción

Aplicación de escritorio para registrar pacientes y monitorear sus signos vitales (BPM, SpO2, Temperatura). Genera alertas visuales automáticas según el nivel de riesgo y permite exportar un reporte en PDF.

---

## Instalación y ejecución

```bash
# Clonar el repositorio
git clone https://github.com/MiguelToro53/Seguimiento3.git
cd Seguimiento3

# Crear y activar entorno virtual
python3 -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar
python3 main.py
```

---

## Estructura del proyecto

```
proyecto/
├── main.py                  ← punto de entrada
├── model/
│   └── paciente.py          ← clase Paciente, lógica biomédica
├── view/
│   └── ventana.py           ← interfaz gráfica (PyQt6)
├── controller/
│   └── controlador.py       ← conecta vista y modelo, valida datos
├── requirements.txt
└── README.md
```

---

## Arquitectura MVC

| Capa | Archivo | Responsabilidad |
|---|---|---|
| Modelo | `model/paciente.py` | Datos del paciente y cálculo de riesgo |
| Vista | `view/ventana.py` | Construcción de la interfaz gráfica |
| Controlador | `controller/controlador.py` | Eventos, validaciones y exportación |

---

## Niveles de riesgo

| Estado | Color | Condición |
|---|---|---|
| Normal | Verde | Todos los signos dentro de rangos saludables |
| Alerta | Naranja | SpO2 < 95% o BPM < 50 o BPM > 120 o Temp > 38°C o Temp < 36°C |
| Crítico | Rojo | SpO2 < 90% o BPM < 40 o BPM > 150 o Temp > 39.5°C o Temp < 35°C |

---

## Cómo modificar la interfaz

Toda la interfaz está en `view/ventana.py`. Algunos cambios podrian ser:

### Cambiar el tamaño de la ventana
```python
# línea: self.setMinimumSize(900, 600)
self.setMinimumSize(1200, 700)   # más grande
```

### Cambiar colores de los botones
```python
# Buscar el botón que quieres modificar y cambiar el color en setStyleSheet
self.boton_agregar.setStyleSheet("background-color: #27ae60; color: white; padding: 6px;")
```

### Cambiar colores de los niveles de riesgo
```python
# Al inicio de ventana.py
COLORES_RIESGO = {
    "Normal"  : "#27ae60",   # cambiar por cualquier color hex
    "Alerta"  : "#e67e22",
    "Crítico" : "#c0392b",
}
```

### Agregar un nuevo campo al formulario
1. Declarar el campo en `_crear_formulario()`:
```python
self.campo_nuevo = QLineEdit()
layout.addRow("Nuevo campo:", self.campo_nuevo)
```
2. Leerlo en `controlador.py` dentro de `_agregar_paciente()`.
3. Agregarlo como atributo en `model/paciente.py`.

### Cambiar el tamaño del texto
```python
# Dentro de cualquier setStyleSheet
etiqueta.setStyleSheet("font-size: 16px;")
```

---

## Funcionalidad extra: Exportar reporte PDF

Al hacer clic en **Exportar Reporte PDF**, se genera un archivo `.pdf` en la carpeta del proyecto con todos los pacientes registrados. El nombre incluye la fecha y hora de generación.

Ejemplo: `reporte_biomonitor_20250601_143022.pdf`