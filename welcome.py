from .tone import ToneEngine

WELCOME = [
    '🤖 سلام {name}! به Gwen Land خوش اومدی؛ فقط لطفاً گروه رو به آتیش نکش 😄',
    '👋 {name} وارد شد! قوانین رو ببین و بعد برو سراغ ماجراجویی 😎',
    '🌌 خوش اومدی {name}! GIVA فعاله؛ اگر کاری داشتی من اینجام.',
]

class WelcomeService:
    def __init__(self, tone: ToneEngine | None = None):
        self.tone = tone or ToneEngine()

    def render(self, name: str) -> str:
        return self.tone.pick('welcome', [p.format(name=name) for p in WELCOME]) + '\n\n📖 قوانین | 🎮 Gwen Land | 🤖 GIVA\n◈GIVA◈'
