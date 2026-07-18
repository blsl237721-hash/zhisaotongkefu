from db.database import engine, Base
from db.models import User, ChatSession, ChatMessage

def init_db():
    # 这会根据上面的类创建表，如果表已存在则不会覆盖
    Base.metadata.create_all(bind=engine)
    print("数据库表结构同步完成")

if __name__ == "__main__":
    init_db()