import sys
from PyQt5.QtWidgets import QApplication , QMainWindow, QLabel
from PyQt5.QtGui import QIcon, QPixmap

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("GUI Python")
        self.setGeometry(0, 0, 100, 100 )
        self.setWindowIcon(QIcon("pythons.jpg"))

        label=QLabel(self)
        label.setGeometry(0, 0, 500, 500)
        pixmap=QPixmap("pythonp.jpg")
        label.setPixmap(pixmap)
        label.setScaledContents(True)
        label.setGeometry((self.height()- label.height())//2,
                          (self.width() - label.width()//2),
                          label.height(),
                          label.width())

def main():
    app = QApplication(sys.argv)
    window= MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__=="__main__":
    main()