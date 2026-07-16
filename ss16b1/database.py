
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
database_url ='mysql+pymysql://root:17102007@localhost:3306/student_db'

engine = create_engine(database_url)

SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine
)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

