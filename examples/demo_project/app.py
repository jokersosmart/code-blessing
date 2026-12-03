"""示範用的待祝福程式碼：裡面故意留了幾個常見的坑。

這份檔案只用來展示 bless.py 會掃到什麼，不是可以直接拿去跑的程式。
"""

import json
import os
import time

# TODO: 把這段搬到設定檔
API_KEY = "demo-key-do-not-use-0000"
BASE_URL = "https://example.com/api"


def fetch_user(user_id):
    # 真實版本應該要打 API，這裡先回傳假的
    print("fetching", user_id)
    try:
        return {"id": user_id, "name": "demo"}
    except:
        pass


def retry(fn, times=3):
    for i in range(times):
        try:
            return fn()
        except Exception:
            time.sleep(1)
    print("give up")


# def old_fetch_user(user_id):
#     url = BASE_URL + "/users/" + str(user_id)
#     resp = requests.get(url)
#     return resp.json()
#
# def old_retry(fn):
#     while True:
#         try:
#             return fn()
#         except Exception:
#             continue


def save(path, data):
    try:
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(data, fh)
    except:
        pass


if __name__ == "__main__":
    user = fetch_user(42)
    save(os.path.join(os.getcwd(), "out.json"), user)
    print("done")
