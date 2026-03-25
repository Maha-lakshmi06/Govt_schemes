
from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker
import datetime

Base = declarative_base()
engine = create_engine('sqlite:///data/schemes.db')
Session = sessionmaker(bind=engine)
session = Session()

class Scheme(Base):
    __tablename__ = 'schemes'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    description = Column(Text)
    category = Column(String)

class Feedback(Base):
    __tablename__ = 'feedback'
    id = Column(Integer, primary_key=True)
    scheme_id = Column(Integer, ForeignKey('schemes.id'))
    user_location = Column(String)
    gender = Column(String)
    age_group = Column(String)
    rating = Column(String)
    feedback_text = Column(Text)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

Base.metadata.create_all(engine)
