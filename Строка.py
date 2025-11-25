import random
import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QTextBrowser, QVBoxLayout, QWidget, QPushButton, QFileDialog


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
        # Кнопки-кнопочки
        open_button = QPushButton("Открыть файл")
        save_button = QPushButton("Сохранить файл")
        layout.addWidget(open_button)
        layout.addWidget(save_button)

        # Подключаем клики
        open_button.clicked.connect(self.open_file)
        save_button.clicked.connect(self.save_file)

        # Добавляем текст с HTML
        html_text = """
        <h1>Привет!</h1>
        <p>Это текст в QTextBrowser. Кликни на <a href="https://doc.qt.io/qt-6/qtextbrowser.html">ссылку</a>, чтобы открыть документацию!</p>
        """
        self.text_browser.setHtml(html_text)

        # Чтобы ссылки открывались в браузере системы
        self.text_browser.setOpenExternalLinks(True)  # Без этого ссылки не кликабельны снаружи

    def open_file(self):
        # Диалог открытия файла
        file_name, _ = QFileDialog.getOpenFileName(self, "Открыть текст", "", "Text Files (*.txt);;All Files (*)")
        try:
            if file_name:  # Если выбрали файл
                with open(file_name, 'r', encoding='utf-8') as file:  # 'r' — read, как чтение книги
                    text = file.read().split('\n')
                    self.text_browser.setHtml(f'<h1>{random.choice(text)}</h1>' if text else "нет тут строк")  # setPlainText для простого текста, не HTML
        except:
            self.text_browser.setPlainText("")
    def save_file(self):
        # Диалог сохранения
        file_name, _ = QFileDialog.getSaveFileName(self, "Сохранить текст", "", "Text Files (*.txt);;All Files (*)")
        if file_name:
            text = self.text_browser.toPlainText()  # Берём текст из браузера
            with open(file_name, 'w', encoding='utf-8') as file:  # 'w' — write, как запись в дневник
                file.write(text)
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec())