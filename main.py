from .config import Settings
from .storage.db import Database
from .core.welcome import WelcomeService
from .core.router import CommandRouter


def run_demo():
    settings = Settings()
    db = Database(settings.db_path)
    welcome = WelcomeService()
    router = CommandRouter()
    print('GIVA demo ready')
    print(welcome.render('دوست'))
    print('route(/start)=', router.route('/start'))
    db.close()

if __name__ == '__main__':
    run_demo()
