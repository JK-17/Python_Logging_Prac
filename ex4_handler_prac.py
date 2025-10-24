import logging

logger = logging.getLogger("example")
logger.setLevel(logging.DEBUG)
logger.propagate = False

# 콘솔 핸들러는 WARNING 이상만 출력
stream_h = logging.StreamHandler()
stream_h.setLevel(logging.WARNING)
stream_h.setFormatter(logging.Formatter('%(name)s - %(levelname)s - %(message)s'))

# 파일 핸들러는 ERROR 이상만 로그 파일에 기록
file_h = logging.FileHandler('error_ex4.log', encoding='utf-8')
file_h.setLevel(logging.ERROR)
file_h.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))


logger.addHandler(file_h)
logger.addHandler(stream_h)

logger.info("정보 메시지 - 어디에도 출력되지 않음")
logger.warning("경고 - 콘솔에 출력")
logger.error("오류 - 콘솔과 error_ex4.log에 기록")
