from urllib.parse import quote_plus
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv
from sqlalchemy.engine import URL
#from urlib.parse import quote_plus
load_dotenv()

engine = create_engine(
    db_url,
    future=True,
    implicit_returning=False
)
sessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base=declarative_base()
