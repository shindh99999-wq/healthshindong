"""1회 근신경계 기능·움직임 평가 (MAT 평가) — 홈 첫 화면 + 전용 페이지(assessment/).

- 홈(index.html) 맨 위(기존 소개 화면 위)와, 메뉴 맨 앞 '7만 원 할인 평가' 페이지에 들어갑니다.
- 끄려면 PROMO_ON = False 로 바꾸고 `python3 _src/build.py site` 를 다시 실행하세요.
  (메뉴와 전용 페이지까지 빼려면 build.py 의 "assessment" 항목도 지워야 합니다)
- 가격·쿠폰 문구는 아래 값만 고치면 홈과 전용 페이지에 같이 반영됩니다.
"""

PROMO_ON = True
KAKAO = "https://pf.kakao.com/_zvyxmX/chat"
PRICE_FULL = 10   # 정가 (만 원)
PRICE_OFF = 7     # 네이버 알림받기 쿠폰 할인 (만 원)
PRICE_NOW = PRICE_FULL - PRICE_OFF
PROMO_END = "2027년 2월 28일"  # 할인 쿠폰 마감일 (화면에 그대로 표시)
NAV_LABEL = f"🔥 {PRICE_OFF}만 원 할인 평가"

CHECKS = [
    "관절 가동 범위 좌우 비교",
    "근육별 수축 능력(활성도) 체크",
    "자세, 걸음, 움직임 패턴 분석",
    "평가 결과 설명 + 내 몸에 맞는 운동 방향 안내",
]


def _offer(book, loc, more_href=""):
    """가격 + 큰 네이버 예약 버튼 묶음 (홈·전용 페이지 공통)"""
    more = (f'\n            <a class="pr-more" href="{more_href}">평가 자세히 보기 →</a>' if more_href else "")
    return f'''          <div class="pr-offer">
            <p class="pr-flag">네이버 예약 고객 한정 · {PROMO_END}까지</p>
            <div class="pr-price">
              <p class="pr-was">정가 <s>{PRICE_FULL}만 원</s></p>
              <p class="pr-off"><b>{PRICE_OFF}만 원</b> 할인</p>
              <p class="pr-now">→ <b>{PRICE_NOW}만 원</b>에 받아보세요</p>
            </div>
            <a class="btn pr-naver" href="{book}" target="_blank" rel="noopener" data-track="lead" data-method="naver_booking" data-location="{loc}"><span class="pr-n">N</span>네이버 예약하고 {PRICE_OFF}만 원 할인받기</a>
            <p class="pr-how">네이버 예약 화면에서 <b>‘알림받기’</b>만 누르면 {PRICE_OFF}만 원 할인 쿠폰이 바로 들어와요.</p>
            <p class="pr-alt"><a href="{KAKAO}" target="_blank" rel="noopener" data-track="lead" data-method="kakao" data-location="{loc}">카카오톡 문의</a><span>·</span><a href="tel:050714710290" data-track="lead" data-method="phone" data-location="{loc}">전화 0507-1471-0290</a>{more}</p>
          </div>'''


def promo_section(book, img_prefix="", more_href="", loc="promo", tag="h2"):
    if not PROMO_ON:
        return ""
    checks = "\n".join(f"            <li>{c}</li>" for c in CHECKS)
    return f'''<!-- PROMO:START -->
  <section class="promo" id="assessment" aria-labelledby="promoTitle">
    <div class="wrap">
      <div class="pr-card">
        <div class="pr-main">
          <p class="pr-badge">NEW · 신동훈 대표 1:1 · 50분</p>
          <{tag} id="promoTitle" class="pr-title"><span class="nw">근신경계 기능,</span> <span class="nw">움직임 평가</span></{tag}>
          <p class="pr-q">쉬어도, 운동해도<br>같은 곳이 계속 불편하신가요?</p>
{_offer(book, loc, more_href)}
        </div>
        <div class="pr-detail">
          <figure class="pr-thumb"><img src="{img_prefix}images/mat-assessment.webp" width="960" height="540" alt="동훈쌤이 누운 회원의 다리 움직임을 평가하는 모습, 발이 문제가 아니었던 실제 재활 사례" fetchpriority="high"></figure>
          <p class="pr-sub">아픈 부위가 아니라 제 역할을 못 하는 근육이 원인일 수 있어요. MAT(근신경계 불기능 교정 테크닉) 평가로 내 몸에서 약해진 연결 고리를 찾아드립니다.</p>
          <p class="pr-why"><b>평가 없이 하는 운동은 위험하고 비효율적이에요.</b> 불편함의 정확한 기능적 원인을 먼저 확인하고, 그 원인에 맞는 운동을 해야 합니다.</p>
          <ul class="pr-check">
{checks}
          </ul>
          <p class="pr-meta"><span>50분 · 1:1</span><span>신동훈 대표 직접 진행</span><span>평가만 받아도 OK, 등록 권유 없음</span></p>
        </div>
      </div>
    </div>
  </section>
<!-- PROMO:END -->
'''


# 할인 평가 페이지의 자주 묻는 질문 (화면 + 검색엔진용 FAQ 구조화 데이터에 같이 쓰임)
ASSESS_FAQ = [
    ("평가만 받고 끝내도 되나요?", "네. 1회 단독 상품이라 평가와 결과 설명까지 받고 끝내셔도 됩니다. 따로 PT 등록을 권하지 않습니다."),
    (f"{PRICE_OFF}만 원 할인은 어떻게 받나요?", f"네이버 예약 화면에서 ‘알림받기’를 누르면 {PRICE_OFF}만 원 할인 쿠폰이 지급됩니다. 예약할 때 쿠폰을 적용하면 정가 {PRICE_FULL}만 원이 {PRICE_NOW}만 원이 됩니다. 할인은 {PROMO_END}까지예요."),
    ("누가 평가하나요?", "스포츠재활 석사, MAT(근신경계 불기능 교정 테크닉, Muscle Activation Technique) 과정을 이수한 신동훈 대표가 50분 동안 1:1로 직접 진행합니다."),
    ("병원 진료를 대신하나요?", "아닙니다. 운동 방향을 찾기 위한 움직임 평가이며 의학적 진단을 대신하지 않습니다. 통증이 심하거나 갑자기 생겼다면 먼저 병원 진료를 받아 주세요."),
    ("편한 옷을 가져가야 하나요?", "움직임을 보기 편한 옷이면 좋아요. 반바지나 레깅스처럼 무릎과 발목이 보이는 옷을 추천합니다."),
]

def assessment_body(book, img_prefix="../"):
    """메뉴 맨 앞 전용 페이지 (assessment/) 본문"""
    who = [
        ("쉬어도 같은 곳이 계속 불편할 때", "며칠 쉬면 괜찮다가 다시 움직이면 같은 곳이 불편해지는 분"),
        ("운동할수록 오히려 불편할 때", "스트레칭·필라테스·헬스를 해도 그 부위만 계속 걸리는 분"),
        ("다친 곳은 나았는데 움직임이 어색할 때", "골절·염좌·수술 뒤 걸음걸이나 자세가 예전 같지 않은 분"),
        ("PT 등록 전에 내 몸 상태부터 알고 싶을 때", "긴 등록 없이 평가 한 번으로 운동 방향만 정리하고 싶은 분"),
    ]
    who_html = "\n".join(f"          <div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in who)
    steps = [
        ("네이버 예약", f"네이버 예약 화면에서 ‘알림받기’를 누르고 {PRICE_OFF}만 원 할인 쿠폰을 받은 뒤 원하는 시간을 고릅니다."),
        ("상담", "어디가, 언제부터, 어떤 동작에서 불편한지 이야기 나눕니다."),
        ("평가 (50분)", "관절 가동 범위 좌우 비교, 근육별 수축 능력 체크, 자세·걸음·움직임 패턴을 확인합니다."),
        ("결과 설명", "찾은 원인과 내 몸에 맞는 운동 방향을 알려드립니다. 등록 권유는 없습니다."),
    ]
    steps_html = "\n".join(f"        <li><b>{a}</b><span>{b}</span></li>" for a, b in steps)
    faq = ASSESS_FAQ
    faq_html = "\n".join(f"        <div><dt>{q}</dt><dd>{a}</dd></div>" for q, a in faq)
    top = promo_section(book, img_prefix=img_prefix, loc="assessment_top", tag="h1")
    return f'''{top}
  <section class="block">
    <div class="wrap">
      <div class="head">
        <p class="eyebrow">왜 평가부터 할까요?</p>
        <h2>원인을 모르고 하는 운동은<br>위험하고, 비효율적입니다</h2>
        <p class="lead">어디가 왜 불편한지 모른 채 운동하면, 제 역할을 못 하는 근육 대신 다른 관절과 근육이 계속 무리하게 됩니다. 열심히 할수록 같은 곳이 다시 불편해지고, 시간과 비용만 늘어날 수 있어요. 그래서 동훈쌤은 운동 전에 평가부터 합니다.</p>
      </div>
      <div class="vs">
        <div class="vs-col vs-bad">
          <p class="vs-h">평가 없이 운동하면</p>
          <ul>
            <li>아픈 곳만 풀고 강화해서, 원인은 그대로 남아요</li>
            <li>약해진 근육 대신 다른 곳이 무리해 새로운 불편함이 생길 수 있어요</li>
            <li>효과 없는 운동에 시간과 비용을 쓰게 돼요</li>
          </ul>
        </div>
        <div class="vs-col vs-good">
          <p class="vs-h">평가 후 운동하면</p>
          <ul>
            <li>어느 근육이 제 역할을 못 하는지, 불편함의 기능적 원인을 확인해요</li>
            <li>그 원인에 맞는 운동만 골라 안전하게 시작해요</li>
            <li>필요한 운동부터 하니 헛걸음 없이 변화를 확인할 수 있어요</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <div class="head">
        <p class="eyebrow">이런 분께 추천해요</p>
        <h2>아픈 곳만 풀어서는 안 바뀌었다면</h2>
      </div>
      <dl class="who-list">
{who_html}
      </dl>
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <div class="head">
        <p class="eyebrow">진행 순서</p>
        <h2>예약부터 결과 설명까지</h2>
      </div>
      <ol class="steps">
{steps_html}
      </ol>
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <div class="head">
        <p class="eyebrow">자주 묻는 질문</p>
        <h2>예약 전에 많이 물어보시는 것</h2>
      </div>
      <dl class="faq">
{faq_html}
      </dl>
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <div class="pr-final">
        <p class="pr-final-t">정가 <s>{PRICE_FULL}만 원</s> → 네이버 예약 시 <b>{PRICE_NOW}만 원</b></p>
        <p class="pr-end">할인 쿠폰은 {PROMO_END}까지</p>
        <a class="btn pr-naver" href="{book}" target="_blank" rel="noopener" data-track="lead" data-method="naver_booking" data-location="assessment_bottom"><span class="pr-n">N</span>네이버 예약하고 {PRICE_OFF}만 원 할인받기</a>
        <p class="pr-how">‘알림받기’ 누르고 쿠폰 받기 → 시간 선택 → 예약 완료</p>
      </div>
    </div>
  </section>
'''


PROMO_CSS = """
/* ---------- 근신경계 기능·움직임 평가 (홈 첫 화면 + assessment 페이지) ---------- */
.promo { padding-block: 24px 8px; scroll-margin-top: 70px; }
/* 글꼴: 홍보 영역은 굵고 선명한 Pretendard로 통일 */
.promo, .pr-final { font-family: var(--display); letter-spacing: -.01em; }
.pr-card { display: grid; gap: 28px; padding: clamp(20px, 4vw, 44px); border-radius: 24px; background: var(--pine); color: #F3F6F4; box-shadow: 0 18px 40px -20px rgba(22,78,69,.6); }
@media (min-width: 900px) { .pr-card { grid-template-columns: 1fr 1fr; gap: 44px; align-items: start; } }
.pr-badge { display: inline-block; margin: 0 0 12px; padding: 7px 14px; border-radius: 999px; background: rgba(255,255,255,.16); font-size: 15px; font-weight: 700; }
.pr-title { font-family: var(--display); font-weight: 800; color: #fff; font-size: clamp(30px, 4.8vw, 46px); line-height: 1.2; letter-spacing: -.01em; }
.pr-title .nw { display: inline-block; }
.pr-q { margin-top: 12px; font-family: var(--display); font-weight: 700; font-size: clamp(20px, 2.6vw, 24px); line-height: 1.45; color: #FFE2A3; }
.pr-offer { margin-top: 26px; position: relative; display: grid; gap: 14px; padding: 24px clamp(16px, 2.6vw, 24px) 18px; border-radius: 20px; background: var(--surface); color: var(--ink); }
.pr-flag { position: absolute; top: -15px; left: 18px; padding: 5px 13px; border-radius: 999px; background: #E8501A; color: #fff; font-size: 14.5px; font-weight: 800; }
.pr-price { display: grid; gap: 2px; }
.pr-was { color: var(--ink); font-size: clamp(22px, 3vw, 26px); font-weight: 700; line-height: 1.3; }
.pr-was s, .pr-final-t s { text-decoration-thickness: 3px; text-decoration-color: #E8501A; }
.pr-off { font-family: var(--display); font-weight: 800; font-size: clamp(30px, 4.6vw, 40px); line-height: 1.15; color: #C8410F; }
.pr-off b { display: inline-block; font-size: clamp(48px, 8vw, 68px); line-height: 1; letter-spacing: -.02em; transform: rotate(-2deg); }
.pr-now { font-size: 20px; font-weight: 700; }
.pr-now b { font-family: var(--display); font-weight: 800; font-size: 30px; background: linear-gradient(transparent 60%, #FFE08A 60%); }
.pr-naver { width: 100%; min-height: 64px; padding: 10px 18px; border-radius: 16px; font-family: var(--display); font-size: clamp(18px, 2.4vw, 21px); font-weight: 800; line-height: 1.3; text-align: center; background: #03C75A; color: #fff; box-shadow: 0 0 0 0 rgba(3,199,90,.6); animation: prPulse 2.2s ease-out infinite; }
.pr-naver:hover { background: #02B350; }
.pr-n { flex: none; display: inline-grid; place-items: center; width: 28px; height: 28px; border-radius: 6px; background: #fff; color: #03C75A; font: 900 17px/1 Arial, sans-serif; }
@keyframes prPulse { 0% { box-shadow: 0 0 0 0 rgba(3,199,90,.55); } 70% { box-shadow: 0 0 0 14px rgba(3,199,90,0); } 100% { box-shadow: 0 0 0 0 rgba(3,199,90,0); } }
@media (prefers-reduced-motion: reduce) { .pr-naver { animation: none; } }
.pr-how { font-size: 16px; font-weight: 500; color: #3B4A45; text-align: center; line-height: 1.55; }
.pr-how b { color: var(--ink); }
.pr-alt { display: flex; flex-wrap: wrap; justify-content: center; gap: 4px 10px; font-size: 15.5px; color: var(--muted); }
.pr-alt a { color: var(--ink); font-weight: 700; text-decoration: none; }
.pr-alt a:hover { color: var(--pine); }
.pr-alt a.pr-more { flex-basis: 100%; text-align: center; color: var(--pine); }
.pr-detail { display: grid; gap: 16px; min-width: 0; }
.pr-thumb { margin: 0; aspect-ratio: 16 / 9; border-radius: 16px; overflow: hidden; background: #0f3a33; }
.pr-thumb img { width: 100%; height: 100%; object-fit: cover; }
.pr-sub { font-size: 17.5px; font-weight: 500; line-height: 1.65; color: #fff; }
.pr-why { padding: 14px 16px; border-radius: 14px; background: rgba(255,255,255,.1); border-left: 4px solid var(--amber); font-size: 16.5px; font-weight: 500; line-height: 1.6; color: #fff; }
.pr-why b { color: #FFE2A3; font-weight: 800; }
.vs { display: grid; gap: 14px; }
@media (min-width: 760px) { .vs { grid-template-columns: 1fr 1fr; } }
.vs-col { padding: 22px 24px; border-radius: var(--radius); border: 1px solid var(--line); background: var(--surface); font-family: var(--display); }
.vs-h { font-weight: 800; font-size: 20px; margin-bottom: 12px; }
.vs-col ul { margin: 0; padding: 0; list-style: none; display: grid; gap: 10px; }
.vs-col li { position: relative; padding-left: 30px; font-size: 16.5px; font-weight: 500; line-height: 1.55; }
.vs-col li::before { position: absolute; left: 0; top: 1px; width: 22px; height: 22px; border-radius: 50%; display: grid; place-items: center; font-size: 13px; font-weight: 800; line-height: 1; }
.vs-bad .vs-h { color: #C8410F; }
.vs-bad li::before { content: "✕"; background: #FDE3D7; color: #C8410F; }
.vs-good { border-color: var(--pine); box-shadow: 0 0 0 1px var(--pine) inset; }
.vs-good .vs-h { color: var(--pine); }
.vs-good li::before { content: "✓"; background: var(--pine); color: #fff; }
.pr-check { list-style: none; padding: 0; margin: 0; display: grid; gap: 8px; }
.pr-check li { position: relative; padding-left: 32px; font-size: 17px; font-weight: 600; line-height: 1.5; }
.pr-check li::before { content: "✓"; position: absolute; left: 0; top: 2px; width: 22px; height: 22px; border-radius: 50%; background: var(--amber); color: var(--amber-ink); font-size: 13px; font-weight: 800; display: grid; place-items: center; line-height: 1; }
.pr-meta { display: flex; flex-wrap: wrap; gap: 8px; }
.pr-meta span { padding: 6px 12px; border-radius: 8px; background: rgba(255,255,255,.16); font-size: 15px; font-weight: 700; }
.pr-final { display: grid; gap: 14px; justify-items: center; text-align: center; padding: clamp(24px, 4vw, 40px); border-radius: 20px; background: var(--pine-soft); }
.pr-final-t { font-family: var(--display); font-weight: 800; font-size: clamp(22px, 3.4vw, 30px); line-height: 1.35; }
.pr-final-t b { color: #C8410F; }
.pr-final .pr-naver { max-width: 520px; }
.pr-end { display: inline-block; padding: 5px 13px; border-radius: 999px; background: #E8501A; color: #fff; font-size: 15px; font-weight: 800; }
/* 메뉴 맨 앞 '할인 평가' 강조 */
.nav a { white-space: nowrap; }
/* 메뉴가 7개라 좁은 PC 화면(860~1099px)에서는 아래 줄 메뉴로 보여줌 */
@media (min-width: 860px) and (max-width: 1099px) { .nav { display: none; } .navrow { display: flex; } }
.nav a.nav-hot, .navrow a.nav-hot { color: #C8410F; font-weight: 800; }
.navrow a.nav-hot { background: #FFF1E8; border-color: #F5B48F; }
.nav a.nav-hot[aria-current="page"], .navrow a.nav-hot[aria-current="page"] { background: #E8501A; color: #fff; border-color: #E8501A; }
.nav a.nav-hot[aria-current="page"] { padding: 4px 10px; border-radius: 999px; }
:root[data-theme="dark"] .pr-card { background: #123d36; }
:root[data-theme="dark"] .pr-how { color: var(--muted); }
:root[data-theme="dark"] .pr-off, :root[data-theme="dark"] .pr-final-t b { color: #FF8A5B; }
:root[data-theme="dark"] .pr-now b { background: linear-gradient(transparent 60%, #6b5413 60%); }
:root[data-theme="dark"] .navrow a.nav-hot:not([aria-current]) { background: #3a2116; border-color: #6b3a22; color: #FF9E73; }
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) .pr-card { background: #123d36; }
  :root:not([data-theme="light"]) .pr-how { color: var(--muted); }
  :root:not([data-theme="light"]) .pr-off, :root:not([data-theme="light"]) .pr-final-t b { color: #FF8A5B; }
  :root:not([data-theme="light"]) .pr-now b { background: linear-gradient(transparent 60%, #6b5413 60%); }
  :root:not([data-theme="light"]) .navrow a.nav-hot:not([aria-current]) { background: #3a2116; border-color: #6b3a22; color: #FF9E73; }
}
"""
