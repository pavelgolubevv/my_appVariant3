# Общие настройки для всех тестов
import os
import pytest

# Qt без реального экрана (нужно, чтобы виджеты создавались в тестах)
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from PyQt5.QtWidgets import QApplication


@pytest.fixture(scope='session', autouse=True)
def qapp():
    """Один QApplication на все тесты."""
    return QApplication.instance() or QApplication([])


@pytest.fixture(autouse=True)
def clean_db(monkeypatch):
    """Новая БД в памяти для каждого теста."""
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    from sqlalchemy.pool import StaticPool
    import database, input_tab, chart_tab

    # StaticPool — все сессии используют одно соединение, иначе у каждой была бы своя пустая БД
    engine = create_engine('sqlite:///:memory:',
                           connect_args={'check_same_thread': False},
                           poolclass=StaticPool)
    database.Base.metadata.create_all(engine)
    test_session = sessionmaker(bind=engine)     # в проекте используется фабрика Session()

    # подменяем фабрику Session в каждом модуле (они делают `from database import Session`)
    for mod in (database, input_tab, chart_tab):
        monkeypatch.setattr(mod, 'Session', test_session)

    yield test_session
    engine.dispose()
