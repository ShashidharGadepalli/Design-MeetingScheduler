from abc import ABC,abstractmethod
from log_msg import LogMsg

class Appender(ABC):

    @abstractmethod
    def write(self,msg:LogMsg):
        pass

class ConsoleAppender(Appender):

    def write(self, msg:LogMsg): 
        print(msg.format())

class FileAppender(Appender):

    def __init__(self,path):
        self._path = path

    def write(self, msg:LogMsg):
        with open(self._path,"a") as f:
            f.write(msg.format()+"\n")

