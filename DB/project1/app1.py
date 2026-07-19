from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

engine = create_engine(r'sqlite:////Users/alireza/Desktop/adv-python-04/DB/project1/people.db')
Base = declarative_base()

class Person(Base):
    __tablename__ = 'people'
    id = Column(Integer, primary_key=True, autoincrement=True)
    firstname = Column(String)
    lastname = Column(String)
    age = Column(Integer)

Base.metadata.create_all(engine)

# Insert Data To Database
Session = sessionmaker(bind=engine)
session = Session()



#Read Data from Database
#export = session.query(Person).all()
#export=session.query(Person).filter(Person.age == 25).all()
#export= session.query(Person).filter(Person.lastname.like('Smi%')).all()
export = session.query(Person).order_by(Person.age.asc()).all()

for item in export:
    print(item.firstname,item.lastname,item.age)