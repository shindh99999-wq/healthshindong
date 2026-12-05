"""IndexNow 알림: 사이트가 바뀌면 빙(Bing)·네이버·얀덱스에 '새로 읽어가 주세요'라고 바로 알림.
ChatGPT 검색·Copilot은 빙 색인을 쓰므로, 빙에 빨리 반영될수록 AI 답변에도 빨리 반영됩니다.
키 파일(4d5d00d3a8962a2a9d207415454c6dd0.txt)은 저장소 맨 위에 있어야 하니 지우지 마세요.
"""
import json, re, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOST = "www.healthshindong.com"
KEY = "4d5d00d3a8962a2a9d207415454c6dd0"

urls = re.findall(r"<loc>(.*?)</loc>", (ROOT / "sitemap.xml").read_text(encoding="utf-8"))
urls += [f"https://{HOST}/llms.txt"]
body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt", "urlList": urls}).encode()
for endpoint in ["https://api.indexnow.org/indexnow", "https://searchadvisor.naver.com/indexnow"]:
    req = urllib.request.Request(endpoint, data=body, headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(endpoint, r.status)
    except Exception as e:  # 알림 실패해도 사이트에는 영향 없음
        print(endpoint, "실패:", e)
