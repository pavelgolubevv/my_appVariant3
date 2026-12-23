
from sqlalchemy import create_engine, Column, Integer, Float, String
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine('sqlite:///harvest.db')
Base = declarative_base()


class Record(Base):
    __tablename__ = 'records'
    id = Column(Integer, primary_key=True)
    dependents = Column(Integer)
    year = Column(Integer)
    member = Column(String)
    ndfl_percent = Column(Integer)
    ndfl = Column(Float)
    union_fee = Column(Float)
    total = Column(Float)


Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
