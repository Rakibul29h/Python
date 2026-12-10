
from PySide6.QtWidgets import QApplication,QMainWindow,QPushButton
import sys
from button import ButtonHolder

app = QApplication(sys.argv)

window = ButtonHolder()
window.show()
app.exec()