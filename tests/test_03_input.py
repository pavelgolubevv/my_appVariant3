# Тест на ОДНУ ОПЕРАЦИЮ С БД: сохранение записи
from PyQt5.QtWidgets import QMessageBox
from input_tab import InputTab
import database


def test_save_writes_record(monkeypatch):
    # окно «Готово» в тесте не нужно
    monkeypatch.setattr(QMessageBox, 'information', lambda *a, **kw: None)
    tab = InputTab()
    tab.dep_spin.setValue(2)
    tab.year_spin.setValue(2024)
    tab.member_box.setCurrentText('Да')
    tab.slider.setValue(13)
    tab.save()

    session = database.Session()   # это тестовая БД в памяти (см. conftest.py)
    records = session.query(database.Record).all()
    session.close()
    assert len(records) == 1
    assert records[0].year == 2024
    assert records[0].member == 'Да'
    assert records[0].dependents == 2
    assert records[0].total == 3543   # 3263 НДФЛ + 280 профвзнос
