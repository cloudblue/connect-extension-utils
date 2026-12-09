from sqlalchemy.orm import scoped_session

from connect_extension_utils.testing.database import Session
from tests.database import MyModel


def test_session():
    assert isinstance(Session, scoped_session)


def test_session_rollback(dbsession):
    dbsession.add(MyModel(id="MOD-000-000-001", name="name"))
    dbsession.flush()
    dbsession.rollback()

    assert dbsession.query(MyModel).count() == 0


def test_session_after_rollback(dbsession):
    dbsession.add(MyModel(id="MOD-000-000-001", name="name"))
    dbsession.commit()

    assert dbsession.query(MyModel).count() == 1
