from dataclasses import dataclass
from enum import Enum
import random

class Tone(str, Enum):
    FRIENDLY = 'friendly'
    PLAYFUL = 'playful'
    SERIOUS = 'serious'
    SECURITY = 'security'

@dataclass
class ToneEngine:
    seed: int = 7

    def __post_init__(self):
        self.rng = random.Random(self.seed)
        self.used = set()

    def choose(self, context: str) -> Tone:
        mapping = {
            'welcome': Tone.PLAYFUL,
            'game': Tone.PLAYFUL,
            'help': Tone.FRIENDLY,
            'warning': Tone.SERIOUS,
            'security': Tone.SECURITY,
            'ban': Tone.SERIOUS,
            'owner': Tone.PLAYFUL,
        }
        return mapping.get(context, Tone.FRIENDLY)

    def pick(self, key: str, phrases: list[str]) -> str:
        available = [p for p in phrases if p not in self.used]
        if not available:
            self.used.clear()
            available = phrases
        phrase = self.rng.choice(available)
        self.used.add(phrase)
        return phrase
