import pytest
from decimal import Decimal
from app.service import create_order
from app.models import User, Order

@pytest.mark.integration
def test_create_order_real_db(session, user):
    order = create_order(session, user.id, Decimal("50.00"))
    
    db_user = session.get(User, user.id)
    db_order = session.query(Order).first()
    
    assert db_user.balance == Decimal("50.00")
    assert db_order is not None
    assert db_order.amount == Decimal("50.00")