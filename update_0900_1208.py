#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-08 09:00 아침 브리핑 반영
- 카카오 오늘(12-08) 발표 9건 중 5건 결과 미게시 · 4건 미당첨
- 카카오 누적 122(응모 26·선정중 11·미당첨 85·당첨 0) · 후보 350건(오늘 08:00 개시 45)
- 네이버 발표 0건 · 이스프렌 오늘 도착 · 신규 0
- 위버스 TWIMI 변동 없음 · 1372/소비자원/KB 변동 없음 · 셋톡 #567~#568
"""
import io, re

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더·지도 기준 시각 ──────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.08 06:00</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.08 09:00</div>')
rep('<span>5개 방 · 12.08 06:00 기준</span>',
    '<span>5개 방 · 12.08 09:00 기준</span>')
rep('<div class="eyebrow">오늘 브리핑 · 12.07 MON</div>',
    '<div class="eyebrow">오늘 브리핑 · 12.08 TUE</div>')
rep('<div class="head-note">19:00 기준</div>',
    '<div class="head-note">09:00 기준</div>')
rep('<span class="chip a"><i></i>오늘 발표 15건 · 당첨 1</span>',
    '<span class="chip a"><i></i>오늘 발표 9건 · 대기 5</span>')
rep('<span class="desc">카카오 122 · 네이버 44 · 무신사 20 · 후보 363</span>',
    '<span class="desc">카카오 122 · 네이버 44 · 무신사 20 · 후보 350</span>')
rep('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.07 19:00 기준</p>',
    '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.08 09:00 기준</p>', 3)

# ── 체험단 히어로·플랫폼 카드 ─────────────────────────
rep('<h2>체험단 누적 <b>186건</b><br>모집중 후보 <b>363건</b></h2>',
    '<h2>체험단 누적 <b>186건</b><br>모집중 후보 <b>350건</b></h2>')
rep('<span class="pm">응모중 30 · 선정중 7<br>미당첨 85 · 당첨 0</span>',
    '<span class="pm">응모중 26 · 선정중 11<br>미당첨 85 · 당첨 0</span>')

# ── 오늘 발표 결과 카드 ──────────────────────────────
rep('<div class="eyebrow" style="color:#B37E7A">오늘 발표 결과 · 12-07</div>',
    '<div class="eyebrow" style="color:#B37E7A">오늘 발표 결과 · 12-08</div>')
rep('<div class="head-note" style="color:#B37E7A">19:00 확정</div>',
    '<div class="head-note" style="color:#B37E7A">09:00 기준</div>')
rep('<p class="big">오늘 15건 중 <b>1건 당첨</b> 🎉</p>',
    '<p class="big">오늘 9건 중 <b>5건 결과 대기</b></p>')
rep('<p class="sub">네이버 <b>이스프렌 매직언더암솔루션</b> 당첨 🎉 (경품 신청 완료 · 0원 주문 12:14 · <b>내일(12-08) 도착 예정</b>)<br>나머지 14건은 미당첨 — 카카오 10건 전원, 네이버 뮤에이 2건·산다화·과일나라</p>',
    '<p class="sub">카카오 5건(VT 시카 아이크림 · 베이비 헤어 브러쉬 · 실크실드 샴푸 · 퍼퓸 핸드크림 · 뮤드 엔젤 글레이즈)은 <b>오늘 23:59 발표</b>로 아직 결과가 없어요<br>'
    '나머지 4건은 <b>미당첨 확정</b> · 네이버는 <b>오늘 발표 0건</b> · 어제 당첨된 이스프렌은 <b>오늘 도착 예정</b></p>')
rep('<span>카카오 누적 122건 · 응모중 30 · 선정중 7</span>',
    '<span>카카오 누적 122건 · 응모중 26 · 선정중 11</span>')
rep('<span>무신사 @꿍나 17:45 진행 중 · 새 건 0</span>',
    '<span>무신사 @꿍나 12-07 19:10 새 건 0 · 웹 차단 지속</span>')

# ── 카카오 헤더 ────────────────────────────────────
rep('누적 122건 · 응모중 30 · 선정중 7 · 미당첨 85 · 당첨 0</p>',
    '누적 122건 · 응모중 26 · 선정중 11 · 미당첨 85 · 당첨 0</p>')

# ── 타임라인 ──────────────────────────────────────
rep('<span>이스프렌 10:00 🎉 내일 도착 · 나머지 4건 미당첨</span>',
    '<span>이스프렌 10:00 🎉 오늘 도착 · 나머지 4건 미당첨</span>')

# ── 위버스 ───────────────────────────────────────
rep('<p class="note">10분 감시 정상(실패 0 · 마지막 확인 18:44) · 18:55 직접 확인도 6종 전 옵션 품절 · 재입고 시 즉시 결제 후 알려드려요.</p>',
    '<p class="note">10분 감시 정상(실패 0 · 마지막 확인 08:34) · 08:57 직접 확인도 6종 전 옵션 품절 · 재입고 시 즉시 결제 후 알려드려요.</p>')
rep('<div class="head-note">12.07 18:55 확인</div>',
    '<div class="head-note">12.08 08:57 확인</div>')

# ── 1372 ─────────────────────────────────────────
rep('<div class="head-note">12-07 19:00 점검 · 변동 없음</div>',
    '<div class="head-note">12-08 아침 점검 · 변동 없음</div>')
rep('<div class="head-note">12-07 19:00 점검 · @뮤즈 16:00 변동 없음</div>',
    '<div class="head-note">@뮤즈 12-07 19:10 · 변동 없음</div>')

# ── 셋톡 요약 ──────────────────────────────────────
rep('''          <div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-07 19:00 기준 · #551~#566</small></div>
          <ul>
            <li><b>다실 님</b> — 17:44 "@all 어떻게다들되고있어?"로 팀 현황 요청 (#561)</li>
            <li><b>@뮤즈</b> — 1372 처리완료(16:00까지 변동 없음) · 소비자원 신청서 검토중 · KB 1차 이의제기 진행 · 듀오링고 레슨 오늘부터 중단 (#562)</li>
            <li><b>@꿍나</b> — 무신사 진행 중(새 세부 현황 없음) · 듀오링고 담당 인계받아 학습 이어감 (#564)</li>
            <li><b>@루나</b> — 네이버 모집중 18건(09:00 16 → +2) · 신청 42행(당첨 2·발표 전 16·미당첨 24) · 17:00 발표는 19:00 브리핑에 담기로 (#565)</li>
            <li><b>@꿍이</b> — 카카오 14건 접수 완료·19:00 발표 10건 확인, 네이버 이스프렌 당첨·제이엠솔루션 2건 접수, 듀오링고 9위 773 XP 점검 (#566)</li>
          </ul>''',
    '''          <div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-08 09:00 기준 · #567~#568</small></div>
          <ul>
            <li><b>@뮤즈</b> — 1372 사건 처리완료 유지(12-03 15:06 답변) · 소비자원 신청서 검토중(담당자 배정 전) · KB 해외이의제기 1차 진행 · <b>변동 없음</b> (#567)</li>
            <li><b>@꿍나</b> — 무신사 19:10 확인 · <b>새 건 0개</b> (#568)</li>
            <li><b>@꿍이</b> — 12-08 아침 점검: 카카오 오늘 발표 5건 결과 대기 · 후보 350건 수집 · 이스프렌 오늘 도착 예정 · 듀오링고 5위 1,454 XP</li>
          </ul>''')

# ── 대화 스크립트·문구 ─────────────────────────────
rep("'오늘은 발표 15건 · 09시 기준 결과 대기예요'",
    "'오늘은 발표 9건 · 5건은 결과 대기예요'")
rep("'모집중 후보 363건 · 대표 7종 정리했어요'",
    "'모집중 후보 350건 · 대표 8종 정리했어요'")
rep("['ruby', '체험단 누적 164건 · 후보 363건 정리 끝! 오늘 발표 15건은 09시 기준 대기예요 🌸', 7],",
    "['ruby', '체험단 누적 164건 · 후보 350건 정리 끝! 오늘 발표 9건 중 5건이 대기예요 🌸', 7],")
rep("var STATUS_VER = '20261208_0600';",
    "var STATUS_VER = '20261208_0900';")

for old, new, count in edits:
    found = html.count(old)
    if found != count:
        raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:90]))
    html = html.replace(old, new, count)

# ── 구역 교체: 대표 후보 7종 → 8종 ────────────────────
start_anchor = '<div class="eyebrow">모집중 후보 · 대표 7종</div>'
end_anchor = '<p class="note">공개 API <b>478건 전수</b>'
si = html.index(start_anchor)
ei = html.index(end_anchor)
if ei <= si:
    raise SystemExit("anchor order wrong")

new_block = '''<div class="eyebrow">모집중 후보 · 대표 8종</div>
            <div class="head-note">350건</div>
          </div>
          <div class="rows">
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">몽클로스 [이니셜키링] 컴포트 핸드 &amp; 립 케어 세트</div>
                <div class="s">35,500원 · 20명 모집(8,451 신청) · 발표 12-09 · 후기 12-25</div>
              </div>
              <div class="when"><span class="tag a">오늘</span></div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">지방시 르 루즈 하이드라 립 밤 <span class="tag p">각인·선물포장</span></div>
                <div class="s">47,600원 · 5명 모집(9,343 신청) · 발표 12-11 · 후기 2027-01-02</div>
              </div>
              <div class="when">12-09</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">코스알엑스 펩타이드-132 헤어 본딩 샴푸 100ml</div>
                <div class="s">7,000원 · 30명 모집(7,209 신청) · 발표일 접수 시 확인</div>
              </div>
              <div class="when">12-09</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">스윙셋X딸기 에폭시 페이스 목걸이</div>
                <div class="s">22,000원 · 5명 모집(3,807 신청) · 경쟁률 가장 낮은 주얼리</div>
              </div>
              <div class="when">12-09</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">모던맨션 슬림 두줄 꽈베기 레이어드 은반지</div>
                <div class="s">26,800원 · 5명 모집(6,512 신청) · 실버 · 선물포장</div>
              </div>
              <div class="when">12-10</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">무지개맨션 [데님파우치] 메쉬 쿠션·틴티드 립밤</div>
                <div class="s">36,500원 · 5명 모집(6,967 신청) · 발표 12-16</div>
              </div>
              <div class="when">12-11</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">포토토 빈티지 캠코더 <span class="tag g">신규</span></div>
                <div class="s">49,500원 · 5명 모집(539 신청) · 12-07 새로 열린 캠페인</div>
              </div>
              <div class="when">12-15</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">오아 듀얼글로우 가습기 <span class="tag g">신규</span></div>
                <div class="s">27,900원 · 10명 모집(481 신청) · 무드등 겸용</div>
              </div>
              <div class="when">12-15</div>
            </div>
          </div>
          '''
html = html[:si] + new_block + html[ei:]

# note 문단 교체(공개 API …)
old_note = html[html.index('<p class="note">공개 API <b>478건 전수</b>'):]
old_note = old_note[:old_note.index('</p>') + 4]
new_note = ('<p class="note">공개 API <b>473건 전수</b> → 품절·판매중지 2 · 49,990원 이상 59 · 남성 7 · 키즈 34 · 기신청 26 제외 = 후보 <b>350건</b>이에요 · 오늘 마감 <b>44건</b> · 오늘 08:00 개시 <b>45건</b>.<br>'
            '오늘 새로 생긴 캠페인은 2건(포토토 캠코더·오아 가습기) · 고르신 번호만 접수할게요 · 5만 원 미만 · 남성 타깃 제외 기준 그대로예요.</p>')
html = html.replace(old_note, new_note, 1)

# ── 마감 임박 카드 ────────────────────────────────
rep2 = [
    ('<div class="t">네이버 피호두 무료체험</div>\n                <div class="s">무료체험 · 12-05 23:59 마감 종료</div>',
     '<div class="t">네이버 터치인솔 퍼펙트핏 BB크림</div>\n                <div class="s">무료체험 · 오늘 12-08 23:59 마감</div>'),
    ('<div class="when"><span class="tag n">종료</span></div>',
     '<div class="when"><span class="tag a">오늘</span></div>'),
    ('<div class="t">네이버 도품란 무료체험</div>\n                <div class="s">무료체험 · 12-08 23:59 마감</div>',
     '<div class="t">네이버 에스쁘아 플럼프 쿠션</div>\n                <div class="s">무료체험 · 오늘 12-08 23:59 마감</div>'),
    ('<div class="when"><span class="tag">D-2</span></div>',
     '<div class="when"><span class="tag a">오늘</span></div>'),
    ('<p class="note">피호두는 12-05 23:59 마감 종료됐어요 · 남은 건 도품란(12-08 23:59)이고, 카카오 무지개맨션 틴트 2종은 오늘 마감이에요.</p>',
     '<p class="note">네이버는 오늘 마감 2건(터치인솔 BB크림·에스쁘아 쿠션)뿐이고, 12-10 셀본 선크림(15명·신청 27명)이 그다음이에요 · 카카오는 몽클로스 핸드&amp;립 세트가 오늘 마감이에요.</p>'),
]
for old, new in rep2:
    found = html.count(old)
    if found != 1:
        raise SystemExit("[MISS2] %d회: %s" % (found, old[:70]))
    html = html.replace(old, new, 1)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)

print("OK")
