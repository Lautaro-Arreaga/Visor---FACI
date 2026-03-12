import sys
import gspread
from datetime import datetime
from PyQt6.QtWidgets import QApplication, QMessageBox
from login import LoginWindow
from ventana_espera import VentanaEspera

# --- Configuración ---
SPREADSHEET_ID = '1yYi6w0Jmr7qYQQ4Yqwf3mPExbwT0tDBqM6ykCDJLwsU' 
NOMBRE_PESTANA_CREDENCIALES = 'Credenciales'
NOMBRE_PESTANA_REGISTRO = 'Registro'

class Controladora:
    def __init__(self):
        self.login = LoginWindow()
        # Opcional: Cambia el texto de la etiqueta en tiempo real para que sea más claro
        self.login.label_correo.setText("Correo o Usuario:") 
        self.login.btn_login.clicked.connect(self.verificar_acceso)
        self.login.show()

    def verificar_acceso(self):
        # Esta variable ahora representa tanto el correo como el usuario
        credencial_ingresada = self.login.input_correo.text().strip()
        pass_ingresada = self.login.input_pass.text().strip()

        if not credencial_ingresada or not pass_ingresada:
            QMessageBox.warning(self.login, "Atención", "Por favor, llena todos los campos.")
            return

        try:
            gc = gspread.service_account(filename='credenciales.json')
            documento = gc.open_by_key(SPREADSHEET_ID)
            hoja_credenciales = documento.worksheet(NOMBRE_PESTANA_CREDENCIALES)
            
            registros = hoja_credenciales.get_all_records(value_render_option='UNFORMATTED_VALUE')

            usuario_encontrado = False
            datos_usuario = {}

            # --- NUEVA LÓGICA DE BÚSQUEDA ---
            for fila in registros:
                correo_sheet = str(fila.get('correo', '')).strip()
                usuario_sheet = str(fila.get('usuario', '')).strip()
                pass_sheet = str(fila.get('contraseña', '')).strip()

                # Si el texto ingresado es igual al correo O al usuario, y la clave coincide:
                if (credencial_ingresada == correo_sheet or credencial_ingresada == usuario_sheet) and pass_ingresada == pass_sheet:
                    usuario_encontrado = True
                    datos_usuario = fila
                    break

            if usuario_encontrado:
                # OJO: Ajustado al nuevo nombre de la columna en tu Excel
                tiempo_str = str(datos_usuario.get('tiempo_espera', '0')).strip()
                minutos_espera = int(tiempo_str) if tiempo_str.isdigit() else 0

                ahora = datetime.now()
                fecha_actual = ahora.strftime("%d/%m/%Y")
                hora_actual = ahora.strftime("%H:%M:%S")

                # Lógica dinámica de registro (se asegura de no fallar)
                try:
                    hoja_registro = documento.worksheet(NOMBRE_PESTANA_REGISTRO)
                    encabezados_registro = hoja_registro.row_values(1)
                    
                    datos_a_guardar = {
                        'nombres': str(datos_usuario.get('nombres', '')),
                        'ci': str(datos_usuario.get('ci', '')),
                        'celular': str(datos_usuario.get('celular', '')),
                        'correo': str(datos_usuario.get('correo', '')),
                        'usuario': str(datos_usuario.get('usuario', '')), # Agregado a la lista de captura
                        'rol': str(datos_usuario.get('rol', '')),         # Agregado a la lista de captura
                        'fecha_acceso': fecha_actual,
                        'hora_acceso': hora_actual
                    }
                    
                    nueva_fila_registro = []
                    for columna in encabezados_registro:
                        nombre_columna_limpio = str(columna).strip()
                        dato = datos_a_guardar.get(nombre_columna_limpio, "")
                        nueva_fila_registro.append(dato)
                    
                    hoja_registro.append_row(nueva_fila_registro)
                    print("✅ Registro guardado con éxito.")
                except Exception as e_reg:
                    print(f"⚠️ Error al guardar registro: {e_reg}")

                nombre_usuario = str(datos_usuario.get('nombres', 'Usuario'))
                
                # Instanciamos la ventana de espera con sus 2 parámetros obligatorios
                self.ventana_p = VentanaEspera(nombre_usuario, minutos_espera)
                self.ventana_p.show()
                self.login.close()
            else:
                QMessageBox.warning(self.login, "Denegado", "Credenciales incorrectas.")

        except Exception as e:
            QMessageBox.critical(self.login, "Error", f"Hubo un problema:\n{e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    manager = Controladora()
    sys.exit(app.exec())