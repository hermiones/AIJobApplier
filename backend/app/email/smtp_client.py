"""SMTP email client fallback implementation."""

import smtplib
from email.message import EmailMessage
from typing import Optional

from app.core.config import settings
from app.exceptions import EmailServiceException


class SMTPClient:
    """SMTP client for sending emails."""

    def __init__(self) -> None:
        self.server = settings.smtp_server
        self.port = settings.smtp_port
        self.username = settings.smtp_user
        self.password = settings.smtp_password
        if not all([self.server, self.username, self.password]):
            raise EmailServiceException("SMTP server is not fully configured")

    async def send_email(
        self,
        recipient: str,
        subject: str,
        body: str,
        sender: Optional[str] = None,
        sender_name: Optional[str] = None,
    ) -> bool:
        """Send an email over SMTP."""
        try:
            sender_address = sender or settings.sender_email
            display_name = sender_name or settings.sender_name
            msg = EmailMessage()
            msg["Subject"] = subject
            msg["From"] = f"{display_name} <{sender_address}>"
            msg["To"] = recipient
            msg.set_content(body)

            with smtplib.SMTP(self.server, self.port) as client:
                client.starttls()
                client.login(self.username, self.password)
                client.send_message(msg)
            return True
        except Exception as exc:
            raise EmailServiceException(f"SMTP send failed: {exc}") from exc
