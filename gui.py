"""
gui.py
Main GUI for EPUB <-> PDF converter
"""
import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QFileDialog, QTabWidget, QTableWidget, QTableWidgetItem,
    QComboBox, QMessageBox, QProgressBar
)
from PySide6.QtCore import Qt, QThread, Signal
from models import ConvertedFile
import engine

class ConverterApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("EPUB <-> PDF Converter")
        self.setMinimumSize(700, 500)
        self.converted_files = []
        self.init_ui()

    def init_ui(self):
        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)
        self.tabs.addTab(self.create_convert_tab(), "Convert")
        self.tabs.addTab(self.create_grid_tab(), "Converted Files")

    def create_convert_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()

        self.file_label = QLabel("No file selected.")
        layout.addWidget(self.file_label)

        file_btn = QPushButton("Select File")
        file_btn.clicked.connect(self.select_file)
        layout.addWidget(file_btn)

        self.direction_box = QComboBox()
        self.direction_box.addItems(["EPUB para PDF", "PDF para EPUB"])
        layout.addWidget(QLabel("Converter para:"))
        layout.addWidget(self.direction_box)

        convert_btn = QPushButton("Converter")
        convert_btn.clicked.connect(self.convert_file)
        layout.addWidget(convert_btn)
        self.convert_btn = convert_btn

        # progress bar (indeterminate while conversion runs)
        self.progress = QProgressBar()
        self.progress.setVisible(False)
        self.progress.setRange(0, 0)  # indeterminate
        layout.addWidget(self.progress)

        self.download_btn = QPushButton("Baixar arquivo convertido")
        self.download_btn.setEnabled(False)
        self.download_btn.clicked.connect(self.download_file)
        layout.addWidget(self.download_btn)

        tab.setLayout(layout)
        return tab

    def create_grid_tab(self):
        tab = QWidget()
        layout = QVBoxLayout()
        self.grid = QTableWidget(0, 3)
        self.grid.setHorizontalHeaderLabels(["Nome do arquivo", "Tipo", "Baixar"])
        layout.addWidget(self.grid)
        tab.setLayout(layout)
        return tab

    def select_file(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Selecione EPUB ou PDF", "", "Arquivos EPUB (*.epub);;Arquivos PDF (*.pdf)")
        if file_path:
            self.file_path = file_path
            self.file_label.setText(f"Selecionado: {file_path}")
            self.download_btn.setEnabled(False)
        else:
            self.file_path = None
            self.file_label.setText("Nenhum arquivo selecionado.")

    def convert_file(self):
        if not hasattr(self, 'file_path') or not self.file_path:
            QMessageBox.warning(self, "Nenhum arquivo", "Selecione um arquivo para converter.")
            return
        # Start background conversion thread
        direction = self.direction_box.currentText()
        self.convert_btn.setEnabled(False)
        self.progress.setVisible(True)
        self.progress.repaint()

        worker = ConversionThread(self.file_path, direction)
        worker.result.connect(self._on_conversion_result)
        worker.error.connect(self._on_conversion_error)
        worker.finished.connect(worker.deleteLater)
        # Keep a reference while running
        self._current_worker = worker
        worker.start()

    def _on_conversion_result(self, data, filetype, converted_from):
        filename = f"converted_{filetype}_{len(self.converted_files)+1}.{filetype}"
        converted = ConvertedFile(filename, filetype, data, converted_from)
        self.converted_files.append(converted)
        self.download_btn.setEnabled(True)
        self.update_grid()
        self.progress.setVisible(False)
        self.convert_btn.setEnabled(True)
        QMessageBox.information(self, "Sucesso", "Conversão realizada! Seu arquivo está pronto para ser baixado.")

    def _on_conversion_error(self, message):
        self.progress.setVisible(False)
        self.convert_btn.setEnabled(True)
        QMessageBox.critical(self, "Erro", message)

    def download_file(self):
        if not self.converted_files:
            return
        converted = self.converted_files[-1]
        save_path, _ = QFileDialog.getSaveFileName(self, "Save Converted File", converted.filename)
        if save_path:
            with open(save_path, "wb") as f:
                f.write(converted.data)
            QMessageBox.information(self, "Salvo", f"Arquivo salvo em {save_path}")

    def update_grid(self):
        self.grid.setRowCount(len(self.converted_files))
        for i, file in enumerate(self.converted_files):
            self.grid.setItem(i, 0, QTableWidgetItem(file.filename))
            self.grid.setItem(i, 1, QTableWidgetItem(file.filetype.upper()))
            btn = QPushButton("Baixar")
            btn.clicked.connect(lambda _, idx=i: self.download_grid_file(idx))
            self.grid.setCellWidget(i, 2, btn)

    def download_grid_file(self, idx):
        file = self.converted_files[idx]
        save_path, _ = QFileDialog.getSaveFileName(self, "Salvar  arquivo convertido", file.filename)
        if save_path:
            with open(save_path, "wb") as f:
                f.write(file.data)
            QMessageBox.information(self, "Salvo", f"Arquivo salvo em {save_path}")

def main():
    app = QApplication(sys.argv)
    window = ConverterApp()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()


class ConversionThread(QThread):
    """QThread worker to perform conversion without blocking the UI.

    Emits 'result' with (data: bytes, filetype: str, converted_from: str)
    and 'error' with a string message.
    """
    result = Signal(object, str, str)
    error = Signal(str)

    def __init__(self, path: str, direction: str):
        super().__init__()
        self.path = path
        self.direction = direction

    def run(self):
        try:
            if self.direction == "EPUB para PDF":
                data = engine.epub_to_pdf(self.path)
                filetype = "pdf"
                converted_from = "epub"
            else:
                data = engine.pdf_to_epub(self.path)
                filetype = "epub"
                converted_from = "pdf"
            self.result.emit(data, filetype, converted_from)
        except Exception as e:
            self.error.emit(str(e))
