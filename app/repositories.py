from sqlalchemy.orm import Session
from .models import User, Order

class UserRepository:
    def __init__(self, session: Session):
        self.session = session
    def get_by_id(self, user_id: int) -> User | None:
        return self.session.get(User, user_id)
    def get_by_email(self, email: str) -> User | None:
        return self.session.query(User).filter(User.email == email).first()
    def add(self, user: User):
        self.session.add(user)

class OrderRepository:
    def __init__(self, session: Session):
        self.session = session
    def add(self, order: Order):
        self.session.add(order)