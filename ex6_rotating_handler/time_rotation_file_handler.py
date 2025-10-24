import logging
from logging.handlers import TimedRotatingFileHandler
import time

logger = logging.getLogger("time_rotating_file_handler")
logger.setLevel(logging.INFO)

handler = TimedRotatingFileHandler(filename='ex6_time_rotating_file_handler.log',
                                   encoding='utf-8',
                                   when='S',
                                   interval=5,
                                   backupCount=3)

formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)

for i in range(20):
    logger.info(f"타임 로테이트 테스트 {i}")
    time.sleep(1)