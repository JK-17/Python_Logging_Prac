import logging
import logging.config

logging.config.fileConfig("logging.conf")
logger = logging.getLogger("simpleExample")
logger.error("fileConfig 로깅 테스트")
