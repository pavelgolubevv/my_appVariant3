# Тест на ОДНУ ФУНКЦИЮ: calc_ndfl
from input_tab import InputTab


def test_calc_ndfl_formula():
    tab = InputTab()
    tab.dep_spin.setValue(2)       # 2 иждивенца
    tab.slider.setValue(13)        # 13 %
    # (28000 − 500 − 2×1200) × 13 / 100 = 25100 × 0.13 = 3263
    assert tab.calc_ndfl() == 3263
