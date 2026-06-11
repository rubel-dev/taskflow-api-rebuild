from app.database import Base
from sqlalchemy import Boolean, Integer, String, Column

class User(Base):
    __tablename__ = 'users'
    id= Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True)
    email = Column(String, unique=True)
    password = Column(String)