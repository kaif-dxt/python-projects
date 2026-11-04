import sys
from PyQt5.QtWidgets import QApplication , QMainWindow, QPushButton, QLabel
from PyQt5.QtGui import QIcon

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("GUI Python")
        self.setGeometry(400, 300, 500, 500 )
        self.setWindowIcon(QIcon("pythons.jpg"))
        self.initUI()

    def initUI(self):
       self.button=QPushButton("Click me!", self)
       self.button.setGeometry(150,200,200,100)
       self.button.setStyleSheet("font-size:30px;")
       self.button.clicked.connect(self.on_click)

    def on_click(self):
        print("Button clicked!")
        self.button.setText("Clicked!")
        self.button.setDisabled(True)


def main():
    app = QApplication(sys.argv)
    window= MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__=="__main__":
    main()