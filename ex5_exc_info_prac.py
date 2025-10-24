import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

try:
    my_list = [16, 18]
    value = my_list[19]
except IndexError as e:
    logging.error("인덱스 오류 발생 (exc_info 포함)", exc_info=True)