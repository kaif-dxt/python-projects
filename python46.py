import sys
from PyQt5.QtWidgets import QApplication , QMainWindow, QLabel
from PyQt5.QtGui import QIcon, QFont
from PyQt5.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("GUI Python")
        self.setGeometry(400, 300, 500, 500 )
        self.setWindowIcon(QIcon("pythons.jpg"))

        label=QLabel("Hi", self)
        label.setFont(QFont("Arial",30))
        label.setGeometry(0,0,500,100)
        label.setStyleSheet("color:#0d0c0c;" 
                            "background-color:#4248f5;"
                            "font-weight: bold;"
                            "font-style:italic;"
                            "text-decoration:underline;")

        label.setAlignment(Qt.AlignHCenter | Qt.AlignBottom)


def main():
    app = QApplication(sys.argv)
    window= MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__=="__main__":
    main()