import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

# 加载 .env 文件
load_dotenv()

# 从环境变量中读取
user = os.getenv("USER")
password = os.getenv("PASSWORD")
host = "localhost"
port = "5432"
db_name = "postgres"

DATABASE_URL = f"postgresql://{user}:{password}@{host}:{port}/{db_name}"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()