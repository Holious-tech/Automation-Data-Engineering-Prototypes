from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    created_at = Column(DateTime)

engine = create_engine('sqlite:///models.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)

# Demo
if __name__ == "__main__":
    session = Session()
    new_user = User(name="Test User")
    session.add(new_user)
    session.commit()
    print("Data model created.")
