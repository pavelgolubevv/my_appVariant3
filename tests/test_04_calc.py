# Тест на ОДИН РАСЧЁТ: «Итого удержано» выводится в поле
from input_tab import InputTab


def test_show_total_in_field():
    tab = InputTab()
    tab.dep_spin.setValue(2)
    tab.member_box.setCurrentText('Да')
    tab.slider.setValue(13)
    tab.show_total()
    # НДФЛ 3263 + профвзнос 28000 × 1 % = 280 -> 3543
    assert tab.total_edit.text() == '3543.00'
