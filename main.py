
import sys
import os
import PyQt5
plugins = os.path.join(os.path.dirname(PyQt5.__file__), "Qt5", "plugins", "platforms")
os.environ["QT_QPA_PLATFORM_PLUGIN_PATH"] = plugins
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QMainWindow, QTabWidget, QLabel
from input_tab import InputTab
from chart_tab import ChartTab

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Расчёт удержаний из заработной платы')
        self.resize(800, 600)
        self.chart_tab = ChartTab()
        tabs = QTabWidget()
        tabs.addTab(InputTab(), 'Ввод данных')
        tabs.addTab(self.chart_tab, 'Диаграмма')
        tabs.currentChanged.connect(self.on_tab)
        self.setCentralWidget(tabs)

    def on_tab(self, index):
        if index == 1:
            self.chart_tab.load_years()

        self.name_label = QLabel("Разработчик: Голубев П.С.")
        self.name_label.setAlignment(Qt.AlignCenter)
        self.statusBar().addPermanentWidget(self.name_label)
if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec_())
