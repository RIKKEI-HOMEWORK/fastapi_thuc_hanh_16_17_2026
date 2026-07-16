from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy_utils import database_exists, create_database

DATABASE_URL = "mysql+pymysql://root:12345678@localhost:3306/thuc_hanh_db"

engine = create_engine(DATABASE_URL, pool_size=10, max_overflow=20)

if not database_exists(engine.url):
    create_database(engine.url)
    
Sessionlocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

def get_db():
    db = Sessionlocal()
    
    try:
        yield db
    finally:
        db.close()