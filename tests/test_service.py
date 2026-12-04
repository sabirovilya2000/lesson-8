import pytest
from decimal import Decimal
from app.service import create_order
from app.models import User

class FakeSession:
    def commit(self):
        pass

class FakeUserRepo:
    def __init__(self, user):
        self.user = user
    def get_by_id(self, user_id):
        if self.user and self.user.id == user_id:
            return self.user
        return None

class FakeOrderRepo:
    def __init__(self):
        self.orders = []
    def add(self, order):
        self.orders.append(order)

@pytest.mark.unit
def test_successful_order_reduces_balance(monkeypatch):
    user = User(id=1, email="a@a.com", balance=Decimal("100.00"))
    fake_user_repo = FakeUserRepo(user)
    fake_order_repo = FakeOrderRepo()

    monkeypatch.setattr("app.service.UserRepository", lambda s: fake_user_repo)
    monkeypatch.setattr("app.service.OrderRepository", lambda s: fake_order_repo)

    create_order(FakeSession(), 1, Decimal("50.00"))
    
    assert user.balance == Decimal("50.00")
    assert len(fake_order_repo.orders) == 1

@pytest.mark.unit
def test_insufficient_funds(monkeypatch):
    user = User(id=1, email="a@a.com", balance=Decimal("10.00"))
    fake_user_repo = FakeUserRepo(user)
    fake_order_repo = FakeOrderRepo()

    monkeypatch.setattr("app.service.UserRepository", lambda s: fake_user_repo)
    monkeypatch.setattr("app.service.OrderRepository", lambda s: fake_order_repo)

    with pytest.raises(ValueError, match="Insufficient funds"):
        create_order(FakeSession(), 1, Decimal("50.00"))
    
    assert user.balance == Decimal("10.00")
    assert len(fake_order_repo.orders) == 0

@pytest.mark.unit
def test_missing_user(monkeypatch):
    fake_user_repo = FakeUserRepo(None)
    fake_order_repo = FakeOrderRepo()

    monkeypatch.setattr("app.service.UserRepository", lambda s: fake_user_repo)
    monkeypatch.setattr("app.service.OrderRepository", lambda s: fake_order_repo)

    with pytest.raises(LookupError):
        create_order(FakeSession(), 99, Decimal("50.00"))

@pytest.mark.unit
@pytest.mark.parametrize("amount", [Decimal("100.00"), Decimal("0.01")])
def test_boundary_amounts_success(monkeypatch, amount):
    user = User(id=1, email="a@a.com", balance=Decimal("100.00"))
    fake_user_repo = FakeUserRepo(user)
    fake_order_repo = FakeOrderRepo()
    monkeypatch.setattr("app.service.UserRepository", lambda s: fake_user_repo)
    monkeypatch.setattr("app.service.OrderRepository", lambda s: fake_order_repo)

    create_order(FakeSession(), 1, amount)
    assert user.balance == Decimal("100.00") - amount