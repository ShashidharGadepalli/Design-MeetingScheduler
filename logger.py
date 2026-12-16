from log_level import LogLevel
from log_msg import LogMsg
from appenders import Appender

import threading

class Logger:

    def __init__(self,min_level:LogLevel,appenders:list[Appender]):
        self._minlevel = min_level
        self._appenders = appenders
        self._lock = threading.Lock()

    def log(self,lvl,txt):

        if lvl<self._minlevel:
            return 
        msg = LogMsg(lvl,txt)
        with self._lock:
            for appender in self._appenders:

            
                appender.write(msg)

    def debug(self,txt):
        self.log(LogLevel.DEBUG,txt)

    def info(self,txt):
        self.log(LogLevel.INFO,txt)

    def warn(self,txt):
        self.log(LogLevel.WARN,txt)

    def error(self,txt):
        self.log(LogLevel.ERROR,txt)

    