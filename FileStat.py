import sys
from random import choice
import io
from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow, QTextBrowser, QVBoxLayout, QWidget
from pygments.lexer import default

from Filestatist import Ui_MainWindow


class MyWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.pushButton.clicked.connect(self.min_med_max)

    def min_med_max(self):
        fil = self.lineEdit.text()

        try:

            with open(fil, encoding='utf-8') as fale:
                f = fale.read().split()
                if f == '':
                    self.statusbar().showMessage('Указанный файл не существует')
                else:
                    a = list(map(int, f))
                    ma = max(a)
                    mi = min(a)
                    sr = sum(a) / len(a)
                    self.textBrowser.setHtml(
                        f'<p>Максим{ma}</p><p>Максим{mi}</p><p>Максим{sr:.2f}</p>')

        except FileNotFoundError:
            self.statusbar.showMessage('Указанный файл не существует')
            self.textBrowser.setHtml('')
        except ValueError:
            self.statusbar.showMessage('NOOO')
            self.textBrowser.setHtml('')


def exceptio_hook(cls, exception, traceback):
    sys.__excepthook__(cls, exception, traceback)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.excepthook = exceptio_hook
    sys.exit(app.exec())
