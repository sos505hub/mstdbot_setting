from mastodon_client import get_mastodon_client
from mastodon import StreamListener
from gsheet_client import get_worksheet
from modules.shop import get_fortune
import re

###############################################################################
# 키워드별 함수 실행부
###############################################################################
class BotListener(StreamListener):
    def on_notification(self, notification):
        mastodon = get_mastodon_client()

        if notification["type"] == "mention":
            content = notification["status"]["content"]
            userid = notification["account"]["acct"]
            username = notification["account"]["display_name"]
            print(f"[CONTENT] {content}")

            # 멘션 내용 간단 파싱 (HTML 태그 제거)
            text = re.sub(r"<[^>]*>", "", content).strip()
            print(f"[MENTION] {username}({userid}) : {text}")

            # 커맨드 별 기능
            if "운세" in text:
                reply = get_fortune(username)
            elif "상점" in text:
                reply = ">상점"
            elif "전투" in text:
                reply = ">전투"
            else:
                reply = f"올바른 키워드가 아닙니다."

            # 답글 달기
            mastodon.status_post(
                status=f"@{userid} {reply}",
                in_reply_to_id=notification["status"]["id"],
                visibility="private",  # public / unlisted / private 선택 가능
            )

###############################################################################
# 봇 실행부
###############################################################################
def main():
    mastodon = get_mastodon_client()

    # 계정 정보 및 로그인 성공 확인
    me = mastodon.account_verify_credentials()
    print(f"Logged in as: {me['username']}")
    
    print("Listening for notifications... (Ctrl+C to stop)")
    mastodon.stream_user(BotListener())


if __name__ == "__main__":
    main()