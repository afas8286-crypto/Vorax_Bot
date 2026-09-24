from dataclasses import dataclass
from typing import Protocol

@dataclass(frozen=True)
class IncomingMessage:
    user_id: str
    display_name: str
    text: str
    chat_id: str | None = None

class BaleTransport(Protocol):
    def send_text(self, chat_id: str, text: str) -> None: ...

class BaleAdapter:
    """Boundary only. Add official Bale HTTP/webhook/polling details here later."""
    def __init__(self, transport: BaleTransport | None = None):
        self.transport = transport

    def normalize(self, raw: dict) -> IncomingMessage:
        return IncomingMessage(
            user_id=str(raw.get('user_id', 'unknown')),
            display_name=str(raw.get('display_name', 'کاربر')),
            text=str(raw.get('text', '')),
            chat_id=raw.get('chat_id'),
        )

    def send(self, chat_id: str, text: str) -> None:
        if not self.transport:
            raise RuntimeError('Bale transport is not configured yet')
        self.transport.send_text(chat_id, text)
