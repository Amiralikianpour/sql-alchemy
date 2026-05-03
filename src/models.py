from sqlalchemy import Column, Integer, String, ForeignKey, create_engine
from sqlalchemy.orm import relationship, declarative_base, sessionmaker

Base = declarative_base()
engin = create_engine ("sqlite:///User_Post.db")
Session = sessionmaker(bind=engin)
session_local = Session()

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column (String)
    email = Column(String)

    posts = relationship("Post", back_populates="auther")

class Post(Base):
    __tablename__ = "posts"
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    content = Column (String)
    user_id = Column (Integer, ForeignKey("users.id"))

    auther = relationship ("User", back_populates="posts")


Base.metadata.create_all(engin)


user1 = User(name="ali ahmadi", email="ahmad@gamil.com")
# # user2 = User(name="ali", email="ali@gamil.com")

session_local.add(user1)

# post1 = Post(title="title1", content="test", user_id=1)
# post2 = Post(title="title2", content="test2", user_id=1)

# session_local.add (post1)
# session_local.add (post2)

# session_local.commit()

# user = session_local.query(User).filter_by(name="ali ahmadi").first()
# print (f"username: {user.name}")
# print (f"username: {user.email}")
# print (f"username: {user.posts}")

print ('*'*30)
post1 = session_local.query(Post).filter_by (title="title1").first()

print (f"{post1.auther.name}")