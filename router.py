class CommandRouter:
    def route(self, text: str) -> str:
        text = (text or '').strip().lower()
        if text in {'/start', 'شروع'}:
            return 'start'
        if text in {'/help', 'راهنما'}:
            return 'help'
        if text in {'/giva', 'giva'}:
            return 'giva'
        if text in {'/gwen', 'gwen land', 'گوئن لند'}:
            return 'gwen_land'
        return 'unknown'
