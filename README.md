# 🪵 Python Logging 연습 REPO

이 저장소는 **Python의 `logging` 모듈**을 단계적으로 학습하기 위한 실습 예제 코드 모음입니다.  
기본 사용법부터 고급 설정(`Handler`, `Formatter`, `RotatingFileHandler`, `dictConfig` 등)까지  
**하나씩 따라하며 이해할 수 있도록 구성**되어 있습니다.

---
## 📁 폴더 구성

| 파일명                                                  | 설명 |
|:-----------------------------------------------------|:--|
| `ex1_logging.py`                                     | 기본 로깅 동작 (기본 레벨: WARNING) |
| `ex2_changelogging.py`                               | `basicConfig`로 레벨, 포맷, 날짜 포맷 지정 |
| `ex3_getLogger.[app, helper].py`                     | 모듈별 로거 사용 예시 (`logging.getLogger(__name__)`) |
| `ex3_getLogger.propagate_prac.py`                    | 로깅 전파(propagate) 제어 |
| `ex4_handlers.py`                                    | 여러 `Handler` 사용 (콘솔 + 파일) |
| `ex5_exc_info_prac.py`                               | 예외 발생 시 스택 추적 로그 (`exc_info=True`) |
| `ex6_rotating_handler.rotating_file_handler.py`      | 크기 기반 로그 로테이션 (`RotatingFileHandler`) |
| `ex6_rotating_handler.time_ratation_file_handler.py` | 시간 기반 로그 로테이션 (`TimedRotatingFileHandler`) |
| `ex7_conf_outside.dict_conf_prac.py`                 | 고급 설정: `dictConfig` 기반 구성 |

---

## 🧩 로깅 레벨 요약

| 레벨 이름 | 심각도 | 설명 |
|:--|:--|:--|
| `DEBUG` | 가장 낮음 | 상세 정보, 주로 개발 중 사용 |
| `INFO` | 보통 | 프로그램이 정상 작동함을 알림 |
| `WARNING` | 보통 | 예상치 못한 상황, 기능은 정상 작동 |
| `ERROR` | 높음 | 일부 기능 실패 |
| `CRITICAL` | 가장 높음 | 프로그램이 계속 실행 불가한 심각한 오류 |

> 💡 기본 로그 레벨은 `WARNING`이며, `basicConfig(level=logging.DEBUG)` 로 변경 가능

---

## 🚀 실행 방법

모든 예제는 **독립적으로 실행 가능**합니다.  
원하는 예제 파일을 선택하여 직접 실행하면 됩니다.

```bash
# 1️⃣ 저장소 클론
git clone https://github.com/<your-username>/Python-Logging-Prac.git
cd Python-Logging-Prac

# 2️⃣ 예제 실행 (예: basicConfig 실습)
python ex1_logging.py
```

|  단계 | 주요 개념         | 키포인트                                       |
| :-: | :------------ | :----------------------------------------- |
| 1️⃣ | 기본 로깅 시작      | 아무 설정 없을 시 WARNING 이상만 출력                  |
| 2️⃣ | `basicConfig` | 레벨/포맷/날짜 설정                                |
| 3️⃣ | 모듈별 로거        | `getLogger(__name__)` 로 모듈 단위 로깅           |
| 4️⃣ | 전파 제어         | `propagate=False` 로 루트 중복 방지               |
| 5️⃣ | 핸들러 분리        | 콘솔/파일 등 출력 대상 분리                           |
| 6️⃣ | 예외 로깅         | `exc_info=True` 로 스택 추적 포함                 |
| 7️⃣ | 파일 로테이션(크기)   | `RotatingFileHandler` 로 로그 크기 제한           |
| 8️⃣ | 파일 로테이션(시간)   | `TimedRotatingFileHandler` 로 일정 주기마다 파일 교체 |
| 9️⃣ | 고급 설정         | `dictConfig` 로 구조적 설정 관리                   |



### 🧠 참고 자료
#### 📘 공식 문서: Python Logging HOWTO : https://docs.python.org/3/howto/logging.html
#### 📗 Logging Cookbook : https://docs.python.org/3/howto/logging-cookbook.html
#### 📙 logging.handlers — Logging handlers : https://docs.python.org/3/library/logging.handlers.html
