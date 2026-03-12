from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QMessageBox
from PyQt6.QtCore import Qt, QTimer

class VentanaEspera(QWidget):
    def __init__(self, nombre_usuario, minutos_sesion):
        super().__init__()
        self.setWindowTitle("Panel de Usuario - UTEG")
        self.setFixedSize(400, 250)
        
        # Validamos que los minutos siempre sean un número
        try:
            minutos_sesion = int(minutos_sesion)
        except ValueError:
            minutos_sesion = 0

        self.segundos_restantes = minutos_sesion * 60
        
        layout = QVBoxLayout()
        
        self.label_bienvenida = QLabel(f"Bienvenido/a\n{nombre_usuario}")
        self.label_bienvenida.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_bienvenida.setStyleSheet("font-size: 18px; font-weight: bold;")
        
        self.label_info = QLabel("Tiempo de sesión restante:")
        self.label_info.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.label_reloj = QLabel(self.obtener_formato_tiempo())
        self.label_reloj.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_reloj.setStyleSheet("font-size: 32px; color: #c0392b; font-weight: bold;")
        
        self.btn_salir = QPushButton("✖ Cerrar Sesión")
        self.btn_salir.setStyleSheet("background-color: #e74c3c; color: white; font-weight: bold; padding: 8px;")
        self.btn_salir.clicked.connect(self.cerrar_manualmente)
        
        layout.addWidget(self.label_bienvenida)
        layout.addSpacing(10)
        layout.addWidget(self.label_info)
        layout.addWidget(self.label_reloj)
        layout.addSpacing(15)
        layout.addWidget(self.btn_salir)
        
        self.setLayout(layout)

        # Configuramos el timer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.actualizar_cronometro)
        
        if self.segundos_restantes > 0:
            self.timer.start(1000)
        else:
            self.label_reloj.setText("00:00")
            # Mostrar un mensaje si el usuario tiene asignado 0 minutos de espera
            QMessageBox.warning(self, "Atención", "No tienes tiempo de sesión asignado.")

    def obtener_formato_tiempo(self):
        mins = self.segundos_restantes // 60
        segs = self.segundos_restantes % 60
        return f"{mins:02d}:{segs:02d}"

    def actualizar_cronometro(self):
        if self.segundos_restantes > 0:
            self.segundos_restantes -= 1
            self.label_reloj.setText(self.obtener_formato_tiempo())
        else:
            self.timer.stop()
            QMessageBox.warning(self, "Tiempo agotado", "Tu tiempo de sesión ha finalizado. El sistema se cerrará.")
            self.close()

    def cerrar_manualmente(self):
        self.timer.stop()
        self.close()