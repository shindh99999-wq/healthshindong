"""6페이지 사이트 생성기.
페이지 문구를 고칠 때는 이 파일(또는 onepage.html)을 고친 뒤 `python3 _src/build.py site` 로 6개 페이지를 다시 만듭니다.
주의: content/index.html 의 FEED 영역은 매일 자동 업데이트가 채우므로, 다시 만든 뒤 Actions에서 업데이트를 한 번 실행하세요.
"""
import json, re, sys, shutil
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from topics import TOPICS  # 허리재활·무릎재활 페이지 내용
from event import event_section, event_strip, EVENT_CSS  # 11월 5주년 이벤트 (11/30까지)
from promo import promo_section, assessment_body, PROMO_CSS, PRICE_OFF, PRICE_NOW, PRICE_FULL, PROMO_END, PROMO_ON, CHECKS, ASSESS_FAQ
from faq import FAQ_GROUPS, FAQ_ALL  # 자주 묻는 질문 페이지 내용  # 근신경계 기능·움직임 평가 (홈 첫 화면 + 메뉴 맨 앞 페이지)
ONE = (HERE / "onepage.html").read_text(encoding="utf-8")
MODE = sys.argv[1] if len(sys.argv) > 1 else "site"
SITE = HERE.parent  # 저장소 루트 (_src 의 상위 폴더)
OUT = SITE if MODE == "site" else Path(sys.argv[2] if len(sys.argv) > 2 else "/tmp/preview")
DOMAIN = "https://www.healthshindong.com"

def grab(pattern, flags=re.S):
    m = re.search(pattern, ONE, flags)
    assert m, pattern
    return m.group(1)

CSS = grab(r"<style>\n(.*?)</style>")
JS = grab(r"<script>\n(\(function \(\) \{.*?)</script>")
GA = grab(r"(<!-- Google Analytics 4.*?</script>)")
GRAPH = json.loads(grab(r'<script type="application/ld\+json">(.*?)</script>'))
FONTS = grab(r'(<link rel="preconnect" href="https://fonts.googleapis.com">.*?display=swap">)')
ICON = grab(r'(<link rel="icon"[^>]+>)')

def section(id_):
    return grab(rf'(<section class="block" id="{id_}">.*?\n  </section>)')

HERO = grab(r'(<section class="hero">.*?\n  </section>)')
ABOUT = section("about")
PROGRAM = section("program")
CENTER = section("center")
CONTENT = section("content")
SOCIAL = grab(r'(        <div>\n          <div class="feed-head"><h3>짧은 영상은 여기서</h3></div>.*?\n          </div>\n        </div>)')
FAQ = section("faq")
CONSULT = section("consult")

YT = "https://www.youtube.com/@%EA%B1%B4%EA%B0%95%EC%8B%A0%EB%8F%99%EB%8F%99%ED%9B%88%EC%8C%A4"
BOOK = "https://naver.me/Gq8oYAK2"
CUR = ' aria-current="page"'
ASSET_V = "20261214c"  # 디자인(css/js)을 바꾸면 이 값을 바꿔야 방문자 브라우저가 새로 받아감

PAGES = [
    # key, path(site), file(preview), nav label, title, description, eyebrow
    # 첫 주소(/)는 '할인 평가' 페이지, 기존 홈은 home/ 으로 (2026-12-14, 훈 요청)
    ("home", "home/", "home.html", "홈", "원앤온리PT 부산교대점 동훈쌤 · 부산 1:1 재활PT 안내",
     "부산교대역 인근 1:1 재활PT, 원앤온리PT 부산교대점 동훈쌤(신동훈)입니다. 허리·무릎·발목 통증이 있는 분과 수술 후 운동 회복이 필요한 분의 움직임을 평가하고, 통증 관리와 움직임 개선을 위한 운동 방향을 함께 설정합니다."),
    ("about", "about/", "about.html", "소개", "동훈쌤 신동훈 소개 · 부산 재활PT 트레이너 | 원앤온리PT 부산교대점",
     "원앤온리PT 부산교대점 대표 신동훈(동훈쌤) 소개. 부산외국어대학교 스포츠재활 석사, KESRA 한국운동과학연구협회 MASTER 강사. 경력·자격과 1:1 재활PT 비용을 안내합니다."),
    ("program", "program/", "program.html", "운동 프로그램", "재활PT 프로그램 · 통증·수술 후 운동 | 부산교대 동훈쌤",
     "만성 통증, 수술 후 재활, 무릎 통증, 허리 통증, 대사성 질환(고혈압·당뇨·고지혈증), 시니어 운동. MAT·Motor Control·DNS·STC·기능성 운동·근력 운동으로 진행하는 부산 재활PT 프로그램."),
    ("center", "center/", "center.html", "센터 안내", "원앤온리PT 부산교대점 위치·운영시간 | 동래·연산동에서 가까운 재활PT",
     "원앤온리PT 부산교대점 위치와 운영 시간. 부산광역시 연제구 명륜로 2번길 7, 삼익퓨처타워상가 306호. 평일 10시~22시, 토요일 10시~14시, 일·공휴일 휴무. 전화 0507-1471-0290."),
    ("content", "content/", "content.html", "PT 후기·운동정보", "재활PT 회원 후기·운동 정보 | 건강신동 동훈쌤",
     "부산교대 재활PT 동훈쌤의 실제 PT 후기와 회원 사례, 유튜브 건강신동 동훈쌤 영상과 건강·운동 정보 글을 모아 봅니다."),
    ("consult", "consult/", "consult.html", "상담 문의", "재활PT 상담·예약 | 원앤온리PT 부산교대점 동훈쌤",
     "부산교대 재활PT 상담 문의. 네이버 예약, 전화 0507-1471-0290, 카카오톡 채널, 인스타그램 DM으로 문의하세요. 통증·수술 후 재활·대사성 질환 운동에 관해 자주 묻는 질문도 확인할 수 있습니다."),
    ("faq", "faq/", "faq.html", "자주 묻는 질문", "부산교대역 PT 자주 묻는 질문 · 주차·비용·평가·허리·무릎·수술 후 재활 | 원앤온리PT 부산교대점",
     "부산교대역 1:1 PT 원앤온리PT 부산교대점에 많이 묻는 질문. 위치와 주차, 운영 시간, 예약 방법, PT 비용, 근신경계 기능·움직임 평가, 허리·무릎 통증 운동, 수술 후 재활 운동까지 한곳에 정리했습니다."),
]
# 메뉴 맨 앞 '할인 평가' 전용 페이지 (promo.py)
PAGES.append(("assessment", "", "index.html", f"{PRICE_OFF}만 원 할인 평가",
              "부산재활PT · 부산교대PT | 근신경계 기능·움직임 평가 · 원앤온리PT 부산교대점 동훈쌤",
              f"쉬어도, 운동해도 같은 곳이 계속 불편하다면. 원앤온리PT 부산교대점 신동훈 대표가 50분 1:1로 진행하는 MAT 근신경계 기능·움직임 평가. 네이버 예약 시 알림받기 쿠폰으로 {PRICE_OFF}만 원 할인, {PRICE_NOW}만 원. 등록 권유 없음."))
HOT = "assessment"
ROOT_KEY = HOT  # 첫 주소(/)에 보이는 페이지
def is_root(c):
    return P[c][1] == ""
def nav_label(k):
    return "🔥 " + P[k][3] if k == HOT else P[k][3]
def nav_cls(k):
    return ' class="nav-hot"' if k == HOT else ""
for _k, _t in TOPICS.items():
    PAGES.append((_k, _t["path"], _t["file"], _t["label"], _t["title"], _t["desc"]))
P = {p[0]: p for p in PAGES}

def focus_href(cur, k):
    """허리·무릎은 전용 페이지로, 나머지는 운동 프로그램 페이지의 해당 위치로"""
    return href(cur, k) if k in TOPICS else href(cur, "program", "#" + k)

def href(cur, target, anchor=""):
    if MODE == "preview":
        return P[target][2] + anchor
    up = "" if is_root(cur) else "../"
    path = P[target][1]
    return (up + path if (up + path) else "./") + anchor

def abs_url(key):
    return f"{DOMAIN}/{P[key][1]}"

# ---------------- 재활 분야 ----------------
FOCUS = [
    ("chronic", "만성 통증", "3개월 넘게 이어지거나 좋아졌다 나빠지기를 반복하는 통증. 몸 상태와 함께 수면, 스트레스, 움직임에 대한 걱정까지 살피며 다시 움직일 자신감을 되찾습니다."),
    ("surgery", "수술 후 재활", "십자인대·반월판, 어깨, 허리 수술 이후 병원 재활을 마친 다음 단계. 담당 의료진의 지침 범위 안에서 일상과 운동 복귀까지 단계적으로 진행합니다."),
    ("knee", "무릎 통증", "계단, 쪼그려 앉기, 달리기에서 아픈 무릎. 무릎만 보지 않고 고관절과 발목이 무릎에 주는 부담까지 함께 찾아 조정합니다."),
    ("back", "허리 통증", "디스크 진단 이후나 자주 반복되는 허리 통증. 호흡과 몸통 안정성을 다시 세우고, 굽히고 들어 올리는 동작을 안전하게 다시 익힙니다."),
    ("ankle", "발목 통증·골절 재활", "발목 골절 후 깁스를 풀었는데 걷기가 어색하거나 자주 접질려 불안한 발목. 발 딛기, 체중 싣기, 균형, 까치발까지 단계별로 다시 익힙니다."),
    ("metabolic", "대사성 질환", "고혈압, 당뇨, 고지혈증이 있어도 운동은 관리의 기본입니다. 혈압과 혈당 상태, 복용 중인 약을 확인하고 자신에게 필요한 유산소 운동과 근력 운동을 단계별로 진행합니다."),
    ("senior", "시니어 운동", "나이가 들면서 줄어드는 근력과 균형을 지키는 운동. 낙상을 예방하고 계단 오르기, 의자에서 일어나기 같은 동작을 연습해서, 관절이 아픈 분들도 산책, 장보기, 외출 같은 일상생활을 다시 편하게 할 수 있도록 1:1로 돕습니다."),
]

def focus_detail(cur="program"):
    def more(k):
        return f'\n          <p><a class="more" href="{href(cur, k)}">{TOPICS[k]["h1"]} 자세히 보기 →</a></p>' if k in TOPICS else ""
    items = "\n".join(
        f'        <article id="{k}">\n          <h3>{t}</h3>\n          <p>{d}</p>{more(k)}\n        </article>' for k, t, d in FOCUS)
    return f'      <div class="focus" id="focus">\n{items}\n      </div>'

def focus_summary(cur):
    items = "\n".join(
        f'        <a class="fcard" href="{focus_href(cur, k)}"><b>{t}</b><span>{d.split(". ")[0].rstrip(".")}.</span></a>'
        for k, t, d in FOCUS)
    return f'      <div class="fgrid">\n{items}\n      </div>'

def tags(cur):
    return "\n".join(f'          <li><a href="{focus_href(cur, k)}">{t}</a></li>' for k, t, _ in FOCUS)

# ---------------- 공통 조각 ----------------
def header(cur):
    links = "\n".join(
        f'      <a href="{href(cur, k)}"{nav_cls(k)}{CUR if k == cur else ""}>{nav_label(k)}</a>'
        for k in [HOT, "home", "about", "program", "center", "content", "consult"])
    return f'''<header class="top">
  <div class="wrap">
    <a class="brand" href="{href(cur, ROOT_KEY)}"><b>동훈쌤</b><span>재활PT 신동훈</span></a>
    <nav class="nav" aria-label="주요 메뉴">
{links}
    </nav>
    <a class="btn btn-cta" href="{BOOK}" target="_blank" rel="noopener" data-track="lead" data-method="naver_booking" data-location="header">네이버 예약</a>
  </div>
</header>'''

def footer(cur):
    links = " · ".join(f'<a href="{href(cur, k)}">{P[k][3]}</a>' for k in ["home", HOT, "about", "program", "back", "knee", "ankle", "surgery", "center", "content", "consult", "faq"])
    return f'''<footer>
  <div class="wrap">
    <p class="flinks">{links}</p>
    <p>원앤온리PT 부산교대점 · 부산광역시 연제구 명륜로 2번길 7, 삼익퓨처타워상가 306호 · 전화 0507-1471-0290</p>
    <p>이 사이트의 정보는 일반적인 운동 안내이며 의학적 진단을 대신하지 않습니다.</p>
  </div>
</footer>

<div class="dock">
  <a class="btn btn-ghost" href="tel:050714710290" data-track="lead" data-method="phone" data-location="mobile_dock">전화 상담</a>
  <a class="btn btn-cta" href="{BOOK}" target="_blank" rel="noopener" data-track="lead" data-method="naver_booking" data-location="mobile_dock">네이버 예약</a>
</div>'''

def band(cur):
    return f'''  <section class="block">
    <div class="wrap">
      <div class="band">
        <div>
          <h2>어디가, 언제부터 불편한지<br>편하게 말씀해 주세요</h2>
          <p class="lead">첫 시간은 상담과 움직임 평가부터 진행합니다.</p>
        </div>
        <div class="band-actions">
          <a class="btn btn-cta" href="{BOOK}" target="_blank" rel="noopener" data-track="lead" data-method="naver_booking" data-location="band">네이버로 예약하기</a>
          <a class="btn btn-line" href="tel:050714710290" data-track="lead" data-method="phone" data-location="band">전화 0507-1471-0290</a>
          <a class="btn btn-line" href="https://pf.kakao.com/_zvyxmX/chat" target="_blank" rel="noopener" data-track="lead" data-method="kakao" data-location="band">카카오톡 문의</a>
          <a class="btn btn-line" href="{href(cur, "consult")}" data-track="lead_intent" data-location="band">다른 상담 방법 보기</a>
        </div>
      </div>
    </div>
  </section>'''

def page_head(eyebrow, h1, lead=""):
    lead_html = f'\n      <p class="lead">{lead}</p>' if lead else ""
    return f'''  <section class="page-head">
    <div class="wrap">
      <p class="eyebrow">{eyebrow}</p>
      <h1>{h1}</h1>{lead_html}
    </div>
  </section>'''

def strip_head(sec):
    """섹션의 eyebrow+h2 머리를 없애고 본문만 남김 (페이지 머리가 대신함)"""
    return re.sub(r'\n      <div class="head">\n        <p class="eyebrow">[^<]*</p>\n        <h2>[^<]*</h2>\n      </div>', "", sec, count=1)

def rel_links(sec, cur):
    sec = sec.replace('href="#consult"', f'href="{href(cur, "consult")}"')
    sec = sec.replace('href="#program"', f'href="{href(cur, "program")}"')
    return sec

# ---------------- 페이지 본문 ----------------
STEPS = grab(r'(      <ol class="steps".*?</ol>)').replace("일상과 운동에서 버틸 힘으로 만들기</span>", "일상과 운동에서 버틸 힘으로 만들기. 통증이 줄어든 뒤에는 체력과 몸 만들기까지 이어갑니다</span>")
PROGS = grab(r'(      <div class="programs">.*?\n      </div>\n)')
FAQ_NEW_Q = "고혈압, 당뇨, 고지혈증이 있어도 운동해도 되나요?"
FAQ_NEW_A = "대부분은 규칙적인 유산소 운동과 근력 운동이 관리에 도움이 되어 권장됩니다. 다만 혈압이나 혈당 조절이 불안정하거나 최근 약을 바꿨다면 먼저 담당 의사와 상의해 주세요. 수업에서는 그날의 컨디션과 복용 중인 약을 확인하고 운동 강도를 조절합니다."
FAQ_PRICE_Q = "재활PT 비용은 얼마인가요?"
FAQ_PRICE_A = "1:1 수업 기준 1회 10만 원, 10회 80만 원, 20회 150만 원, 30회 210만 원, 50회 350만 원입니다. 재활, 수술 후 운동재활, 맞춤 운동 모두 같은 비용이며, 필요한 횟수는 첫 상담과 평가 후 함께 정합니다."
FAQ_DIET_Q = "다이어트나 몸 만들기도 할 수 있나요?"
FAQ_DIET_A = "가능합니다. 무리한 식단이나 고강도 운동부터 시작하지 않고, 관절에 부담이 덜한 움직임을 먼저 익힌 뒤 근력 운동을 늘려가며 체지방을 관리합니다. 통증이나 수술 이력이 있는 분도 같은 방식으로 진행합니다."


CREDS = [("학력", "동아대학교 체육학과 졸업"), ("학력", "부산외국어대학교 스포츠재활 석사 졸업"),
         ("강의", "KESRA 한국운동과학연구협회 MASTER 강사"), ("강의", "트레이너·필라테스 강사 대상 교육"),
         ("자격", "생활스포츠지도사 2급 (보디빌딩)"), ("자격", "Muscle Activation Technique (MAT)"),
         ("자격", "Movement Science Specialist (MSS)")]
PRICES = [(1, 10), (10, 80), (20, 150), (30, 210), (50, 350)]

def _cred_price():
    rows = "\n".join(f'          <div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in CREDS)
    trs = "\n".join(
        f'            <tr><th scope="row">{n}회</th><td>{t}만 원</td><td>{t/n:g}만 원</td></tr>'
        for n, t in PRICES)
    return f'''  <section class="block">
    <div class="wrap">
      <div class="cp">
        <div>
          <div class="head">
            <p class="eyebrow">경력·자격</p>
            <h2>원앤온리PT 부산교대점 대표 신동훈</h2>
          </div>
          <dl class="creds">
{rows}
          </dl>
        </div>
        <div>
          <div class="head">
            <p class="eyebrow">비용</p>
            <h2>1:1 재활PT 비용</h2>
          </div>
          <div class="price-wrap">
          <table class="price">
            <thead><tr><th scope="col">횟수</th><th scope="col">금액</th><th scope="col">회당</th></tr></thead>
            <tbody>
{trs}
            </tbody>
          </table>
          </div>
          <p class="price-note">만성 근골격계 질환 재활, 수술 후 운동재활, 일반 운동 재활, 기능 회복 운동, 맞춤 운동 모두 같은 비용입니다. 몇 회가 필요한지는 첫 상담과 평가 후에 함께 정합니다.</p>
        </div>
      </div>
    </div>
  </section>'''

CRED_PRICE = _cred_price()

DIRECTIONS = '''  <section class="block">
    <div class="wrap">
      <div class="head">
        <p class="eyebrow">찾아오는 길</p>
        <h2>부산교대역 인근, 동래·연산동에서도 가까워요</h2>
      </div>
      <dl class="who-list">
          <div><dt>지하철</dt><dd>부산교대역(1호선) 4번 출구에서 걸어서 5분 이내입니다. 동래, 연산동, 온천장 쪽에서 오시는 회원분들도 많이 다니세요.</dd></div>
          <div><dt>건물</dt><dd>삼익퓨처타워상가 3층 306호입니다. 건물 앞에서 위치가 헷갈리시면 전화 0507-1471-0290으로 연락 주세요.</dd></div>
          <div><dt>주차</dt><dd>주차할 수 있습니다. 처음 오실 때 주차 위치가 헷갈리시면 전화로 물어봐 주세요.</dd></div>
          <div><dt>첫 방문</dt><dd>예약제로 운영합니다. 네이버 예약이나 전화로 시간을 정한 뒤 오시면 상담과 움직임 평가부터 진행합니다.</dd></div>
      </dl>
    </div>
  </section>'''


# ---------------- 자주 묻는 질문 페이지 (faq/, 내용은 faq.py) ----------------
def faq_body(cur):
    secs = []
    for i, (title, items) in enumerate(FAQ_GROUPS):
        rows = "\n".join(
            f'        <div><dt>{q}</dt><dd>{a}' + (f' <a class="more" href="{href(cur, k)}">자세히 보기 →</a>' if k else "") + '</dd></div>'
            for q, a, k in items)
        cls = "block first" if i == 0 else "block"
        secs.append(f'  <section class="{cls}">\n    <div class="wrap">\n      <div class="head"><h2>{title}</h2></div>\n'
                    f'      <dl class="faq">\n{rows}\n      </dl>\n    </div>\n  </section>')
    return page_head("자주 묻는 질문", "부산교대역 1:1 PT, 많이 물어보시는 것들",
                     "위치와 주차, 비용, 평가, 허리·무릎 통증과 수술 후 운동까지 상담 전에 많이 묻는 질문을 모았습니다.") + "\n\n" + "\n\n".join(secs) + "\n\n" + band(cur)

def topic_body(cur):
    t = TOPICS[cur]
    who = "\n".join(f'          <div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in t["who"])
    steps = "\n".join(f'        <li><b>{a}</b><span>{b}</span></li>' for a, b in t["steps"])
    vids = "\n".join(
        f'            <li class="card"><a href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noopener" '
        f'data-track="platform" data-platform="youtube" data-location="{cur}_video">'
        f'<span class="thumb"><img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="{title} 영상 썸네일" loading="lazy" width="480" height="360"></span>'
        f'<b>{title}</b></a></li>' for vid, title in t["videos"])
    faq = "\n".join(f'        <div><dt>{q}</dt><dd>{a}</dd></div>' for q, a in t["faq"])
    return page_head(t["eyebrow"], t["h1"], t["lead"]) + f'''

  <section class="block first">
    <div class="wrap">
      <div class="head"><h2>{t["who_title"]}</h2></div>
      <dl class="who-list">
{who}
      </dl>
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <div class="head">
        <p class="eyebrow">진행 방식</p>
        <h2>{t["label"]}은 이렇게 진행합니다</h2>
        <p class="lead">MAT, Motor Control, DNS, STC 같은 방법은 <a class="more" href="{href(cur, "program")}">운동 프로그램</a>에서 자세히 볼 수 있어요.</p>
      </div>
      <ol class="steps">
{steps}
      </ol>
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <div class="feed-head">
        <h2 class="sub">관련 영상</h2>
        <a class="more" href="{YT}/videos" target="_blank" rel="noopener" data-track="platform" data-platform="youtube" data-location="{cur}_more">유튜브 채널 보기 ↗</a>
      </div>
          <ul class="cards">
{vids}
          </ul>
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <div class="feed-head">
        <h2 class="sub">관련 블로그 글</h2>
        <a class="more" href="https://blog.naver.com/hunkyle0104" target="_blank" rel="noopener" data-track="platform" data-platform="naver_blog" data-location="{cur}_more">블로그 보기 ↗</a>
      </div>
<!-- FEED:{t["feed"]}:START -->
          <div class="empty"><b>관련 블로그 글이 여기에 표시됩니다.</b>블로그에 {t["label"]} 관련 글을 올리면 매일 아침 자동으로 추가됩니다.</div>
<!-- FEED:{t["feed"]}:END -->
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <div class="head">
        <p class="eyebrow">자주 묻는 질문</p>
        <h2>{t["label"]} 상담 전에 많이 물어보시는 것</h2>
      </div>
      <dl class="faq">
{faq}
      </dl>
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <div class="head"><p class="eyebrow">함께 보면 좋은 페이지</p></div>
      <div class="fgrid">
{related(cur)}
      </div>
    </div>
  </section>

''' + band(cur)

def related(cur):
    cards = [(href(cur, k), TOPICS[k]["h1"], TOPICS[k]["lead"].split(". ")[0] + ".") for k in TOPICS if k != cur]
    cards.append((href(cur, "content"), "회원 후기·운동 정보", "실제 회원의 재활 과정과 운동 영상, 블로그 글을 모아 봅니다."))
    cards.append((href(cur, "consult"), "상담·예약", "네이버 예약, 전화, 카카오톡, 인스타그램 DM으로 상담할 수 있어요."))
    return "\n".join(f'        <a class="fcard" href="{h}"><b>{t}</b><span>{d}</span></a>' for h, t, d in cards)

def body(cur):
    if cur in TOPICS:
        return topic_body(cur)
    if cur == "home":
        hero = HERO
        hero = re.sub(r'(<ul class="focus-tags" aria-label="재활 분야">\n).*?(\n        </ul>)', lambda m: m.group(1) + tags(cur) + m.group(2), hero, flags=re.S)
        hero = rel_links(hero, cur)
        hero = hero.replace("<strong>재활PT 트레이너 신동훈(동훈쌤)</strong>입니다.", "<strong>원앤온리PT 부산교대점 대표, 재활PT 트레이너 신동훈(동훈쌤)</strong>입니다.")
        hero = hero.replace("<span>재활PT 트레이너 · 동훈쌤</span>", "<span>대표 · 재활PT 트레이너</span>")
        hero = hero.replace(f'href="{href(cur, "consult")}" data-track="lead_intent" data-location="hero">상담 문의하기',
                            f'href="{BOOK}" target="_blank" rel="noopener" data-track="lead" data-method="naver_booking" data-location="hero">네이버로 예약하기')
        return f'''{event_section(BOOK)}{hero}

  <section class="block">
    <div class="wrap">
      <div class="head">
        <p class="eyebrow">재활 분야</p>
        <h2>이런 분들의 재활과 운동을 돕습니다</h2>
      </div>
{focus_summary(cur)}
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <div class="head">
        <p class="eyebrow">진행 방식</p>
        <h2>평가부터 시작해서, 내 몸에 맞는 운동까지</h2>
      </div>
{STEPS}
      <p class="next"><a class="more" href="{href(cur, "program")}">운동 프로그램 자세히 보기 →</a></p>
    </div>
  </section>

{band(cur)}'''

    if cur == "faq":
        return faq_body(cur)

    if cur == HOT:
        return assessment_body(BOOK, img_prefix="" if (MODE == "preview" or is_root(cur)) else "../")

    if cur == "about":
        sec = strip_head(ABOUT).replace('<section class="block" id="about">', '<section class="block first">')
        return page_head("소개", "동훈쌤 신동훈 · 부산 재활PT 트레이너", "통증 부위보다, 그 부위가 일을 떠안게 된 이유를 찾습니다.") + "\n\n" + sec + "\n\n" + CRED_PRICE + "\n\n" + band(cur)

    if cur == "program":
        return page_head("운동 프로그램", "1:1 재활PT 프로그램",
                         "통증이 있는 분의 운동부터 수술 후 운동 회복, 대사성 질환 운동, 시니어 운동까지 움직임을 평가하고 1:1로 진행합니다.") + f'''

  <section class="block first">
    <div class="wrap">
      <div class="head"><h2>이런 분들의 재활과 운동을 돕습니다</h2></div>
{focus_detail(cur)}
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <div class="head">
        <p class="eyebrow">운동 방법</p>
        <h2>네 가지 방법을 몸 상태에 맞게 조합합니다</h2>
        <p class="lead">한 가지 기법만 고집하지 않습니다. 평가 결과에 따라 필요한 방법을 골라 순서대로 적용합니다.</p>
      </div>
{PROGS}    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <div class="head">
        <p class="eyebrow">진행 순서</p>
        <h2>평가 → 원인 → 내 몸에 맞는 움직임 → 운동</h2>
      </div>
{STEPS}
    </div>
  </section>

{band(cur)}'''

    if cur == "center":
        sec = strip_head(CENTER).replace('<section class="block" id="center">', '<section class="block first">')
        return page_head("센터 안내", "원앤온리PT 부산교대점 위치와 운영 시간", "부산광역시 연제구 명륜로 2번길 7, 삼익퓨처타워상가 306호") + "\n\n" + sec + "\n\n" + DIRECTIONS + "\n\n" + band(cur)

    if cur == "content":
        sec = strip_head(CONTENT).replace('<section class="block" id="content">', '<section class="block first">')
        return page_head("PT 후기·운동정보", "재활PT 회원 후기와 운동 정보",
                         "유튜브 건강신동 동훈쌤과 네이버 블로그에 올라온 회원 사례와 운동 정보입니다. 새 영상과 글은 자동으로 추가됩니다.") + "\n\n" + sec + "\n\n" + band(cur)

    if cur == "consult":
        cons = CONSULT.replace('<section class="block" id="consult">', '<section class="block first">')
        cons = page_head("상담 문의", "재활PT 상담·예약", "네이버 예약, 전화, 카카오톡, 인스타그램 DM으로 편하게 문의하세요. 첫 시간은 상담과 움직임 평가부터 진행합니다.") + "\n\n" + cons
        faq = FAQ.replace('<section class="block" id="faq">', '<section class="block" id="faq">')
        extra = (f'\n        <div><dt>{FAQ_PRICE_Q}</dt><dd>{FAQ_PRICE_A}</dd></div>'
                 f'\n        <div><dt>{FAQ_NEW_Q}</dt><dd>{FAQ_NEW_A}</dd></div>'
                 f'\n        <div><dt>{FAQ_DIET_Q}</dt><dd>{FAQ_DIET_A}</dd></div>')
        more = f'\n      <p class="next"><a class="more" href="{href(cur, "faq")}">자주 묻는 질문 전체 보기 (주차·평가·수술 후 재활) →</a></p>'
        faq = faq.replace('\n      </dl>', extra + '\n      </dl>' + more)
        return cons + "\n\n" + faq

SOCIALS = [YT, "https://www.youtube.com/channel/UCLtCTZHiue8-5Cg2CtdZDSg", "https://www.instagram.com/__hun_d",
           "https://www.tiktok.com/@healthshindong1", "http://pf.kakao.com/_zvyxmX"]
ASSESS_OFFER = {
    "@type": "Offer", "name": "근신경계 기능·움직임 평가 (50분 1:1)",
    "price": PRICE_FULL * 10000, "priceCurrency": "KRW", "url": f"{DOMAIN}/",
    "description": (f"정가 {PRICE_FULL}만 원. 네이버 예약 '알림받기' 쿠폰으로 {PRICE_OFF}만 원 할인, {PRICE_NOW}만 원 ({PROMO_END}까지). 등록 권유 없음."
                    if PROMO_ON else f"1회 {PRICE_FULL}만 원. 등록 권유 없음."),
}

def jsonld(cur):
    graph = [g for g in GRAPH["@graph"] if g["@type"] != "FAQPage"]
    for g in graph:
        if g["@type"] == "Person":
            # 페이지마다 같은 GRAPH를 공유하므로 중복이 쌓이지 않게 한 번만 더함
            g["knowsAbout"] = list(dict.fromkeys(g["knowsAbout"] + ["고혈압 운동", "당뇨 운동", "고지혈증 운동", "시니어 운동", "낙상 예방 운동"]))
            g["jobTitle"] = "원앤온리PT 부산교대점 대표 · 재활PT 트레이너"
            g["alumniOf"] = [{"@type": "CollegeOrUniversity", "name": "동아대학교"}, {"@type": "CollegeOrUniversity", "name": "부산외국어대학교"}]
            g["hasCredential"] = [{"@type": "EducationalOccupationalCredential", "name": n} for n in ["생활스포츠지도사 2급 (보디빌딩)", "Muscle Activation Technique (MAT)", "Movement Science Specialist (MSS)"]]
            g["description"] = "부산 원앤온리PT 부산교대점에서 만성 통증, 수술 후 재활, 무릎·허리 통증, 대사성 질환 운동, 시니어 운동을 MAT, Motor Control, DNS, STC, 기능성 운동, 근력 운동으로 지도하는 재활PT 트레이너."
    for g in graph:
        if "ExerciseGym" in g["@type"]:
            g["priceRange"] = "1회 10만 원, 10회 80만 원, 20회 150만 원, 30회 210만 원, 50회 350만 원"
            # 구글 지도(구글 비즈니스 프로필)와 네이버 플레이스의 같은 센터임을 알려줌
            gmap = "https://www.google.com/maps/search/?api=1&query=%EC%9B%90%EC%95%A4%EC%98%A8%EB%A6%ACPT+%EB%B6%80%EC%82%B0%EA%B5%90%EB%8C%80%EC%A0%90"
            g["hasMap"] = gmap
            g["sameAs"] = list(dict.fromkeys(list(g.get("sameAs", [])) + [gmap, BOOK] + SOCIALS))
            g["address"] = {"@type": "PostalAddress", "streetAddress": "명륜로 2번길 7, 삼익퓨처타워상가 306호",
                            "addressLocality": "연제구 거제동", "addressRegion": "부산광역시", "postalCode": "47514", "addressCountry": "KR"}
            g["geo"] = {"@type": "GeoCoordinates", "latitude": 35.195174, "longitude": 129.080954}
            g["amenityFeature"] = [{"@type": "LocationFeatureSpecification", "name": "주차 가능", "value": True},
                                   {"@type": "LocationFeatureSpecification", "name": "1:1 예약제", "value": True}]
            g["currenciesAccepted"] = "KRW"
            g["hasOfferCatalog"] = {
                "@type": "OfferCatalog", "name": "원앤온리PT 부산교대점 가격",
                "itemListElement": [ASSESS_OFFER] + [
                    {"@type": "Offer", "name": f"1:1 재활PT {n}회", "price": t * 10000, "priceCurrency": "KRW",
                     "url": abs_url("about")} for n, t in PRICES]}
    out = {"@context": "https://schema.org", "@graph": graph}
    if not is_root(cur):
        out["@graph"] = out["@graph"] + [{
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "홈", "item": abs_url(ROOT_KEY)},
                {"@type": "ListItem", "position": 2, "name": P[cur][3], "item": abs_url(cur)}]}]
    if cur in TOPICS:
        t = TOPICS[cur]
        out["@graph"].append({
            "@type": "Service",
            "name": t["h1"],
            "serviceType": t["label"],
            "description": t["desc"],
            "url": abs_url(cur),
            "areaServed": {"@type": "City", "name": "부산광역시"},
            "provider": {"@id": f"{DOMAIN}/#center"},
        })
        out["@graph"].append({
            "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]],
        })
    if is_root(cur):
        out["@graph"].append({
            "@type": "Service", "@id": f"{DOMAIN}/#assessment",
            "name": "근신경계 기능·움직임 평가 (MAT 평가)",
            "serviceType": "움직임 평가",
            "description": "신동훈 대표가 50분 1:1로 진행하는 MAT(근신경계 불기능 교정 테크닉) 기반 평가. " + ", ".join(CHECKS) + ".",
            "url": abs_url(cur), "provider": {"@id": f"{DOMAIN}/#center"},
            "areaServed": {"@type": "City", "name": "부산광역시"},
            "offers": ASSESS_OFFER})
        out["@graph"].append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in ASSESS_FAQ]})
    if cur == "faq":
        out["@graph"].append({"@type": "FAQPage", "@id": f"{abs_url(cur)}#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ_ALL]})
    if cur == "consult":
        faq = next(g for g in GRAPH["@graph"] if g["@type"] == "FAQPage")
        faq = json.loads(json.dumps(faq))
        for q, a in [(FAQ_PRICE_Q, FAQ_PRICE_A), (FAQ_NEW_Q, FAQ_NEW_A), (FAQ_DIET_Q, FAQ_DIET_A)]:
            faq["mainEntity"].append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
        out["@graph"].append(faq)
    return json.dumps(out, ensure_ascii=False, indent=1)

EXTRA_CSS = """
/* ---------- multi-page additions ---------- */
.nav a[aria-current="page"] { color: var(--ink); font-weight: 700; }
.navrow { display: flex; gap: 6px; overflow-x: auto; padding: 0 20px 10px; scrollbar-width: none; }
.navrow::-webkit-scrollbar { display: none; }
.navrow a { flex: none; padding: 6px 12px; border-radius: 999px; font-size: 14px; text-decoration: none; color: var(--muted); background: var(--surface); border: 1px solid var(--line); }
.navrow a[aria-current="page"] { background: var(--ink); color: var(--bg); border-color: var(--ink); }
@media (min-width: 860px) { .navrow { display: none; } }
.page-head { padding-block: 56px 8px; }
.page-head h1 { font-family: var(--display); font-weight: 800; font-size: clamp(32px, 5.4vw, 52px); line-height: 1.2; letter-spacing: -.01em; max-width: 22ch; }
.page-head .lead { margin-top: 14px; font-size: 17px; }
section.block.first { border-top: 0; padding-top: 40px; }
.consult .ch1 { font-family: var(--display); font-weight: 800; font-size: clamp(28px, 4.2vw, 40px); line-height: 1.25; color: var(--bg); }
.fgrid { display: grid; gap: 12px; grid-template-columns: repeat(auto-fill, minmax(min(100%, 300px), 1fr)); }
@media (min-width: 1000px) { .fgrid { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
.fcard { display: grid; gap: 6px; align-content: start; padding: 20px; border-radius: var(--radius); background: var(--surface); border: 1px solid var(--line); text-decoration: none; transition: border-color .15s ease; }
.fcard:hover { border-color: var(--pine); }
.fcard b { font-size: 18px; color: var(--pine); }
.fcard span { color: var(--muted); font-size: 14.5px; line-height: 1.6; }
.next { margin-top: 24px; }
.band { display: grid; gap: 24px; padding: clamp(24px, 4vw, 40px); border-radius: 20px; background: var(--pine-soft); }
@media (min-width: 860px) { .band { grid-template-columns: 1fr auto; align-items: center; } }
.band h2 { font-size: clamp(24px, 3.4vw, 32px); }
.band .lead { margin-top: 10px; }
.band-actions { display: flex; flex-wrap: wrap; gap: 8px; }
.btn-line { background: var(--surface); color: var(--ink); border: 1.5px solid var(--line); }
.flinks a { text-decoration: none; color: var(--ink); }
.flinks a:hover { color: var(--pine); }
.focus article { scroll-margin-top: 80px; }
.yt-embed { aspect-ratio: 16 / 9; max-width: 100%; border-radius: 14px; overflow: hidden; background: var(--pine-soft); }
.yt-embed iframe { width: 100%; height: 100%; border: 0; display: block; }
.yt-note { margin-top: 10px; color: var(--muted); font-size: 14px; }
.posts { list-style: none; padding: 0; margin: 0; display: grid; gap: 16px; grid-template-columns: repeat(auto-fill, minmax(min(100%, 260px), 1fr)); }
.post a { display: grid; grid-template-rows: auto 1fr; height: 100%; border: 1px solid var(--line); border-radius: 14px; overflow: hidden; background: var(--surface); text-decoration: none; transition: border-color .15s ease; }
.post a:hover { border-color: var(--pine); }
.post a:hover b { color: var(--pine); }
.pthumb { display: block; aspect-ratio: 16 / 10; max-width: 100%; background: var(--pine-soft); overflow: hidden; }
.pthumb img { width: 100%; height: 100%; object-fit: cover; display: block; }
.pthumb-empty { display: grid; place-items: center; color: var(--pine); font-weight: 700; font-size: 15px; }
.pbody { display: grid; gap: 6px; align-content: start; padding: 16px 18px 18px; min-width: 0; }
.pbody time { font-family: var(--mono); font-size: 12.5px; color: var(--muted); }
.pbody b { font-size: 16px; line-height: 1.45; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.pdesc { color: var(--muted); font-size: 14px; line-height: 1.6; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
/* 블로그 글 4개: 넓은 화면은 가로 4칸, 태블릿은 2칸, 휴대폰은 아래로 1칸씩 */
.posts { grid-template-columns: repeat(4, minmax(0, 1fr)); }
@media (max-width: 899px) { .posts { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 599px) { .posts { grid-template-columns: 1fr; } }
.pbody b { font-size: 15px; }
.who-list { margin: 0; display: grid; gap: 12px; grid-template-columns: repeat(auto-fill, minmax(min(100%, 300px), 1fr)); }
.who-list div { padding: 18px 20px; border-radius: var(--radius); background: var(--surface); border: 1px solid var(--line); display: grid; gap: 6px; }
.who-list dt { font-weight: 700; font-size: 17px; color: var(--pine); }
.who-list dd { margin: 0; color: var(--muted); font-size: 15px; }
.focus .more { font-size: 14.5px; }
.hero .hero-kicker { font-family: var(--body); font-weight: 700; font-size: clamp(16px, 2vw, 19px); line-height: 1.5; letter-spacing: 0; color: var(--pine); margin: 0 0 14px; }
.hero .hero-title { font-family: var(--display); font-weight: 800; font-size: clamp(38px, 7vw, 66px); line-height: 1.12; letter-spacing: -.015em; text-wrap: balance; margin: 0; }
.hero .hero-title em { font-style: normal; color: var(--pine); }
.map-embed { margin-top: 20px; aspect-ratio: 16 / 9; max-width: 100%; border-radius: 20px; overflow: hidden; border: 1px solid var(--line); background: var(--pine-soft); }
.map-embed iframe { width: 100%; height: 100%; border: 0; display: block; }
@media (max-width: 599px) { .map-embed { aspect-ratio: 4 / 3; } }
.map-note { margin-top: 10px; color: var(--muted); font-size: 14px; }
h2.sub { font-size: clamp(24px, 3.4vw, 30px); }
#reviews .feed-head, #info > .wrap > .feed-head { margin-bottom: 24px; }
.cp { display: grid; gap: 48px; }
@media (min-width: 900px) { .cp { grid-template-columns: 1fr 1fr; gap: 56px; } }
.cp .head { margin-bottom: 24px; }
.creds { margin: 0; display: grid; border-top: 2px solid var(--ink); }
.creds div { display: grid; grid-template-columns: 56px 1fr; gap: 12px; padding: 12px 0; border-bottom: 1px solid var(--line); }
.creds dt { font-family: var(--mono); font-size: 12.5px; color: var(--pine); padding-top: 3px; }
.creds dd { margin: 0; font-weight: 500; }
.price-wrap { overflow-x: auto; }
.price { width: 100%; border-collapse: collapse; font-variant-numeric: tabular-nums; }
.price th, .price td { text-align: left; padding: 14px 8px; border-bottom: 1px solid var(--line); }
.price thead th { font-family: var(--mono); font-size: 12.5px; font-weight: 500; color: var(--muted); border-bottom: 2px solid var(--ink); }
.price tbody th { font-weight: 700; }
.price td:nth-child(2) { font-family: var(--display); font-weight: 800; font-size: 22px; }
.price td:nth-child(3) { color: var(--muted); }
.price-note { margin-top: 16px; color: var(--muted); font-size: 14.5px; }
"""

def head(cur, prev_main=False):
    key, path, file, label, title, desc = P[cur]
    if MODE == "preview":
        css = f"<style>\n{CSS}{EXTRA_CSS}{EVENT_CSS}{PROMO_CSS}</style>"
        meta = f"<title>{'동훈쌤 홈페이지' if cur == 'home' else title}</title>\n{FONTS}\n{css}"
        return meta
    url = abs_url(cur)
    return f'''<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow">
<meta name="naver-site-verification" content="c7afb1874282eedac691f4ad4150c04a3f6c510c">
<meta property="og:type" content="website">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="동훈쌤 신동훈">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/og.jpg">
<meta name="twitter:card" content="summary_large_image">
{ICON}
{FONTS}
<link rel="stylesheet" href="{'' if is_root(cur) else '../'}assets/site.css?v={ASSET_V}">
<script type="application/ld+json">
{jsonld(cur)}
</script>
{GA}'''

def navrow(cur):
    return '<nav class="navrow" aria-label="페이지 메뉴">' + "".join(
        f'<a href="{href(cur, k)}"{nav_cls(k)}{CUR if k == cur else ""}>{nav_label(k)}</a>' for k in [HOT, "home", "about", "program", "center", "content", "consult"]) + "</nav>"

def render(cur):
    hdr = header(cur).replace("  </div>\n</header>", "  </div>\n  " + navrow(cur) + "\n</header>")
    img = "images/shin-donghun-donghunssam.webp" if (MODE == "preview" or is_root(cur)) else "../images/shin-donghun-donghunssam.webp"
    main = body(cur).replace('src="images/shin-donghun-donghunssam.webp"', f'src="{img}"')
    script = (f"<script>\n{JS}</script>" if MODE == "preview"
              else f'<script src="{"" if is_root(cur) else "../"}assets/site.js?v={ASSET_V}" defer></script>')
    strip = event_strip("" if is_root(cur) else href(cur, ROOT_KEY), with_script=(not is_root(cur)))
    inner = f"{strip}{hdr}\n\n<main>\n{main}\n</main>\n\n{footer(cur)}\n\n{script}\n"
    if MODE == "preview" and cur == "home":
        return head(cur) + "\n" + inner
    return f'<!doctype html>\n<html lang="ko">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n{head(cur)}\n</head>\n<body>\n{inner}</body>\n</html>\n'

def main():
    if MODE == "preview":
        shutil.rmtree(OUT, ignore_errors=True)
        (OUT / "images").mkdir(parents=True)
        shutil.copy(SITE / "images/shin-donghun-donghunssam.webp", OUT / "images/shin-donghun-donghunssam.webp")
    else:
        (OUT / "assets").mkdir(exist_ok=True)
        (OUT / "assets/site.css").write_text(CSS + EXTRA_CSS + EVENT_CSS + PROMO_CSS, encoding="utf-8")
        (OUT / "assets/site.js").write_text(JS, encoding="utf-8")
    if MODE == "site":
        # 없는 주소로 들어왔을 때 보여줄 404 페이지 (검색엔진에는 색인하지 않음)
        nf = render(ROOT_KEY)
        head_part, rest = nf.split("<main>", 1)
        tail = rest.split("</main>", 1)[1]
        nf = head_part + """<main>
  <section class="page-head">
    <div class="wrap">
      <p class="eyebrow">404</p>
      <h1>찾으시는 페이지가 없어요</h1>
      <p class="lead">주소가 바뀌었거나 없어진 페이지예요. 아래에서 원하시는 곳으로 이동해 주세요.</p>
      <p class="next"><a class="btn btn-cta" href="./">홈으로 가기</a> <a class="btn btn-line" href="consult/">상담 문의</a></p>
    </div>
  </section>
</main>""" + tail
        nf = re.sub(r'(href|src)="(?!https?:|tel:|mailto:|#|/|data:)', r'\1="/', nf).replace('href="/./"', 'href="/"')
        nf = nf.replace('<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex">')
        nf = re.sub(r'<link rel="canonical"[^>]*>\n', '', nf)
        (OUT / "404.html").write_text(nf, encoding="utf-8")
    for key, path, file, *_ in PAGES:
        target = OUT / file if MODE == "preview" else OUT / path / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render(key), encoding="utf-8")
        print("wrote", target)

main()
