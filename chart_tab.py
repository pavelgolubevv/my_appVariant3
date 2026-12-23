
from PyQt5.QtCore import Qt

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QComboBox, QPushButton)

from matplotlib.figure import Figure
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from database import Session, Record


class ChartTab(QWidget):
    def __init__(self):
        super().__init__()


        self.member_box = QComboBox()
        self.member_box.addItems(['Все', 'Да', 'Нет'])
        self.year_box = QComboBox()
        self.year_box.addItem('Все')
        btn = QPushButton('Гистограмма занятости')
        btn.clicked.connect(self.draw_chart)

        top = QHBoxLayout()
        top.addWidget(QLabel('Член профсоюза:'))
        top.addWidget(self.member_box)
        top.addWidget(QLabel('Год:'))
        top.addWidget(self.year_box)
        top.addWidget(btn)


        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)
        self.ax = self.figure.add_subplot(111)

        self.bars = []


        self.canvas.mpl_connect('button_press_event', self.on_click)
        self.canvas.mpl_connect('motion_notify_event', self.on_move)

        layout = QVBoxLayout()
        layout.addLayout(top)
        layout.addWidget(self.canvas)
        self.setLayout(layout)

    def load_years(self):

        session = Session()
        years = sorted({r.year for r in session.query(Record).all()})
        session.close()
        current = self.year_box.currentText()
        self.year_box.clear()
        self.year_box.addItem('Все')
        self.year_box.addItems([str(y) for y in years])
        index = self.year_box.findText(current)
        if index >= 0:
            self.year_box.setCurrentIndex(index)

    def draw_chart(self):

        session = Session()
        query = session.query(Record)
        if self.member_box.currentText() != 'Все':
            query = query.filter(Record.member == self.member_box.currentText())
        if self.year_box.currentText() != 'Все':
            query = query.filter(Record.year == int(self.year_box.currentText()))
        records = query.all()
        session.close()


        self.ax.clear()
        self.bars = []
        if not records:
            self.ax.text(0.5, 0.5, 'Нет данных', ha='center', va='center')
        else:
            x = list(range(len(records)))
            width = 0.4
            ndfl_bars = self.ax.bar([i - width / 2 for i in x], [r.ndfl for r in records],
                                    width, label='НДФЛ', color='tab:blue')
            fee_bars = self.ax.bar([i + width / 2 for i in x], [r.union_fee for r in records],
                                   width, label='Профвзнос', color='tab:orange')

            for bar, rec in zip(ndfl_bars, records):
                self.bars.append((bar, rec, 'НДФЛ', rec.ndfl))
            for bar, rec in zip(fee_bars, records):
                self.bars.append((bar, rec, 'Профвзнос', rec.union_fee))
            self.ax.set_xticks(x)
            self.ax.set_xticklabels([f'№{r.id}' for r in records])
            self.ax.set_ylabel('руб.')
            self.ax.set_title('Удержания из заработной платы')
            self.ax.legend()
        self.canvas.draw()

    def on_click(self, event):

        for bar, rec, name, value in self.bars:
            if bar.contains(event)[0]:
                self.window().setWindowTitle(
                    f'Запись №{rec.id}: {name} = {value:.2f} руб., '
                    f'итого удержано = {rec.total:.2f} руб.')
                break

    def on_move(self, event):
    
        on_bar = any(bar.contains(event)[0] for bar, rec, name, value in self.bars)
        if on_bar:
            self.canvas.setCursor(Qt.PointingHandCursor)
        else:
            self.canvas.setCursor(Qt.ArrowCursor)
