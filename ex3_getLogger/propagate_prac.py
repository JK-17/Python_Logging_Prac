import logging

logger = logging.getLogger('propagate_prac')
logger.setLevel(logging.DEBUG)
logger.propagate = False

stream_h = logging.StreamHandler()
stream_h.setLevel(logging.DEBUG)

formatter = logging.Formatter('%(name)s - %(levelname)s - %(message)s')
stream_h.setFormatter(formatter)
logger.addHandler(stream_h)

logger.info('이 메시지는 module 로거에서만 처리되고 루트로 전파 X')