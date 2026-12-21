import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QTextBrowser, QVBoxLayout, QWidget


class MyWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QTextBrowser в действии!")
        self.setGeometry(100, 100, 600, 400)  # Размер окошка, как тетрадь

        # Центральный виджет с лейаутом
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        # Создаём QTextBrowser
        self.text_browser = QTextBrowser()
        layout.addWidget(self.text_browser)

        # Добавляем текст с HTML
        html_text = """
        <h1>Привет!</h1>
        <p>Это текст в QTextBrowser. Кликни на <a href="https://doc.qt.io/qt-6/qtextbrowser.html">ссылку</a>, чтобы открыть документацию!</p>
        """
        self.text_browser.setHtml(html_text)

        # Чтобы ссылки открывались в браузере системы
        self.text_browser.setOpenExternalLinks(True)  # Без этого ссылки не кликабельны снаружи

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec())