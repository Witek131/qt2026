import sys
import random
from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow, QTextBrowser, QVBoxLayout, QWidget, QPushButton, QFileDialog

class TextBrowserSample(QMainWindow):
    def __init__(self):
        super(TextBrowserSample, self).__init__()
        uic.loadUi('TextBrauz.ui', self)
        self.loadButton.clicked.connect(self.load_file)
        self.processButton.clicked.connect(self.color_text)
        # Получаем меню-бар
        menu_bar = self.menuBar()

        # Меню «Файл»
        file_menu = menu_bar.addMenu("Файл")

        # Действия
        open_action = file_menu.addAction("Открыть файл")
        save_action = file_menu.addAction("Сохранить результат")
        exit_action = file_menu.addAction("Выход")

        # Подключаем
        open_action.triggered.connect(self.load_file)
        save_action.triggered.connect(self.process_data)
        exit_action.triggered.connect(self.close)
        edit_menu = menu_bar.addMenu("Правка")
        sub_menu = edit_menu.addMenu("Подменю")  # Меню внутри меню!
        sub_menu.addAction("Что-то крутое")
        stylesheet = """
                        /* Стиль для всего главного окна */
                        QMainWindow {
                            background-color: #2b2b2b; /* Тёмно-серый фон */
                        }

                        /* Стиль для нашего текстового поля */
                        QTextBrowser {
                            background-color: #3c3f41; /* Фон чуть светлее */
                            color: #a9b7c6; /* Светло-серый текст */
                            border: 2px solid #555; /* Рамка в 2 пикселя, сплошная, серая */
                            font-size: 14px; /* Размер шрифта */
                            font-family: "Courier New", monospace; /* Хакерский моноширинный шрифт */
                        }

                        /* Стиль для всего меню-бара */
                        QMenuBar {
                            background-color: #3c3f41;
                            color: #a9b7c6;
                        }

                        /* Стиль для отдельного пункта меню (Файл, Правка...) */
                        QMenuBar::item {
                            background-color: transparent; /* Прозрачный фон */
                        }

                        /* Стиль для пункта меню при его выборе */
                        QMenuBar::item:selected {
                            background-color: #555;
                        }

                        /* Стиль для выпадающего меню */
                        QMenu {
                            background-color: #3c3f41;
                            color: #a9b7c6;
                            border: 1px solid #555;
                        }

                        /* Стиль для пунктов в выпадающем меню при наведении */
                        QMenu::item:selected {
                            background-color: #555;
                        }

                        /* Стиль для кнопок */
                        QPushButton {
                            background-color: #3c3f41;
                            color: #a9b7c6;
                            border: 1px solid #555;
                            border-radius: 5px;
                            padding: 5px 10px;
                        }

                        /* Стиль для кнопок при наведении мышки */
                        QPushButton:hover {
                            border: 2px solid #3498db; /* Синяя рамка */
                            border-radius: 10px;
                        }

                        /* Стиль для кнопок при клике мышки */
                        QPushButton:pressed {
                            border: 2px solid #2980b9; /* Тёмно-синяя рамка */
                            border-radius: 10px;
                        }
                    """
        # Применяем все эти стили ко всему приложению
        self.setStyleSheet(stylesheet)
    def load_file(self):
        file_name, _ = QFileDialog.getOpenFileName(self, "Открыть текст", "", "Text Files (*.txt);;All Files (*)")
        if file_name:  # Если выбрали файл
            with open(file_name, 'r', encoding='utf-8') as file:  # 'r' — read, как чтение книги
                text = file.read()
                self.textBrowser.setPlainText(text)

    def color_text(self):
        data = self.textBrowser.toPlainText()
        HTML = ""
        for i in data:
            color = f"#{random.randrange(0, 0xFFFFFF):06x}"
            HTML += f"<font color='{color}' size={random.randrange(1, 8)}>{i}</font>"
        self.textBrowser_2.setHtml(HTML)
    def process_data(self):
        print(1)
        pass
if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = TextBrowserSample()
    ex.show()
    sys.exit(app.exec())