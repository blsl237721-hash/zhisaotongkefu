from db.database import SessionLocal
from db.models import ChatMessage,ChatSession
import bcrypt
from db.models import ChatMessage, ChatSession, User
def save_message(session_id: int, role: str, content: str):

    db = SessionLocal()
    new_message = ChatMessage(session_id=session_id, role=role, content={"text": content})
    db.add(new_message)
    db.commit()
    db.close()


def register_user(username, password):
    """注册用户：将密码哈希后存储"""
    # 1. 生成盐并进行哈希
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    db = SessionLocal()
    new_user = User(username=username, password_hash=hashed_password.decode('utf-8'))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    db.close()
    return new_user


def verify_user(username, password):
    """验证用户：对比哈希值"""
    db = SessionLocal()
    user = db.query(User).filter(User.username == username).first()
    db.close()

    if user:
        # 使用 bcrypt 比对密码
        if bcrypt.checkpw(password.encode('utf-8'), user.password_hash.encode('utf-8')):
            return user  # 验证通过，返回用户对象
    return None  # 验证失败

def get_user_session(user_id: int):
    db = SessionLocal()
    # 查找该用户最近的一个会话，如果没有则新建一个
    session = db.query(ChatSession).filter(ChatSession.user_id == user_id).first()
    if not session:
        session = ChatSession(user_id=user_id, session_name="新对话")
        db.add(session)
        db.commit()
        db.refresh(session)
    db.close()
    return session.id


def fetch_history_messages(session_id: int):
    """从数据库读取该会话的历史聊天记录"""
    db = SessionLocal()
    # 查询该 session_id 下的所有消息，并按时间升序排列
    history = db.query(ChatMessage).filter(ChatMessage.session_id == session_id).order_by(ChatMessage.timestamp).all()
    db.close()

    # 将数据库对象转换为 Streamlit 需要的字典列表格式
    return [{"role": msg.role, "content": msg.content["text"]} for msg in history]