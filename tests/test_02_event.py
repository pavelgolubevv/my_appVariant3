# Тест на ОДНО СОБЫТИЕ: перемещение ползунка меняет надпись
from input_tab import InputTab


def test_slider_changes_label():
    tab = InputTab()
    tab.slider.setValue(17)        # событие valueChanged -> on_slider
    assert tab.slider_label.text() == '17 %'
