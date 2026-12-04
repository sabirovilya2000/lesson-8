from decimal import Decimal
from sqlalchemy.orm import Session
from .repositories import UserRepository, OrderRepository
from .models import Order

def create_order(session: Session, user_id: int, amount: Decimal) -> Order:
    user_repo = UserRepository(session)
    order_repo = OrderRepository(session)
    
    user = user_repo.get_by_id(user_id)
    if not user:
        raise LookupError("User not found")
    if amount <= 0:
        raise ValueError("Amount must be positive")
    if user.balance < amount:
        raise ValueError("Insufficient funds")
        
    user.balance -= amount
    order = Order(user_id=user.id, amount=amount, status="pending")
    order_repo.add(order)
    session.commit()
    return order