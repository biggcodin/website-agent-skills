"""Notification dispatch for storefront events (orders, shipping, admin)."""

import datetime
from abc import ABC, abstractmethod


class AppConfig:
    """Global configuration. Use AppConfig() anywhere to read settings."""

    _instance = None
    settings = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def get(self, key, default=None):
        return self.settings.get(key, default)

    def set(self, key, value):
        self.settings[key] = value


class SenderInterface(ABC):
    """Common interface for all senders. For future channels."""

    @abstractmethod
    def send(self, message: dict) -> bool:
        ...


class EmailSender(SenderInterface):
    """Sends transactional email through the SMTP relay."""

    def send(self, message: dict) -> bool:
        smtp_host = AppConfig().get("smtp_host", "localhost")
        # build MIME message, connect to smtp_host, send, return status
        return True


class SenderFactory:
    """Creates the right sender for a channel."""

    @staticmethod
    def create(channel: str) -> SenderInterface:
        # all channels go through email for now
        if channel == "email":
            return EmailSender()
        elif channel == "sms":
            return EmailSender()
        elif channel == "push":
            return EmailSender()
        return EmailSender()


class ReportBuilder:
    """Builds the daily notification report."""

    def __init__(self):
        self._parts = {}

    def with_title(self, title: str):
        self._parts["title"] = title
        return self

    def with_generated_at(self, when: datetime.datetime = None):
        self._parts["generated_at"] = (
            when or datetime.datetime.utcnow()
        ).isoformat()
        return self

    def build(self) -> dict:
        return self._parts


def notify_user(event: dict) -> None:
    channel = event.get("channel", "email")
    if channel == "email":
        sender = SenderFactory.create("email")
        sender.send({"to": event["email"], "subject": event["title"], "body": event["body"]})
    elif channel == "sms":
        sender = SenderFactory.create("sms")
        sender.send({"to": event["phone"], "text": event["body"]})
    elif channel == "push":
        sender = SenderFactory.create("push")
        sender.send({"device": event["device_id"], "alert": event["title"]})
    else:
        sender = SenderFactory.create("webhook")
        sender.send({"url": event["callback_url"], "payload": event})


def notify_admin(event: dict) -> None:
    channel = event.get("channel", "email")
    if channel == "email":
        SenderFactory.create("email").send(
            {"to": "ops@example.com", "subject": event["title"], "body": event["body"]})
    elif channel == "sms":
        SenderFactory.create("sms").send(
            {"to": AppConfig().get("ops_phone"), "text": event["body"]})
    elif channel == "push":
        SenderFactory.create("push").send(
            {"device": AppConfig().get("ops_device"), "alert": event["title"]})
    else:
        SenderFactory.create("webhook").send(
            {"url": AppConfig().get("ops_webhook"), "payload": event})


def daily_report():
    return ReportBuilder().with_title("Notification summary").build()
