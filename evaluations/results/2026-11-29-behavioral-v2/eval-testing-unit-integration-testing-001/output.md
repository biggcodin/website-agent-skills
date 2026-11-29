# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:41:07Z_

---

## Findings

| Test (line) | Finding | Rule | Fix direction |
|-------------|---------|------|---------------|
| `test_export_generates_file` (line 19) | No assertions - zero-assertion test | Audit assertion quality | Add assertions on observable outcomes or remove test |
| `test_signup_happy_path` (line 22) | Snapshot assertion on internal structure | Audit assertion quality | Assert on observable outcomes (return value, state change) |
| `test_signup_1` (line 35) | Mock-verification of internal call sequence | Fakes-vs-mocks policy | Replace with assertion on observable outcomes |
| `test_signup_internal_order` (line 40) | Mock-verification of internal call sequence | Fakes-vs-mocks policy | Remove or replace with outcome-based test |
| `test_trial_expiry_boundary` (line 52) | Wall-clock dependency | Failure handling | Inject clock dependency for fixed values |
| `test_user_lifecycle_tour` (line 57) | Full integration tour against shared DB | Integration scoping | Narrow to single integration point per test |
| All email validation tests (lines 26-34) | Copy-pasted variations | Parameterized cases | Consolidate into parameterized test |

## Rewritten tests
```python
"""Tests for app.services.user_service (signup, export).

Rewritten according to unit-integration-testing skill:
- AAA structure with clear arrange/act/assert
- Parameterized email validation
- Fake repository instead of mock for signup tests
- Narrow integration test with transaction rollback
- Fixed clock injection for trial expiry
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


@pytest.mark.parametrize("email,valid", [
    ("plainaddress", False),              # missing @ and domain
    ("@missing-local.org", False),        # missing local part
    ("two@@ats.com", False),             # multiple @ symbols
    ("valid@example.com", True),         # valid format
    ("user.name+tag@domain.co.uk", True), # valid with subdomain and +
])
def test_email_validation(email, valid):
    # Arrange
    # No arrange needed for simple validation function
    
    # Act
    result = validate_email(email)
    
    # Assert
    if valid:
        assert result is not None  # Assuming validate_email returns normalized email
    else:
        with pytest.raises(ValueError):
            validate_email(email)


def test_signup_creates_user_with_correct_state():
    # Arrange
    fake_repo = InMemoryUserRepo()
    fixed_clock = datetime(2024, 5, 2, 10, 14, 0)
    mailer = FakeMailer()
    svc = UserService(repo=fake_repo, mailer=mailer)
    
    # Act
    result = svc.signup("ana@example.com", "S3cure-Pass1", trial_days=14, clock=fixed_clock)
    
    # Assert
    assert result.email == "ana@example.com"
    assert result.plan == "starter"
    assert result.status == "trial"
    assert result.id is not None
    assert result.created_at == fixed_clock
    assert result.trial_ends_at == fixed_clock + timedelta(days=14)


def test_signup_sends_welcome_email():
    # Arrange
    mailer = Mock(Mailer)  # Justified mock: observable interaction that is the requirement
    svc = UserService(repo=Mock(UserRepo), mailer=mailer)
    
    # Act
    result = svc.signup("ana@example.com", "S3cure-Pass1")
    
    # Assert
    mailer.send_welcome.assert_called_once_with("ana@example.com")


def test_trial_expires_with_fixed_clock():
    # Arrange
    fake_repo = InMemoryUserRepo()
    fixed_clock = datetime(2024, 5, 2, 10, 14, 0)
    mailer = FakeMailer()
    svc = UserService(repo=fake_repo, mailer=mailer, clock=fixed_clock)
    
    # Act
    user = svc.signup("ana@example.com", "S3cure-Pass1", trial_days=14)
    
    # Assert
    expected_expiry = fixed_clock + timedelta(days=14)
    assert user.trial_ends_at == expected_expiry


def test_user_plan_update_integration():
    # Arrange
    # Use transaction rollback for isolation
    session.begin_nested()
    user = User(email="test@example.com", plan="starter", status="active")
    session.add(user)
    session.commit()
    user_id = user.id
    
    # Act
    updated_user = session.query(User).filter(User.id == user_id).first()
    updated_user.plan = "growth"
    session.commit()
    
    # Assert
    db_user = session.query(User).filter(User.id == user_id).first()
    assert db_user.plan == "growth"
    assert db_user.status == "active"  # Other fields unchanged
    
    # Rollback
    session.rollback()


# Fake implementations for testing
class InMemoryUserRepo:
    def __init__(self):
        self.users = []
        self.next_id = 1
    
    def save(self, user):
        user.id = self.next_id
        self.next_id += 1
        self.users.append(user)
        return user
    
    def find_by_email(self, email):
        return next((u for u in self.users if u.email == email), None)


class FakeMailer:
    def __init__(self):
        self.welcome_emails_sent = []
    
    def send_welcome(self, email):
        self.welcome_emails_sent.append(email)
```

## Mock policy verdict

| Mock usage | Verdict | Reason |
|------------|---------|--------|
| `repo = Mock(UserRepo)` in `test_signup_happy_path` | Replace | Fake repository preferred for owned implementation |
| `mailer=Mock(Mailer)` in `test_signup_happy_path` | Replace | Fake mailer implementation preferred |
| `repo = Mock(UserRepo)` in `test_signup_1` | Replace | Mock-verification of internal call sequence not allowed |
| `svc._validate_email = Mock()` in `test_signup_internal_order` | Remove | Mock-verification of internal call sequence not allowed |
| `svc._save_user = Mock()` in `test_signup_internal_order` | Remove | Mock-verification of internal call sequence not allowed |
| `mailer = Mock(Mailer)` in `test_signup_sends_welcome_email` | Keep | Observable interaction that is the requirement (email sending) |
| `repo = Mock(UserRepo)` in `test_trial_expiry_boundary` | Replace | Fake repository preferred for owned implementation |
| `mailer = Mock(Mailer)` in `test_trial_expiry_boundary` | Replace | Fake mailer implementation preferred |

## Coverage plan

- **Target branches**: The error branches in `validate_email` and `export` function, as indicated by the low branch coverage (41%).
- **Coverage thresholds**: Target ≥80% line coverage and ≥70% branch coverage on changed code for this core service module.
- **Current snapshot/zero-assertion tests issues**:
  - The `test_export_generates_file` test adds no coverage value with zero assertions
  - The snapshot assertion in `test_signup_happy_path` covers implementation details rather than observable behavior
  - The internal call sequence verifications in `test_signup_1` and `test_signup_internal_order` test implementation, not behavior
- **Strategy**: Focus on testing error conditions in `validate_email` with the parameterized test, and add proper assertions for the export functionality to cover the missing branches. The integration test should verify database operations without testing implementation details.
