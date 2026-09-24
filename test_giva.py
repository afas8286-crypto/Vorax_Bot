from giva.core.tone import ToneEngine, Tone
from giva.core.welcome import WelcomeService
from giva.core.router import CommandRouter
from giva.adapters.bale_adapter import BaleAdapter

def test_tone_mapping():
    tone = ToneEngine()
    assert tone.choose('security') == Tone.SECURITY
    assert tone.choose('welcome') == Tone.PLAYFUL

def test_welcome_contains_name_and_brand():
    msg = WelcomeService(ToneEngine(seed=1)).render('اسماعیل')
    assert 'اسماعیل' in msg
    assert '◈GIVA◈' in msg

def test_router():
    router = CommandRouter()
    assert router.route('/start') == 'start'
    assert router.route('راهنما') == 'help'
    assert router.route('hello') == 'unknown'

def test_adapter_normalize():
    msg = BaleAdapter().normalize({'user_id': 12, 'display_name': 'Ali', 'text': '/start'})
    assert msg.user_id == '12'
    assert msg.text == '/start'
