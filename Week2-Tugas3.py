# Aplikasi Form Login
# Nama  : Baiq Mutia Dewi Edelweis
# NIM   : F1D02310107
# Kelas : PemVis-D

import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QLineEdit, QCheckBox, QVBoxLayout, 
    QHBoxLayout, QMessageBox, QFrame
)
from PySide6.QtCore import Qt

class FormBiodata (QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()
    
    def setup_ui(self):
        self.setWindowTitle("Form Login Mahasiswa")
        self.setMinimumSize(350, 430)
        self.resize(350, 430)
        
        self.setStyleSheet("""
            QWidget {
                background-color: #f0f2f5;
            }
        """)
        
        main_layout = QVBoxLayout()
        
        judul = QLabel("LOGIN")
        judul.setAlignment(Qt.AlignmentFlag.AlignCenter)
        judul.setStyleSheet("""
        font-size: 18px;
        font-weight: bold;
        padding: 15px;
        background: #9b59b6;
        color: white;
        border-radius: 5px;
        """)
        
        form_container = QFrame()
        form_container.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 2px;
                padding: 3px;
                border-radius: 10px;
            }
            
            QLineEdit {
                padding: 5px 10px;
                border: 1px solid #e0e0e0;
                border-radius: 10px;
                font-size: 14px;
                background-color: white;
                margin-top: 5px;
                margin-bottom: 5px;
            }
            
            QLineEdit:focus {
                border: 1px solid #27ae60;
                outline: none;
            }
            
            QLineEdit:hover {
                border: 1px solid #27ae60;
                background: #e8f5e9;
            }
            
            QCheckBox {
                font-size: 13px;
                color: black;
                margin-top: 5px;
                margin-bottom: 5px;
                background: white;
                padding: 3px;
            }
            
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
            }
            
            QLabel {
                font-size: 13px;
                color: black;
                padding: 3px;
            }
        """)
        
        form_layout = QVBoxLayout()
        form_layout.setSpacing(5)
        
        form_layout.addWidget(judul)
        label_username = QLabel("Username:")
        form_layout.addWidget(label_username)
        self.input_username = QLineEdit()
        self.input_username.setPlaceholderText("Masukkan username")
        form_layout.addWidget(self.input_username)
        
        label_password = QLabel("Password:")
        form_layout.addWidget(label_password)
        self.input_password = QLineEdit()
        self.input_password.setPlaceholderText("Masukkan password")
        self.input_password.setEchoMode(QLineEdit.EchoMode.Password)  # Password tersembunyi
        form_layout.addWidget(self.input_password)
        
        self.check_tampil_password = QCheckBox("Tampilkan Password")
        self.check_tampil_password.stateChanged.connect(self.toggle_password)
        form_layout.addWidget(self.check_tampil_password)
        
        btn_layout = QHBoxLayout()
        
        self.btn_login = QPushButton("Login")
        self.btn_login.setStyleSheet("""
        padding: 10px;
        background: #27ae60;
        color: white;
        border: none;
        border-radius: 5px;
        font-size: 11pt;
        margin-top: 20px;
        margin-bottom: 10px;
        """)
        self.btn_login.clicked.connect(self.login)
        
        self.btn_reset = QPushButton("Reset")
        self.btn_reset.setStyleSheet("""
        padding: 10px;
        background: #95a5a6;
        color: white;
        border: none;
        border-radius: 5px;
        font-size: 11pt;
        margin-top: 20px;
        margin-bottom: 10px;
        """)
        self.btn_reset.clicked.connect(self.reset)
        
        btn_layout.addWidget(self.btn_login)
        btn_layout.addWidget(self.btn_reset)
        form_layout.addLayout(btn_layout)
        
        self.label_hasil = QLabel("")
        self.label_hasil.setWordWrap(True)
        self.label_hasil.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self.label_hasil.setStyleSheet("padding: 15px; font-size: 12px;")
        
        form_container.setLayout(form_layout)
        main_layout.addWidget(form_container)
        main_layout.addWidget(self.label_hasil)
        main_layout.addStretch(1)
        self.setLayout(main_layout)
    
    def toggle_password(self, state):
        """Toggle visibility password"""
        if state == 2:
            self.input_password.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.input_password.setEchoMode(QLineEdit.EchoMode.Password)
    
    def login(self):
        username = self.input_username.text().strip()
        password = self.input_password.text().strip()
        
        if not username or not password:
            QMessageBox.warning(self, "Error", "Username dan Password harus diisi!")
            return
        
        if username == "admin" and password == "12345":
            self.label_hasil.setText("Login berhasil! Selamat datang, admin!")
            self.label_hasil.setStyleSheet("""
            padding: 15px;
            background: #d5f4e6;
            border-left: 4px solid #27ae60;
            margin-left: 0;
            border-radius: 10px;
            color: #477d53;
            font-size: 13px;
            """)
            
            current_size = self.size()
            self.resize(current_size.width(), 450)
            self.set_field_border(True)
        else:
            self.label_hasil.setText("Login gagal! Username atau password salah!")
            self.label_hasil.setStyleSheet("""
            padding: 15px;
            background: #ffebee;
            border-left: 4px solid #e74c3c;
            margin-left: 0;
            border-radius: 10px;
            color: #721c24;
            font-size: 13px;
            """)
            
            current_size = self.size()
            self.resize(current_size.width(), 450)
            self.set_field_border(False)
    
    def set_field_border(self, success):
        color = "#27ae60" if success else "#e74c3c"
        bg = "#e8f5e9" if success else "white"
        style = f"""
            QLineEdit {{
                padding: 5px 10px;
                border: 1px solid {color};
                border-radius: 10px;
                font-size: 14px;
                background-color: {bg} ;
                margin-top: 5px;
                margin-bottom: 5px;
            }}
        """
        self.input_username.setStyleSheet(style)
        self.input_password.setStyleSheet(style)
    
    def reset(self):
        self.input_username.clear()
        self.input_password.clear()
        self.check_tampil_password.setChecked(False)
        self.input_password.setEchoMode(QLineEdit.EchoMode.Password)  # Kembalikan ke mode password
        self.label_hasil.clear()
        self.input_username.setStyleSheet("")
        self.input_password.setStyleSheet("")
        self.resize(350, 430)

app = QApplication(sys.argv)
window = FormBiodata()
window.show()
sys.exit(app.exec())