import logging
from logging.handlers import RotatingFileHandler

logger = logging.getLogger("rotating_example")
logger.setLevel(logging.DEBUG)

handler = RotatingFileHandler('ex6_rotating_example.log',
                              maxBytes=1024,
                              backupCount=3,
                              encoding='utf-8')

handler.setLevel(logging.DEBUG)
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)

for i in range(1000):
    logger.debug(f"디버그 메시지 {i}")

