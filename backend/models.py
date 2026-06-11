from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Member(Base):

    __tablename__ = "members"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)

    role = Column(String)

    image = Column(String)

    available = Column(Boolean, default=False)