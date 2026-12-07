from data.database import Base, engine
from models.models import Course, Student


def init_db():
    Base.metadata.create_all(bind=engine)
