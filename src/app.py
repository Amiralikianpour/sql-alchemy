from sqlalchemy import create_engine, text
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import Column, Integer, String


engin = create_engine('sqlite:///data.db')

# create conntion to db

Session = sessionmaker (bind=engin)
sessio_local = Session()

# test exuete sql command directly

# sessio_local.execute(text("SELECT 1"))

# Create model

Base = declarative_base()

class User(Base):
    __tablename__ = "data"
    id = Column (Integer, primary_key=True)
    name = Column (String)
    email = Column (String)

Base.metadata.create_all(engin)

# INSERT

user1 = User(name="ilya", email="ilya@gmail.com")
user2 = User(name="nima", email="nima@gmail.com")

sessio_local.add(user1)
sessio_local.add(user2)

sessio_local.commit()

# select

users = sessio_local.query (User).all()
for user in users:
    print (f'{user.name}...')
    print (f'{user.email}...')


user = sessio_local.query(User).filter_by(name = "bat").first()
if user !=None:
    print (f"name: {user.name} add email: {user.email}")

# update

# user = sessio_local.query(User).filter_by(name="bat").first()
# user.name = "batman"
# sessio_local.commit()

# delete

user = sessio_local.query(User).filter_by(name="bat").first()
# if user != None:
#     sessio_local.delete (user)
#     sessio_local.commit()

# if user !=None:
#     sessio_local.delete(user)
#     sessio_local.commit()

if user != None:
    sessio_local.delete(user)
    sessio_local.commit()