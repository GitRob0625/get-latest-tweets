import os
import tweepy
from dotenv import load_dotenv

# --- 環境変数読み込み ---
load_dotenv()
API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")
ACCESS_SECRET = os.getenv("ACCESS_SECRET")
BEARER_TOKEN = os.getenv("BEARER_TOKEN")

# --- Tweepy クライアント作成 ---
try:
    # OAuth 1.0a で API v1.1 用
    auth = tweepy.OAuthHandler(API_KEY, API_SECRET)
    auth.set_access_token(ACCESS_TOKEN, ACCESS_SECRET)
    api = tweepy.API(auth)

    # API v2 用クライアント
    client = tweepy.Client(
        bearer_token=BEARER_TOKEN,
        consumer_key=API_KEY,
        consumer_secret=API_SECRET,
        access_token=ACCESS_TOKEN,
        access_token_secret=ACCESS_SECRET
    )

    # --- 認証確認 ---
    user = api.verify_credentials()
    if user:
        print("✅ 認証成功！")
        print(f"ユーザー名: {user.screen_name}")
        print(f"ユーザーID: {user.id}")
    else:
        print("❌ 認証失敗")

except Exception as e:
    print("❌ 認証エラー:", e)

