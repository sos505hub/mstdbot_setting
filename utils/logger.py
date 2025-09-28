import logging
import os

# 로그 디렉토리 생성
LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

# 로거 설정
logger = logging.getLogger("mastodon_bot")
logger.setLevel(logging.INFO)

# 파일 핸들러
file_handler = logging.FileHandler(os.path.join(LOG_DIR, "bot.log"), encoding="utf-8")
file_handler.setLevel(logging.ERROR)

# 콘솔 핸들러 (선택)
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

# 포맷 지정
formatter = logging.Formatter(
    "%(asctime)s [%(levelname)s] %(name)s - %(message)s"
)
file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

# 중복 핸들러 방지
if not logger.handlers:
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)