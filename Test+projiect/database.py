from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import create_engine

URL_DATABASE = "mysql+pymysql://root:14627001@localhost:3306/test"

engine = create_engine(URL_DATABASE)

Base = declarative_base()

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
