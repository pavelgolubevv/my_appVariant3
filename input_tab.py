
from datetime import datetime
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QWidget, QFormLayout, QSpinBox, QComboBox, QSlider,
                             QLabel, QLineEdit, QPushButton, QMessageBox)
from database import Session, Record


SALARY = 28000
WORKER_DEDUCT = 500
CHILD_DEDUCT = 1200
UNION_PERCENT = 1


class InputTab(QWidget):
    def __init__(self):
        super().__init__()


        self.dep_spin = QSpinBox()
        self.dep_spin.setRange(1, 10)

        self.year_spin = QSpinBox()
        self.year_spin.setRange(2000, 2100)
        self.year_spin.setValue(datetime.now().year)

        self.member_box = QComboBox()
        self.member_box.addItems(['Да', 'Нет'])


        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(10, 20)
        self.slider.setValue(13)
        self.slider_label = QLabel('13 %')
        self.slider.valueChanged.connect(self.on_slider)


        self.ndfl_edit = QLineEdit()
        self.fee_edit = QLineEdit()
        self.total_edit = QLineEdit()
        for edit in (self.ndfl_edit, self.fee_edit, self.total_edit):
            edit.setReadOnly(True)


        btn_ndfl = QPushButton('НДФЛ')
        btn_fee = QPushButton('Профсоюзный взнос')
        btn_total = QPushButton('Итого удержано')
        btn_save = QPushButton('Сохранить в БД')
        btn_ndfl.clicked.connect(self.show_ndfl)
        btn_fee.clicked.connect(self.show_fee)
        btn_total.clicked.connect(self.show_total)
        btn_save.clicked.connect(self.save)


        form = QFormLayout()
        form.addRow('Количество иждивенцев (1–10):', self.dep_spin)
        form.addRow('Год:', self.year_spin)
        form.addRow('Член профсоюза:', self.member_box)
        form.addRow('Процент НДФЛ (10–20 %):', self.slider)
        form.addRow('', self.slider_label)
        form.addRow(btn_ndfl, self.ndfl_edit)
        form.addRow(btn_fee, self.fee_edit)
        form.addRow(btn_total, self.total_edit)
        form.addRow(btn_save)
        self.setLayout(form)


    def calc_ndfl(self):

        base = SALARY - WORKER_DEDUCT - self.dep_spin.value() * CHILD_DEDUCT
        return base * self.slider.value() / 100

    def calc_fee(self):

        if self.member_box.currentText() == 'Да':
            return SALARY * UNION_PERCENT / 100
        return 0

    def calc_total(self):

        return self.calc_ndfl() + self.calc_fee()


    def on_slider(self, value):
        self.slider_label.setText(f'{value} %')

    def show_ndfl(self):
        self.ndfl_edit.setText(f'{self.calc_ndfl():.2f}')

    def show_fee(self):
        self.fee_edit.setText(f'{self.calc_fee():.2f}')

    def show_total(self):
        self.total_edit.setText(f'{self.calc_total():.2f}')

    def save(self):

        record = Record(
            dependents=self.dep_spin.value(),
            year=self.year_spin.value(),
            member=self.member_box.currentText(),
            ndfl_percent=self.slider.value(),
            ndfl=self.calc_ndfl(),
            union_fee=self.calc_fee(),
            total=self.calc_total(),
        )
        session = Session()
        session.add(record)
        session.commit()
        session.close()

        self.show_ndfl()
        self.show_fee()
        self.show_total()
        QMessageBox.information(self, 'Готово', 'Запись сохранена в базу данных')
