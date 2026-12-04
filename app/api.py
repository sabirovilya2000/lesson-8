from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from decimal import Decimal
from .db import SessionLocal
from .service import create_order
from .notifications import notify_user
from pydantic import BaseModel

app = FastAPI()

def get_session():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()

class OrderRequest(BaseModel):
    user_id: int
    amount: Decimal

@app.post("/orders", status_code=201)
def create_order_endpoint(req: OrderRequest, session: Session = Depends(get_session)):
    try:
        order = create_order(session, req.user_id, req.amount)
        user = order.user
        notify_user(user.email, f"Order created for {order.amount}")
        return {"id": order.id, "amount": order.amount}
    except LookupError:
        raise HTTPException(status_code=404, detail="User not found")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))