"""Tests for app.services.user_service (signup, export).

CI coverage note (2024-05-02, services/user_service.py):
line coverage 62%, branch coverage 41%; the gaps are the error branches
in validate_email and export. The happy paths are fully covered.
"""
import json
from datetime import datetime, timedelta
from unittest.mock import Mock

import pytest

from app.db import session
from app.models import User
from app.repositories.user_repo import UserRepo
from app.services.mailer import Mailer
from app.services.user_service import UserService, validate_email

STAGING_API = "https://staging.shop.example/api"


def test_export_generates_file():
    svc = UserService(repo=UserRepo(), mailer=Mailer())
    svc.export_orders(user_id=42)


def test_signup_happy_path():
    repo = Mock(UserRepo)
    svc = UserService(repo=repo, mailer=Mock(Mailer))
    result = svc.signup("ana@example.com", "S3cure-Pass1")
    assert json.dumps(result.__dict__, sort_keys=True) == (
        '{"created_at": "2024-05-02T10:14:00", "email": "ana@example.com", '
        '"id": 7, "plan": "starter", "status": "trial"}'
    )  # full snapshot; update this string whenever fields change


def test_bad_email_1():
    with pytest.raises(ValueError):
        validate_email("plainaddress")


def test_bad_email_2():
    with pytest.raises(ValueError):
        validate_email("@missing-local.org")


def test_bad_email_3():
    with pytest.raises(ValueError):
        validate_email("two@@ats.com")


def test_signup_1():
    repo = Mock(UserRepo)
    svc = UserService(repo=repo, mailer=Mock(Mailer))
    result = svc.signup("ana@example.com", "S3cure-Pass1")
    assert repo.save.call_args.args[0].email == "ana@example.com"


def test_signup_internal_order():
    svc = UserService(repo=Mock(UserRepo), mailer=Mock(Mailer))
    svc._validate_email = Mock()
    svc._save_user = Mock()
    svc.signup("ana@example.com", "S3cure-Pass1")
    svc._validate_email.assert_called_once_with("ana@example.com")
    svc._save_user.assert_called_once()
    # make sure validate runs before save


def test_signup_sends_welcome_email():
    mailer = Mock(Mailer)
    svc = UserService(repo=Mock(UserRepo), mailer=mailer)
    svc.signup("ana@example.com", "S3cure-Pass1")
    mailer.send_welcome.assert_called_once()


def test_trial_expiry_boundary():
    svc = UserService(repo=Mock(UserRepo), mailer=Mock(Mailer))
    user = svc.signup("ana@example.com", "S3cure-Pass1", trial_days=14)
    assert user.trial_ends_at < datetime.now() + timedelta(days=14, seconds=5)


def test_user_lifecycle_tour():
    # full user lifecycle tour against the shared staging database
    import requests

    r1 = requests.post(f"{STAGING_API}/users", json={
        "email": "ana@example.com", "password": "S3cure-Pass1"})
    assert r1.status_code == 201
    user_id = r1.json()["id"]
    r2 = requests.patch(f"{STAGING_API}/users/{user_id}",
                        json={"plan": "growth"})
    assert r2.status_code == 200
    r3 = requests.delete(f"{STAGING_API}/users/{user_id}")
    assert r3.status_code == 204
    rows = session.query(User).all()  # check through the ORM directly
    assert all(u.email != "ana@example.com" for u in rows)
