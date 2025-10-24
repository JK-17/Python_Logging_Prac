# dictConfig 예시
import logging
import logging.config

LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "standard": {
            "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "level": "WARNING",
            "formatter": "standard",
            "stream": "ext://sys.stdout"
        },
        "errors_file": {
            "class": "logging.FileHandler",
            "level": "ERROR",
            "formatter": "standard",
            "filename": "dict_error.log",
            "encoding": "utf-8"
        }
    },
    "loggers": {
        "": {  # root logger
            "handlers": ["console", "errors_file"],
            "level": "DEBUG",
            "propagate": False
        },
        "conf_prac": {
            "handlers": ["console", "errors_file"],
            "level": "INFO",
            "propagate": False
        }
    }
}

logging.config.dictConfig(LOGGING_CONFIG)
logger = logging.getLogger("conf_prac")
logger.info("이것은 INFO 메시지(콘솔 핸들러 레벨이 WARNING이라 콘솔엔 안보일 수 있음)")
logger.warning("이것은 WARNING 메시지(콘솔에 출력됩니다)")
logger.error("이것은 ERROR 메시지(콘솔 + dict_error.log에 기록됩니다)")