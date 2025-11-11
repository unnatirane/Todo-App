from sqlalchemy import create_engine #creates the actual connection to the database.
from sqlalchemy.orm import sessionmaker #creates a database session, which is how you talk to the database (add, query, update, delete data).
from sqlalchemy.ext.declarative import declarative_base #used to define your ORM models

SQLALCHEMY_DATABASE_URI = 'sqlite:///./todosapp.db'

engine = create_engine(SQLALCHEMY_DATABASE_URI , connect_args={'check_same_thread': False}) #Without this, SQLite would throw errors when accessed by multiple threads.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) #autocommit=False → you control when to commit changes manually.
#autoflush=False → SQLAlchemy won’t automatically push changes to the DB until you explicitly commit.
#bind=engine → the session uses the database engine you created above.
Base = declarative_base()