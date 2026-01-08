from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
database_url = "postgresql://postgres:Kittu2001@localhost:5432/StudentManage12"
engine = create_engine(database_url)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)