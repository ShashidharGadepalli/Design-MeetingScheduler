from log_level import LogLevel
from appenders import ConsoleAppender, FileAppender

from logger import Logger

logger = Logger(LogLevel.INFO,[ConsoleAppender(),FileAppender("app.txt")])

logger.info("APP login intialzierd")
logger.warn(" Server might Crash")
logger.error("Server crashed")