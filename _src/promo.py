"""홈 첫 화면 상품 소개: 1회 근신경계 기능·움직임 평가 (MAT 평가).

- 홈(index.html) 맨 위, 기존 소개 화면(hero) 바로 위에 들어갑니다.
- 끄려면 PROMO_ON = False 로 바꾸고 `python3 _src/build.py site` 를 다시 실행하세요.
- 쿠폰 문구를 바꾸려면 아래 PROMO_COUPON 만 고치면 됩니다.
"""

PROMO_ON = True
KAKAO = "https://pf.kakao.com/_zvyxmX/chat"
PROMO_COUPON = "네이버 알림받기 하시면 <b>7만 원 할인 쿠폰</b>을 드려요"


def promo_section(book, img_prefix=""):
    if not PROMO_ON:
        return ""
    return f'''<!-- PROMO:START -->
  <section class="promo" id="assessment" aria-labelledby="promoTitle">
    <div class="wrap">
      <div class="pr-card">
        <div class="pr-text">
          <p class="pr-badge">NEW · 1회 단독 상품</p>
          <h2 id="promoTitle"><span class="nw">근신경계 기능,</span> <span class="nw">움직임 평가</span></h2>
          <p class="pr-q">쉬어도, 운동해도<br>같은 곳이 계속 불편하신가요?</p>
          <p class="pr-sub">아픈 부위가 아니라 제 역할을 못 하는 근육이 원인일 수 있어요. MAT(근육 활성화 기법) 평가로 내 몸에서 약해진 연결 고리를 찾아드립니다.</p>
          <ul class="pr-check">
            <li>관절 가동 범위 좌우 비교</li>
            <li>근육별 수축 능력(활성도) 체크</li>
            <li>자세, 걸음, 움직임 패턴 분석</li>
            <li>평가 결과 설명 + 내 몸에 맞는 운동 방향 안내</li>
          </ul>
          <p class="pr-meta"><span>50분 · 1:1</span><span>신동훈 대표 직접 진행</span><span>평가만 받아도 OK, 등록 권유 없음</span></p>
        </div>
        <div class="pr-side">
          <figure class="pr-thumb"><img src="{img_prefix}images/mat-assessment.webp" width="960" height="540" alt="동훈쌤이 누운 회원의 다리 움직임을 평가하는 모습 — 발이 문제가 아니었던 실제 재활 사례" fetchpriority="high"></figure>
          <div class="pr-price">
            <p class="pr-was">정가 <s>10만 원</s></p>
            <p class="pr-now"><b>3만 원</b><span>쿠폰 적용 시</span></p>
            <p class="pr-coupon">{PROMO_COUPON}</p>
          </div>
          <div class="pr-actions">
            <a class="btn btn-cta pr-btn" href="{book}" target="_blank" rel="noopener" data-track="lead" data-method="naver_booking" data-location="promo">네이버로 평가 예약하기</a>
            <a class="btn pr-kakao" href="{KAKAO}" target="_blank" rel="noopener" data-track="lead" data-method="kakao" data-location="promo">카카오톡 상담</a>
          </div>
          <p class="pr-tel">전화 문의 <a href="tel:050714710290" data-track="lead" data-method="phone" data-location="promo">0507-1471-0290</a></p>
        </div>
      </div>
    </div>
  </section>
<!-- PROMO:END -->
'''


PROMO_CSS = """
/* ---------- 홈 첫 화면: 근신경계 기능·움직임 평가 (MAT) ---------- */
.promo { padding-block: 24px 8px; scroll-margin-top: 70px; }
.pr-card { display: grid; gap: 28px; padding: clamp(22px, 4vw, 44px); border-radius: 24px; background: var(--pine); color: #F3F6F4; box-shadow: 0 18px 40px -20px rgba(22,78,69,.6); }
@media (min-width: 900px) { .pr-card { grid-template-columns: 1.05fr .95fr; gap: 44px; align-items: center; } }
.pr-badge { display: inline-block; margin: 0 0 14px; padding: 6px 12px; border-radius: 999px; background: var(--amber); color: var(--amber-ink); font-size: 13.5px; font-weight: 700; }
.pr-card h2 { color: #fff; font-size: clamp(30px, 4.8vw, 46px); }
.pr-card h2 .nw { display: inline-block; }
.pr-q { margin-top: 14px; font-family: var(--display); font-weight: 700; font-size: clamp(19px, 2.4vw, 23px); line-height: 1.45; color: #FFE2A3; }
.pr-sub { margin-top: 12px; font-size: 16.5px; color: rgba(243,246,244,.9); max-width: 46ch; }
.pr-check { list-style: none; padding: 0; margin: 20px 0 0; display: grid; gap: 8px; }
.pr-check li { position: relative; padding-left: 30px; font-size: 15.5px; font-weight: 500; }
.pr-check li::before { content: "✓"; position: absolute; left: 0; top: 1px; width: 21px; height: 21px; border-radius: 50%; background: var(--amber); color: var(--amber-ink); font-size: 13px; font-weight: 800; display: grid; place-items: center; line-height: 1; }
.pr-meta { margin-top: 20px; display: flex; flex-wrap: wrap; gap: 8px; }
.pr-meta span { padding: 5px 12px; border-radius: 8px; background: rgba(255,255,255,.14); font-size: 14px; font-weight: 600; }
.pr-side { display: grid; gap: 16px; min-width: 0; }
.pr-thumb { margin: 0; aspect-ratio: 16 / 9; border-radius: 16px; overflow: hidden; background: #0f3a33; }
.pr-thumb img { width: 100%; height: 100%; object-fit: cover; }
.pr-price { display: grid; gap: 4px; padding: 16px 20px; border-radius: 16px; background: var(--surface); color: var(--ink); }
.pr-was { color: var(--muted); font-size: 15px; }
.pr-now { display: flex; align-items: baseline; gap: 10px; flex-wrap: wrap; }
.pr-now b { font-family: var(--display); font-weight: 800; font-size: clamp(34px, 5vw, 44px); line-height: 1.1; color: #C8410F; }
.pr-now span { font-weight: 700; font-size: 15px; }
.pr-coupon { font-size: 14.5px; color: var(--muted); }
.pr-coupon b { color: var(--ink); }
.pr-actions { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
.pr-btn, .pr-kakao { min-height: 54px; font-size: 16px; padding: 0 14px; text-align: center; line-height: 1.3; }
.pr-kakao { background: #FEE500; color: #191600; }
.pr-tel { font-size: 14px; color: rgba(243,246,244,.85); }
.pr-tel a { font-weight: 700; color: #fff; text-decoration: none; font-variant-numeric: tabular-nums; }
@media (max-width: 420px) { .pr-actions { grid-template-columns: 1fr; } }
:root[data-theme="dark"] .pr-card { background: #123d36; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) .pr-card { background: #123d36; } :root:not([data-theme="light"]) .pr-now b { color: #FF8A5B; } }
:root[data-theme="dark"] .pr-now b { color: #FF8A5B; }
"""
