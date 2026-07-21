from sqlalchemy import Column,String,Integer,create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

engine=create_engine(r"sqlite://///Users/alireza/Desktop/adv-python-04/FletDesign/project3/info.db")
Base=declarative_base()

class Person(Base):
    __tablename__="people"
    id=Column(Integer,primary_key=True,autoincrement=True)
    firstname=Column(String)
    lastname=Column(String)
    age=Column(Integer)

Base.metadata.create_all(engine)


def intoDB(fname,lname,a):
    Session = sessionmaker(bind=engine)
    session = Session()
    person1 = Person(firstname=fname, lastname=lname, age=a)
    session.add_all([person1])
    session.commit()

def fromDB():
    Session = sessionmaker(bind=engine)
    session = Session()
    export = session.query(Person).all()
    return export