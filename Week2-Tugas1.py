# Aplikasi Form Biodata Mahasiswa
# Nama  : Baiq Mutia Dewi Edelweis
# NIM   : F1D02310107
# Kelas : PemVis-D

import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QLineEdit, QComboBox, QCheckBox, QVBoxLayout, 
    QHBoxLayout, QFormLayout, QMessageBox, QFrame
)
from PySide6.QtCore import Qt

class FormBiodata (QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()
    
    def setup_ui(self):
        self.setWindowTitle("Form Biodata Mahasiswa")
        self.setMinimumSize(550, 300)
        self.resize(500, 500)
        
        self.setStyleSheet("""
            QWidget {
                background-color: #f0f2f5;
            }
        """)
        
        main_layout = QVBoxLayout()
        
        form_container = QFrame()
        form_container.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 2px;
                padding: 3px;
                border-radius: 10px;
            }
            
            QLineEdit, QComboBox {
                padding: 5px 10px;
                border: 1px solid #e0e0e0;
                border-radius: 10px;
                font-size: 14px;
                background-color: white;
                margin-top: 5px;
                margin-bottom: 5px;
            }
            
            QLineEdit:focus, QComboBox:focus {
                border: 1px solid #27ae60;
                outline: none;
            }
            
            QLineEdit:hover, QComboBox:hover {
                border: 1px solid #27ae60;
                background: #e8f5e9;
            }
            
            QLabel {
                font-size: 13px;
                color: black;
            }
            
            QComboBox::drop-down {
                subcontrol-origin: padding;
                subcontrol-position: center right;
                width: 30px;
                border-left: 1px solid #e0e0e0;
            }

            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 5px solid #7f8c8d;
                width: 0px;
                height: 0px;
            }
        """)
        
        form_layout = QVBoxLayout()
        form_layout.setSpacing(5)
        
        label_nama = QLabel("Nama Lengkap:")
        form_layout.addWidget(label_nama)
        self.input_nama =QLineEdit()
        self.input_nama.setPlaceholderText("Masukkan nama lengkap")
        form_layout.addWidget(self.input_nama)
        
        label_nim = QLabel("NIM:")
        form_layout.addWidget(label_nim)
        self.input_nim =QLineEdit()
        self.input_nim.setPlaceholderText("Masukkan NIM")
        form_layout.addWidget(self.input_nim)
        
        label_kelas = QLabel("Kelas:")
        form_layout.addWidget(label_kelas)
        self.input_kelas =QLineEdit()
        self.input_kelas.setPlaceholderText("Contoh: PemVis-D")
        form_layout.addWidget(self.input_kelas)
        
        label_jenisKelamin = QLabel("Jenis Kelamin:")
        form_layout.addWidget(label_jenisKelamin)
        self.combo_jenisKelamin = QComboBox()
        self.combo_jenisKelamin .addItems([
            "-- Pilih Jenis Kelamin --",
            "Laki-laki",
            "Perempuan"
        ])
        form_layout.addWidget(self.combo_jenisKelamin)
        
        btn_layout = QHBoxLayout()
        self.btn_tampilkan = QPushButton("Tampilkan")
        self.btn_tampilkan.setStyleSheet(
        """padding: 10px;
        background: #27ae60;
        color: white;
        border: none;
        border-radius: 5px;
        font-size: 11pt;
        margin-top: 20px;
        margin-bottom: 10px;
        """
        )
        self.btn_tampilkan.clicked.connect(self.tampilkan)
        
        self.btn_reset = QPushButton("Reset")
        self.btn_reset.setStyleSheet(
        """padding: 10px;
        background: #95a5a6;
        color: white;
        border: none;
        border-radius: 5px;
        font-size: 11pt;
        margin-top: 20px;
        margin-bottom: 10px;
        """
        )
        self.btn_reset.clicked.connect(self.reset)
        
        btn_layout.addWidget(self.btn_tampilkan)
        btn_layout.addWidget(self.btn_reset)
        form_layout.addLayout(btn_layout)
        
        self.label_hasil = QLabel("")
        self.label_hasil.setWordWrap(True)
        self.label_hasil.setStyleSheet("padding: 15px; font-size: 12px;")
        
        form_container.setLayout(form_layout)
        main_layout.addWidget(form_container)
        main_layout.addWidget(self.label_hasil)
        main_layout.addStretch(1)
        self.setLayout(main_layout)
        
    def tampilkan(self):
        nama = self.input_nama.text().strip()
        nim = self.input_nim.text().strip()
        kelas = self.input_kelas.text().strip()
        jenisKelamin = self.combo_jenisKelamin.currentText()
        
        if not nama or not nim or not kelas:
            QMessageBox.warning(self, "Error", "Semua Field harus diisi!")
            return
        
        if jenisKelamin == "-- Pilih Jenis Kelamin --":
            QMessageBox.warning(self, "Error", "Semua field harus diisi!")
            return
        
        style = f"""
            QLineEdit {{
                padding: 5px 10px;
                border: 1px solid #27ae60;
                border-radius: 10px;
                font-size: 14px;
                background-color: #e8f5e9;
                margin-top: 5px;
                margin-bottom: 5px;
            }}
        """
        self.input_kelas.setStyleSheet(style)
        self.input_nama.setStyleSheet(style)
        self.input_nim.setStyleSheet(style)
        self.label_hasil.setText(
            f"<b>DATA BIODATA</b><br><br>"
            f"Nama: {nama}<br>"
            f"NIM: {nim}<br>"
            f"Kelas: {kelas}<br>"
            f"Jenis Kelamin: {jenisKelamin}"
        )
        current_size = self.size()
        self.resize(current_size.width(), 560)
            
        self.label_hasil.setStyleSheet(
        """
        padding: 15px;
        background: #d5f4e6;
        border-left: 4px solid #27ae60;
        margin-left: 0;
        border-radius: 10px;
        color: #476a24;
        font-size: 13px;
        """
        )
    
    def reset(self):
        self.input_nama.clear()
        self.input_nim.clear()
        self.input_kelas.clear()
        self.combo_jenisKelamin.setCurrentIndex(0)
        self.label_hasil.clear()
        self.resize(500, 500)
        
app = QApplication(sys.argv)
window = FormBiodata()
window.show()
sys.exit(app.exec())