import dataclasses

import pytest

from sumer import config


def _with_secret(monkeypatch, value):
    monkeypatch.setattr(config, "settings", dataclasses.replace(config.settings, slim_secret=value))


def test_unset_secret_fails_naming_variable(monkeypatch):
    _with_secret(monkeypatch, "")
    with pytest.raises(RuntimeError, match="SLIM_SHARED_SECRET"):
        config.require_slim_secret()


def test_short_secret_fails(monkeypatch):
    _with_secret(monkeypatch, "x" * 31)
    with pytest.raises(RuntimeError, match="at least 32"):
        config.require_slim_secret()


def test_valid_secret_returned(monkeypatch):
    _with_secret(monkeypatch, "y" * 32)
    assert config.require_slim_secret() == "y" * 32
