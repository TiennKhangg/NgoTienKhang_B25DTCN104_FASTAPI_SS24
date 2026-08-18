from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker , declarative_base

url_database = "mysql+pymysql://root:tn0345995972@localhost:3306/crm_banking"

engine = create_engine(url_database)

SessionLocal = sessionmaker(autoflush= False, autocommit = False , bind= engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally :
        db.close()
        
