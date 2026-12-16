from log_level import LogLevel

import time

class LogMsg:

    def __init__(self,level:LogLevel,txt):
        self._level = level
        self._text = txt
        self._time = time.time()

    def format(self):
        return f"{self._time}:  [{self._level.name}] : {self._text}"
        