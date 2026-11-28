import pytest

from agents_usage.settings import load_settings


@pytest.mark.critical
def test_repr_hides_database_url(monkeypatch):
    monkeypatch.setenv("USAGE_DATABASE_URL", "postgresql://user:pw@host/db")
    assert "postgresql://user:pw@host/db" not in repr(load_settings())
