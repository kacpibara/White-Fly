from sqlalchemy import Column, Integer, String
from database import Base

class User(Base):
    __tablename__ = "users_fastapi"
    
    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)