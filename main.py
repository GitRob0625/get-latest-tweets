import os
import tweepy
from googletrans import Translator
import schedule
import time
from dotenv import load_dotenv
from threading import Lock

# --- 環境変数読み込み ---
load_dotenv()
API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")
ACCESS_SECRET = os.getenv("ACCESS_SECRET")
BEARER_TOKEN = os.getenv("BEARER_TOKEN")

# --- Tweepy クライアント ---
auth = tweepy.OAuthHandler(API_KEY, API_SECRET)
auth.set_access_token(ACCESS_TOKEN, ACCESS_SECRET)
api = tweepy.API(auth)

client = tweepy.Client(
    bearer_token=BEARER_TOKEN,
    consumer_key=API_KEY,
    consumer_secret=API_SECRET,
    access_token=ACCESS_TOKEN,
    access_token_secret=ACCESS_SECRET
)

translator = Translator()
lock = Lock()  # 処理中重複防止

# --- 最新ツイート取得＆翻訳 ---
def fetch_and_translate_tweets():
    if not lock.acquire(blocking=False):
        # 前回の処理がまだ終わっている場合はスキップ
        print("前回の処理がまだ実行中。スキップします。")
        return

    try:
        me = client.get_me().data
        following_response = client.get_users_following(me.id, max_results=100)
        following_users = following_response.data if following_response.data else []

        for user in following_users:
            tweets_response = client.get_users_tweets(user.id, max_results=5)
            if not tweets_response.data:
                continue

            for tweet in tweets_response.data:
                text = tweet.text
                translated = translator.translate(text, dest="ja").text
                print(f"\n@{user.username}: {text}")
                print(f"翻訳: {translated}")

    except Exception as e:
        print("エラー:", e)
    finally:
        lock.release()

# --- スケジュール設定（1分ごと） ---
schedule.every(1).minutes.do(fetch_and_translate_tweets)

print("自動更新開始（Ctrl+Cで停止）")
while True:
    schedule.run_pending()
    time.sleep(10)

