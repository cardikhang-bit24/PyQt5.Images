import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtGui import QIcon, QFont, QPixmap
from PyQt5.QtCore import Qt
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cardi Khang's App")
        self.setGeometry(700,300,500,500)
        self.setWindowIcon(QIcon("Cardi Khang's App.jpg"))
        label = QLabel(self)
        label.setGeometry(0,0,300,300)
        pixmap = QPixmap("Cardi Khang's App.jpg")
        label.setPixmap(pixmap)
        label.setGeometry((self.width()-label.width())//2,
                          (self.height()-label.height())//2,
                          label.width(),
                          label.height())
        label.setAlignment(Qt.AlignVCenter|Qt.AlignHCenter)
def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
if __name__ == "__main__":
    main()