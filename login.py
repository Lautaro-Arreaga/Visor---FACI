from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Inicio de Sesión - UTEG")
        self.setFixedSize(400, 300)
        
        layout = QVBoxLayout()
        
        self.label_correo = QLabel("Correo o :")
        self.input_correo = QLineEdit()
        
        self.label_pass = QLabel("Contraseña:")
        self.input_pass = QLineEdit()
        self.input_pass.setEchoMode(QLineEdit.EchoMode.Password)
        
        self.btn_login = QPushButton("Ingresar")
        
        layout.addWidget(self.label_correo)
        layout.addWidget(self.input_correo)
        layout.addWidget(self.label_pass)
        layout.addWidget(self.input_pass)
        layout.addWidget(self.btn_login)
        
        self.setLayout(layout)