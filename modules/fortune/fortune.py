import gspread
from gsheet_client import get_dataframe
from utils.logger import logger

def get_fortune(username: str) -> str:
    try:
        fortunes = get_dataframe("fortunes")  # [{ 'text': '대길!...'}, {...}]
    except gspread.exceptions.WorksheetNotFound as e:
        logger.error(f"[Fortune] WorksheetNotFound: {e}", exc_info=True)
        return f"{username}의 운세 데이터를 찾을 수 없습니다. 운영진에게 문의 바랍니다."
    except Exception as e:
        logger.error(f"[Fortune] Unexpected error: {e}", exc_info=True)
        return f"{username}의 운세를 불러오는 중 문제가 발생했습니다. 운영진에게 문의 바랍니다. [{e.__class__.__name__}]"
    
    if fortunes.empty:
        logger.warning("[Fortune] fortunes 시트가 비어 있습니다.")
        return f"{username}의 운세 데이터가 비어 있습니다. 운영진에게 문의 바랍니다."

    # 운세 실행
    try: 
        choice = fortunes.sample(1).iloc[0] 
        return f"오늘 {username}의 운세는 <{choice['name']}>입니다."
    except KeyError as e:
        logger.error(f"[Fortune] Missing column in fortunes sheet: {e}", exc_info=True)
        return f"{username}의 운세 데이터를 읽는 중 오류가 발생했습니다. 운영진에게 문의 바랍니다."
    except Exception as e:
        logger.error(f"[Fortune] Failed to process fortune: {e}", exc_info=True)
        return f"{username}의 운세를 생성하는 중 문제가 발생했습니다. 운영진에게 문의 바랍니다."