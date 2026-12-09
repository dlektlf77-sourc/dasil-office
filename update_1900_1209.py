#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-09 19:00 저녁 브리핑 반영
- 체험단: 12-09 카카오 7건·네이버 5건 전원 미당첨 (실사이트 확인 18:52)
- 카카오 집계 123건 = 응모중 20 · 선정중 3 · 미당첨 77 · 당첨 0
- 네이버 MY 44행 = 대기 9 · 당첨 2 · 미당첨 33
- 12-10 발표: 카카오 춘식이 온열 장패드·하트 손난로 / 네이버 로이어 18시
- 여행: OZ118 탑승권(게이트 279·34E·탑승 20:30), ZE616 이름 변경 확정, 숙소 확정
"""
import io
import sys

TARGETS = sys.argv[1:] or ["index.html"]

EDITS = [
    # ── 기준 시각 18:00 → 19:00 ──────────────────────────
    ('<div class="snap"><i></i>SNAPSHOT · 12.09 18:00</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.09 19:00</div>', 1),
    ('<span>5개 방 · 12.09 18:00 기준</span>',
     '<span>5개 방 · 12.09 19:00 기준</span>', 1),
    ('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.09 18:00 기준</p>',
     '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.09 19:00 기준</p>', 3),
    ('<p class="foot">무료 계정 · 하트 5/5 · 보석 17,810개 · 12-09 18:00 기준</p>',
     '<p class="foot">무료 계정 · 하트 5/5 · 보석 17,810개 · 12-09 19:00 기준</p>', 1),
    ('<p class="foot" style="margin-top:4px">체험단실 · 카카오 · 네이버 · 무신사 칸 분리<br>2026.12.09 09:00 기준</p>',
     '<p class="foot" style="margin-top:4px">체험단실 · 카카오 · 네이버 · 무신사 칸 분리<br>2026.12.09 19:00 기준</p>', 1),
    ("var STATUS_VER = '20261209_1800';",
     "var STATUS_VER = '20261209_1900';", 1),

    # ── 플랫폼 요약 버튼 ────────────────────────────────
    ('<span class="pm">응모중 20 · 선정중 13<br>미당첨 90 · 당첨 0</span>',
     '<span class="pm">응모중 20 · 선정중 3<br>미당첨 77 · 당첨 0</span>', 1),
    ('<span class="pm">발표 대기 다수 · 당첨 1<br>나머지 미당첨</span>',
     '<span class="pm">발표 대기 9 · 당첨 2<br>미당첨 33</span>', 1),

    # ── 오늘 발표 결과 카드 ─────────────────────────────
    ('<div class="eyebrow" style="color:#B37E7A">오늘 발표 결과 · 12-09</div>\n'
     '          <div class="head-note" style="color:#B37E7A">09:00 기준</div>',
     '<div class="eyebrow" style="color:#B37E7A">오늘 발표 결과 · 12-09</div>\n'
     '          <div class="head-note" style="color:#B37E7A">19:00 기준</div>', 1),
    ('<p class="big">오늘 카카오 7 · 네이버 5 <b>결과 미게시</b></p>',
     '<p class="big">오늘 카카오 7 · 네이버 5 <b>전원 미당첨</b></p>', 1),
    ('<p class="sub">어제(12-08) 발표 9건은 <b>전원 미당첨</b>으로 확정됐어요 · 새 당첨 0건<br>'
     '오늘 카카오 7건은 <b>23:59 발표</b>, 네이버 5건은 <b>10시·12시 발표</b>라 09:00 기준 아직 결과가 없어요</p>',
     '<p class="sub">카카오 7건(스마텍·테일러센츠·춘식 가습기·아로마티카·도넛 무드등·수집미학·핑크플로럴)과 '
     '네이버 5건(바람의섬·토르홉 10시 / 셀본·바이위시트렌드 2건 12시) 모두 <b>미당첨</b>으로 확정됐어요 · 새 당첨 0건<br>'
     '내일(12-10)은 카카오 2건(춘식이 온열 장패드·하트 손난로)과 네이버 로이어(18시) 결과가 나와요</p>', 1),
    ('<span>카카오 누적 123건 · 응모중 20 · 선정중 13</span>',
     '<span>카카오 누적 123건 · 응모중 20 · 선정중 3</span>', 1),
    ('<span>무신사 @꿍나 12-08 19:08 새 건 0 · 웹 차단 지속</span>',
     '<span>무신사 @꿍나 담당 · 웹 403 지속</span>', 1),

    # ── 카카오 phead ───────────────────────────────────
    ('49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>'
     '누적 123건 · 응모중 20 · 선정중 13 · 미당첨 90 · 당첨 0',
     '49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>'
     '누적 123건 · 응모중 20 · 선정중 3 · 미당첨 77 · 당첨 0', 1),
    ('<div><b>33</b><span>진행중/선정중</span></div>\n'
     '            <div><b>90</b><span>미당첨</span></div>',
     '<div><b>23</b><span>진행중/선정중</span></div>\n'
     '            <div><b>77</b><span>미당첨</span></div>', 1),

    # ── 카카오 최근 접수 완료 카드 ──────────────────────
    ('<div class="t">아로마티카 <span class="tag g">신규</span></div>\n'
     '                <div class="s">12-01 접수 · 발표 12-09</div>',
     '<div class="t">아로마티카 <span class="tag g">신규</span></div>\n'
     '                <div class="s">12-01 접수 · 12-09 미당첨</div>', 1),
    ('<p class="note">4건 모두 5만 원 미만 · 발표일은 알림톡으로 확인해요.<br>'
     '11-30 접수분(퍼리키·마스마룰즈·러쉬·애프터블로우 외)은 12-07~12-09에 결과가 나와요.<br>'
     '12-04 13건·12-07 10건·12-08 9건 모두 미당첨이었어요 · 오늘 7건이 다음 발표예요.</p>',
     '<p class="note">4건 모두 5만 원 미만 · 발표일은 알림톡으로 확인해요.<br>'
     '11-30 접수분(퍼리키·마스마룰즈·러쉬·애프터블로우 외)은 12-07~12-09에 결과가 나와 모두 미당첨이었어요.<br>'
     '12-04 13건·12-07 10건·12-08 9건·12-09 7건 모두 미당첨 · 다음은 12-10 2건이에요.</p>', 1),

    # ── 카카오 타임라인 ─────────────────────────────────
    ('<div class="tl-item on">\n'
     '              <div class="d">12-07</div><div class="line"></div>\n'
     '              <div class="c">카카오 10건 <b>전원 미당첨</b><span>19:00 기준 10건 모두 LOSE · 팩토리노멀·마스마룰즈·애프터블로우·테소리·힌스·웨하스 배터리</span></div>',
     '<div class="tl-item">\n'
     '              <div class="d">12-07</div><div class="line"></div>\n'
     '              <div class="c">카카오 10건 <b>전원 미당첨</b><span>19:00 기준 10건 모두 LOSE · 팩토리노멀·마스마룰즈·애프터블로우·테소리·힌스·웨하스 배터리</span></div>', 1),
    ('<div class="tl-item">\n'
     '              <div class="d">12-09</div><div class="line"></div>\n'
     '              <div class="c">카카오 7건 · <b>23:59 발표</b><span>스마텍 보조배터리 · 테일러센츠 디퓨저 · 춘식 가습기 · 아로마티카 · 도넛 무드등 · 수집미학 · 핑크플로럴</span></div>\n'
     '            </div>\n'
     '            <div class="tl-item">\n'
     '              <div class="d">12-11</div><div class="line"></div>\n'
     '              <div class="c">톤28<span>12-01 접수 · 12-11 발표</span></div>\n'
     '            </div>',
     '<div class="tl-item on">\n'
     '              <div class="d">12-09</div><div class="line"></div>\n'
     '              <div class="c">카카오 7건 <b>전원 미당첨</b><span>스마텍·테일러센츠·춘식 가습기·아로마티카·도넛 무드등·수집미학·핑크플로럴 모두 LOSE</span></div>\n'
     '            </div>\n'
     '            <div class="tl-item">\n'
     '              <div class="d">12-10</div><div class="line"></div>\n'
     '              <div class="c">춘식이 온열 장패드 · 하트 손난로<span>둘 다 선정중 · 12-10 당첨 알림톡 발표</span></div>\n'
     '            </div>\n'
     '            <div class="tl-item">\n'
     '              <div class="d">12-11</div><div class="line"></div>\n'
     '              <div class="c">톤28<span>선정중 · 한율 2건·티오유 꽃 봉우리 귀걸이는 조기 미당첨 확정</span></div>\n'
     '            </div>', 1),

    # ── 네이버 phead ───────────────────────────────────
    ('<span class="ptag">당첨 1</span>',
     '<span class="ptag">당첨 2</span>', 1),
    ('무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · MY 44행(중복 표시 포함 · 당첨 1 · 대기 약 21 · 미당첨 약 22) · 오늘 5건 09:00 미게시',
     '무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · MY 44행(중복 표시 포함 · 당첨 2 · 대기 9 · 미당첨 33) · 오늘 5건 전원 미당첨', 1),
    ('<div><b>21</b><span>발표 대기</span></div>\n'
     '            <div><b>1</b><span>당첨</span></div>\n'
     '            <div><b>22</b><span>미당첨</span></div>',
     '<div><b>9</b><span>발표 대기</span></div>\n'
     '            <div><b>2</b><span>당첨</span></div>\n'
     '            <div><b>33</b><span>미당첨</span></div>', 1),

    # ── 네이버 타임라인 ─────────────────────────────────
    ('<div class="tl-item on">\n'
     '              <div class="d">12-07</div><div class="line"></div>\n'
     '              <div class="c">이스프렌 <b>당첨</b>',
     '<div class="tl-item">\n'
     '              <div class="d">12-07</div><div class="line"></div>\n'
     '              <div class="c">이스프렌 <b>당첨</b>', 1),
    ('<div class="tl-item">\n'
     '              <div class="d">12-09</div><div class="line"></div>\n'
     '              <div class="c">바람의섬 · 토르홉 · 셀본 · 바이위시트렌드 2건<span>10시·12시 발표 · 09:00 기준 미게시</span></div>\n'
     '            </div>',
     '<div class="tl-item on">\n'
     '              <div class="d">12-09</div><div class="line"></div>\n'
     '              <div class="c">바람의섬 · 토르홉 · 셀본 · 바이위시트렌드 2건 <b>전원 미당첨</b><span>10시 2건·12시 3건 모두 LOSE · 새 당첨 0</span></div>\n'
     '            </div>\n'
     '            <div class="tl-item">\n'
     '              <div class="d">12-10</div><div class="line"></div>\n'
     '              <div class="c">로이어 블루 펩타이드 딥 클렌징폼<span>18시 발표 · 50명 모집 · 내일 결과가 나와요</span></div>\n'
     '            </div>', 1),

    # ── 네이버 마감 임박 카드 ───────────────────────────
    ('<div class="t">네이버 오늘 발표 5건</div>\n'
     '                <div class="s">바람의섬 토너패드 · 토르홉 팩듀오(10시) / 셀본 캐비어 아이크림 · 바이위시트렌드 2건(12시)</div>\n'
     '              </div>\n'
     '              <div class="when"><span class="tag a">오늘</span></div>',
     '<div class="t">네이버 12-10 발표 1건</div>\n'
     '                <div class="s">로이어 블루 펩타이드 딥 클렌징폼 150ml · 50명 모집 · 12-10 18시 발표</div>\n'
     '              </div>\n'
     '              <div class="when"><span class="tag a">내일</span></div>', 1),
    ('<p class="note">쥬스투클렌즈는 12-09 00:00에 열린 따끈한 건이라 <b>경쟁률이 아직 낮아요</b>(신청 5명 / 300명) · '
     '응모는 게시글 댓글이고, 댓글에 실제 후기 문구가 있는 줄만 내 접수분이에요.<br>'
     '다음은 12-10 18시 로이어 → 12-11 16시 닥터시드 블랙빈 → 12-14 10시 제이엠솔루션 2건이에요.</p>',
     '<p class="note">12-09 발표 5건은 모두 미당첨이었어요 · 12시 발표 3건(셀본·바이위시트렌드 그린티·말차)도 결과가 나왔어요.<br>'
     '다음은 12-10 18시 로이어 → 12-11 16시 블랙빈 비건 샴푸 → 12-14 제이엠솔루션 2건·산다화 리포좀·메종 드 위미에르예요.'
     '<br>쥬스투클렌즈는 12-16 23:59까지 모집(300명)이라 여행 다녀와서 정해도 돼요.</p>', 1),

    # ── 위버스 키링 감시 ────────────────────────────────
    ('<p class="note">10분 감시 정상(실패 0 · 마지막 확인 09:00) · 09:00 직접 확인도 6종 전 옵션 품절 · '
     '장바구니 4종 그대로 대기 중이에요 · 재입고 시 즉시 결제 후 알려드려요.</p>',
     '<p class="note">10분 감시 정상(실패 0 · 마지막 확인 18:44) · 재입고 없이 6종 전 옵션 품절 유지 · '
     '장바구니 4종 그대로 대기 중이에요 · 재입고 시 즉시 결제 후 알려드려요.</p>', 1),

    # ── 여행 카드 ──────────────────────────────────────
    ('<div class="t">삿포로 갈색 부츠</div>\n'
     '              <div class="s">까발로 CA078 · 슈펜 · 플로리다 비교 중</div>\n'
     '            </div>\n'
     '            <div class="when">선택 대기</div>\n'
     '          </div>\n'
     '          <div class="row">\n'
     '            <i class="dot a"></i>\n'
     '            <div class="body">\n'
     '              <div class="t">숙소 · eSIM</div>\n'
     '              <div class="s">간사이공항 · 삿포로 · 오사카 / 도시락이심 vs 나무커머스</div>\n'
     '            </div>\n'
     '            <div class="when">선택 대기</div>\n'
     '          </div>',
     '<div class="t">OZ118 모바일 탑승권 발급</div>\n'
     '              <div class="s">게이트 <span class="mono">279</span> · 좌석 <span class="mono">34E</span> · 탑승 20:30 · 탑승권 이름 <span class="mono">LEEE DASIL</span></div>\n'
     '            </div>\n'
     '            <div class="when"><span class="tag g">발급</span></div>\n'
     '          </div>\n'
     '          <div class="row">\n'
     '            <i class="dot g"></i>\n'
     '            <div class="body">\n'
     '              <div class="t">ZE616 이름 변경 확정</div>\n'
     '              <div class="s"><span class="mono">LEEE DASIL</span> → <span class="mono">LEE DASIL</span> · 13,200원 · 새 전자항공권 발급</div>\n'
     '            </div>\n'
     '            <div class="when"><span class="tag g">확정</span></div>\n'
     '          </div>\n'
     '          <div class="row">\n'
     '            <i class="dot g"></i>\n'
     '            <div class="body">\n'
     '              <div class="t">숙소 확정</div>\n'
     '              <div class="s">란도르 레지던스 삿포로(12/10~11, 1박 87,000원) · APA 오사카 난바 에키마에 타워(12/11~12)</div>\n'
     '            </div>\n'
     '            <div class="when"><span class="tag g">확정</span></div>\n'
     '          </div>', 1),
    ('<p class="note"><b>오늘 21:00 OZ118 · 인천 T2 출국</b>이에요 — 18:00까지 공항 도착 목표로 여권·eSIM·부츠를 챙겨요.<br>'
     '숙소·eSIM은 아직 선택 대기예요 · 정하시면 바로 예약까지 챙길게요.</p>',
     '<p class="note"><b>오늘 21:00 OZ118 · 인천 T2 출국</b>이에요 — 탑승 20:30 · <b>279번 게이트</b> · 좌석 34E예요.<br>'
     '탑승권 이름은 아직 <b>LEEE DASIL</b>로 여권(LEE DASIL)과 1글자 달라요 · 게이트에서 여권과 함께 보여 주세요.</p>', 1),

    # ── 루비 말풍선 ────────────────────────────────────
    ("['ruby', '체험단 누적 123건 · 후보 335건 정리 끝! 어제 9건은 전원 미당첨, 오늘 12건 대기예요 🌸', 7],",
     "['ruby', '체험단 누적 123건 · 후보 335건! 오늘 카카오 7·네이버 5건도 전원 미당첨, 다음은 12-10 2건이에요 🌸', 7],", 1),
]

for path in TARGETS:
    with io.open(path, encoding="utf-8") as f:
        html = f.read()
    for old, new, count in EDITS:
        found = html.count(old)
        if found != count:
            raise SystemExit("[MISS] %s: %d회 발견 (기대 %d): %s" % (path, found, count, old[:100]))
        html = html.replace(old, new, count)
    with io.open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("OK", path)
