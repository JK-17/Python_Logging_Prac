import logging
import time

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
)

logging.debug('이제 디버그 메시지가 보여요!')
logging.info('정보메시지도 보여요')
logging.warning('경고 메시지 보여요')