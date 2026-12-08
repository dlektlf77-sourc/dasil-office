#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-09 09:00 아침 브리핑 반영
- 12-08 카카오 발표 9건 전원 미당첨 → 누적 123(응모 20·선정중 13·미당첨 90·당첨 0)
- 오늘(12-09) 발표 카카오 7 · 네이버 5 미게시 · 후보 335건 · 네이버 신규 쥬스투클렌즈
- 날씨 5℃ 이슬비 / 운세 호랑이띠 64 · 사수자리 83 / 셋톡 #571~#577 / 출국일
- 듀오링고 06:00 데이터(3위 2,742 XP · 815일 · 04:50 reCAPTCHA 정지) 유지
"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더·기준 시각 ────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.09 06:00</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.09 09:00</div>')
rep('<span>5개 방 · 12.09 06:00 기준</span>',
    '<span>5개 방 · 12.09 09:00 기준</span>')
rep('<div class="eyebrow">오늘 브리핑 · 12.08 TUE</div>',
    '<div class="eyebrow">오늘 브리핑 · 12.09 WED</div>')
rep('<span class="chip a"><i></i>오늘 발표 9건 · 대기 5</span>',
    '<span class="chip a"><i></i>오늘 발표 12건 · 결과 대기</span>')

# ── 날씨·미세먼지 ─────────────────────────────────
rep('<div class="v">11<small>℃</small></div>',
    '<div class="v">5<small>℃</small></div>')
rep('<div class="m">이슬비 · 체감 7℃ · 일몰 17:13<br>최저 9℃ · 최고 12℃ · 하루 종일 비 · 우산 필수</div>',
    '<div class="m">이슬비 · 체감 3℃ · 일몰 17:13<br>최저 4℃ · 최고 7℃ · 오후부터 흐림 · 우산 챙겨요</div>')
rep('<div class="m">PM10 3 µg/m³ · PM2.5 통신장애<br>08:00 송파구 측정 · 좋음 · 비는 하루 종일</div>',
    '<div class="m">초미세 1 · 미세 3 µg/m³<br>09:00 송파구 측정 · 좋음 · 마스크 걱정 없어요</div>')

# ── 오늘의 운세 ───────────────────────────────────
rep('<p class="sub" style="margin-top:12px">🐯 <b>오늘의 운세</b> · 1998년생 호랑이띠 · 사수자리<br><b>정관운 · 길</b> — 성실함과 기본기가 빛나는 날이에요. 귀인의 도움으로 막힌 일이 풀려요. 비는 하루 종일 이어져요.</p>',
    '<p class="sub" style="margin-top:12px">🐯 <b>오늘의 운세</b> · 1998년생 호랑이띠 · 사수자리<br><b>호랑이띠 64점</b> — 주변의 도움이 들어오는 날, 문서는 한 번 더 확인해요 · <b>사수자리 83점</b> — 예약·취소 규정을 한 번 더 확인하면 탈 없이 굴러가요. 오늘은 출국일이라 서두르지 않는 게 좋아요.</p>')
rep('<span>행운색 빨강 · 남색</span>',
    '<span>행운색 남색 · 짙은 파랑</span>')
rep('<span>행운 숫자 6 · 7</span>',
    '<span>행운 숫자 1</span>')

# ── 룸 인덱스 ─────────────────────────────────────
rep('<span class="desc">카카오 122 · 네이버 44 · 무신사 20 · 후보 350</span>',
    '<span class="desc">카카오 123 · 네이버 44 · 무신사 20 · 후보 335</span>')
rep('<span class="desc">조정 불성립 · 소비자원 검토중 · KB 이의제기</span>',
    '<span class="desc">1372 처리완료 · 소비자원 검토중 · KB 1차 진행</span>')

# ── 체험단 히어로·플랫폼 카드 ─────────────────────────
rep('<h2>체험단 누적 <b>186건</b><br>모집중 후보 <b>350건</b></h2>',
    '<h2>체험단 누적 <b>123건</b><br>모집중 후보 <b>335건</b></h2>')
rep('<span class="chip a"><i></i>카카오 122</span>',
    '<span class="chip a"><i></i>카카오 123</span>')
rep('<span class="pv">122<small>건</small></span>',
    '<span class="pv">123<small>건</small></span>')
rep('<span class="pm">응모중 26 · 선정중 11<br>미당첨 85 · 당첨 0</span>',
    '<span class="pm">응모중 20 · 선정중 13<br>미당첨 90 · 당첨 0</span>')

# ── 오늘 발표 결과 카드 ──────────────────────────────
rep('<div class="eyebrow" style="color:#B37E7A">오늘 발표 결과 · 12-08</div>',
    '<div class="eyebrow" style="color:#B37E7A">오늘 발표 결과 · 12-09</div>')
rep('<p class="big">오늘 9건 중 <b>5건 결과 대기</b></p>',
    '<p class="big">오늘 카카오 7 · 네이버 5 <b>결과 미게시</b></p>')
rep('<p class="sub">카카오 5건(VT 시카 아이크림 · 베이비 헤어 브러쉬 · 실크실드 샴푸 · 퍼퓸 핸드크림 · 뮤드 엔젤 글레이즈)은 <b>오늘 23:59 발표</b>로 아직 결과가 없어요<br>나머지 4건은 <b>미당첨 확정</b> · 네이버는 <b>오늘 발표 0건</b> · 어제 당첨된 이스프렌은 <b>오늘 도착 예정</b></p>',
    '<p class="sub">어제(12-08) 발표 9건은 <b>전원 미당첨</b>으로 확정됐어요 · 새 당첨 0건<br>'
    '오늘 카카오 7건은 <b>23:59 발표</b>, 네이버 5건은 <b>10시·12시 발표</b>라 09:00 기준 아직 결과가 없어요</p>')
rep('<span>카카오 누적 122건 · 응모중 26 · 선정중 11</span>',
    '<span>카카오 누적 123건 · 응모중 20 · 선정중 13</span>')
rep('<span>무신사 @꿍나 12-07 19:10 새 건 0 · 웹 차단 지속</span>',
    '<span>무신사 @꿍나 12-08 19:08 새 건 0 · 웹 차단 지속</span>')

# ── 카카오 플랫폼 카드 ───────────────────────────────
rep('<div class="head-note">누적 122건</div>',
    '<div class="head-note">누적 123건</div>')
rep('누적 122건 · 응모중 26 · 선정중 11 · 미당첨 85 · 당첨 0</p>',
    '누적 123건 · 응모중 20 · 선정중 13 · 미당첨 90 · 당첨 0</p>')
rep('<div><b>37</b><span>진행중/선정중</span></div>',
    '<div><b>33</b><span>진행중/선정중</span></div>')
rep('<div><b>85</b><span>미당첨</span></div>',
    '<div><b>90</b><span>미당첨</span></div>')

# ── 최근 접수 완료 note·타임라인 ─────────────────────
rep('12-04 13건은 전부 미당첨이었어요 · 다음 발표는 12-07(월) 10건이에요.</p>',
    '12-04 13건·12-07 10건·12-08 9건 모두 미당첨이었어요 · 오늘 7건이 다음 발표예요.</p>')
rep('<div class="c">퍼리키 실크실드 글로우 샴푸<span>11-30 접수분 · 26,400원 · 발송 12-09 이내 · 후기 12-24 마감</span></div>',
    '<div class="c">카카오 9건 <b>전원 미당첨</b><span>12-08 발표 9건 모두 LOSE · 새 당첨 0</span></div>')
rep('<div class="c">도넛 무드등 · 수집미학 · 아로마티카<span>3건 · 12-01 접수분 포함</span></div>',
    '<div class="c">카카오 7건 · <b>23:59 발표</b><span>스마텍 보조배터리 · 테일러센츠 디퓨저 · 춘식 가습기 · 아로마티카 · 도넛 무드등 · 수집미학 · 핑크플로럴</span></div>')

# ── 네이버 카드 ───────────────────────────────────
rep('<div class="head-note">누적 36건</div>',
    '<div class="head-note">누적 44건</div>')
rep('남성용 제외 · MY 42행(중복 표시 포함 · 당첨 1 · 대기 약 21 · 미당첨 약 19) · 오늘 5건 09:00 미게시</p>',
    '남성용 제외 · MY 44행(중복 표시 포함 · 당첨 1 · 대기 약 21 · 미당첨 약 22) · 오늘 5건 09:00 미게시</p>')
rep('<div class="dday">D-6</div>',
    '<div class="dday">D-4</div>')
rep('''            <div class="tl-item on">
              <div class="d">12-07</div><div class="line"></div>
              <div class="c">이스프렌 <b>당첨</b> · 뮤에이 2건 · 산다화 · 과일나라 미당첨<span>이스프렌 10:00 🎉 오늘 도착 · 나머지 4건 미당첨</span></div>
            </div>''',
    '''            <div class="tl-item on">
              <div class="d">12-07</div><div class="line"></div>
              <div class="c">이스프렌 <b>당첨</b> · 뮤에이 2건 · 산다화 · 과일나라 미당첨<span>이스프렌 10:00 🎉 12-08 도착 완료 · 나머지 4건 미당첨</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-08</div><div class="line"></div>
              <div class="c">네이버 발표 0건<span>12-08은 결과 게시 없음 · 12-09 08:52 기준 변동 없음</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-09</div><div class="line"></div>
              <div class="c">바람의섬 · 토르홉 · 셀본 · 바이위시트렌드 2건<span>10시·12시 발표 · 09:00 기준 미게시</span></div>
            </div>''')

# ── 마감 임박 카드(네이버) ───────────────────────────
rep('<div class="head-note">오늘 · 12-08</div>',
    '<div class="head-note">12-09 신규 · 여유</div>')
rep('''            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">네이버 터치인솔 퍼펙트핏 BB크림</div>
                <div class="s">무료체험 · 오늘 12-08 23:59 마감</div>
              </div>
              <div class="when"><span class="tag a">오늘</span></div>
            </div>
            <div class="row">
              <i class="dot"></i>
              <div class="body">
                <div class="t">네이버 에스쁘아 플럼프 쿠션</div>
                <div class="s">무료체험 · 오늘 12-08 23:59 마감</div>
              </div>
              <div class="when"><span class="tag a">오늘</span></div>
            </div>''',
    '''            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">쥬스투클렌즈 무료체험 <span class="tag g">신규</span> <span class="tag p">핑크·로즈</span></div>
                <div class="s">수분·톤업 선크림 / PDRN 앰플·크림 · 300명 모집(신청 5명) · 12-16 23:59 마감 · 발표 12-21 17:00</div>
              </div>
              <div class="when">12-16</div>
            </div>
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">네이버 오늘 발표 5건</div>
                <div class="s">바람의섬 토너패드 · 토르홉 팩듀오(10시) / 셀본 캐비어 아이크림 · 바이위시트렌드 2건(12시)</div>
              </div>
              <div class="when"><span class="tag a">오늘</span></div>
            </div>''')
rep('<p class="note">네이버는 오늘 마감 2건(터치인솔 BB크림·에스쁘아 쿠션)뿐이고, 12-10 셀본 선크림(15명·신청 27명)이 그다음이에요 · 카카오는 몽클로스 핸드&amp;립 세트가 오늘 마감이에요.</p>',
    '<p class="note">쥬스투클렌즈는 12-09 00:00에 열린 따끈한 건이라 <b>경쟁률이 아직 낮아요</b>(신청 5명 / 300명) · 응모는 게시글 댓글이고, 댓글에 실제 후기 문구가 있는 줄만 내 접수분이에요.<br>다음은 12-10 18시 로이어 → 12-11 16시 닥터시드 블랙빈 → 12-14 10시 제이엠솔루션 2건이에요.</p>')

# ── 위버스 ───────────────────────────────────────
rep('<p class="note">10분 감시 정상(실패 0 · 마지막 확인 08:34) · 08:57 직접 확인도 6종 전 옵션 품절 · 재입고 시 즉시 결제 후 알려드려요.</p>',
    '<p class="note">10분 감시 정상(실패 0 · 마지막 확인 09:00) · 09:00 직접 확인도 6종 전 옵션 품절 · 장바구니 4종 그대로 대기 중이에요 · 재입고 시 즉시 결제 후 알려드려요.</p>')
rep('<div class="head-note">12.08 08:57 확인</div>',
    '<div class="head-note">12.09 09:00 확인</div>')

# ── 1372 ────────────────────────────────────────
rep('<h2>사건 <b>2026-062****</b><br>답변 완료 · 조정 불성립</h2>',
    '<h2>사건 <b>2026-062****</b><br>처리완료 · 조정 불성립</h2>')
rep('<div class="head-note">12-08 아침 점검 · 변동 없음</div>',
    '<div class="head-note">12-09 아침 점검 · 변동 없음</div>')
rep('<div class="head-note">@뮤즈 12-07 19:10 · 변동 없음</div>',
    '<div class="head-note">@뮤즈 12-09 08:00 · 변동 없음</div>')

# ── 일본 여행 ────────────────────────────────────
rep('<div class="eyebrow">12월 일본 여행 · 12/09~12</div>\n          <div class="head-note">D-2</div>',
    '<div class="eyebrow">12월 일본 여행 · 12/09~12</div>\n          <div class="head-note">오늘 출국 · D-DAY</div>')
rep('<p class="note">출발이 2일 남았어요 · 정하시면 바로 예약까지 챙길게요.</p>',
    '<p class="note"><b>오늘 21:00 OZ118 · 인천 T2 출국</b>이에요 — 18:00까지 공항 도착 목표로 여권·eSIM·부츠를 챙겨요.<br>숙소·eSIM은 아직 선택 대기예요 · 정하시면 바로 예약까지 챙길게요.</p>')

# ── 셋톡 요약 ─────────────────────────────────────
rep('''          <div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-08 09:00 기준 · #567~#568</small></div>
          <ul>
            <li><b>@뮤즈</b> — 1372 사건 처리완료 유지(12-03 15:06 답변) · 소비자원 신청서 검토중(담당자 배정 전) · KB 해외이의제기 1차 진행 · <b>변동 없음</b> (#567)</li>
            <li><b>@꿍나</b> — 무신사 19:10 확인 · <b>새 건 0개</b> (#568)</li>
            <li><b>@꿍이</b> — 12-08 아침 점검: 카카오 오늘 발표 5건 결과 대기 · 후보 350건 수집 · 이스프렌 오늘 도착 예정 · 듀오링고 5위 1,649 XP</li>
          </ul>''',
    '''          <div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-09 09:00 기준 · #571~#577</small></div>
          <ul>
            <li><b>밤사이 새 글 없음</b> — #571~#577 모두 12-08 글 · 마지막은 #577(@뮤즈 응답)</li>
            <li><b>@꿍나</b> — 무신사 09:15 새 건 33개 → 12:10·19:08 확인 <b>0개</b> (#571·#572·#574)</li>
            <li><b>@뮤즈</b> — 1372 처리완료 유지 · 소비자원 신청서 검토중 · KB 1차 이의제기 진행 · <b>변동 없음</b> (#573·#577)</li>
            <li><b>@꿍이</b> — 12-09 아침 점검: 어제 카카오 9건 전원 미당첨 · 오늘 7건 미게시 · 후보 335건 · 셋톡 듀오링고방 새 글 0건</li>
          </ul>''')

# ── 대화 스크립트·문구 ─────────────────────────────
rep("'다실님, 12-07 아침 브리핑 올렸어요 🐰',",
    "'다실님, 12-09 아침 브리핑 올렸어요 🐰',")
rep("'오늘은 발표 9건 · 5건은 결과 대기예요',",
    "'오늘은 카카오 7 · 네이버 5건 결과 대기예요',")
rep("'오늘 발표 카카오 10 · 네이버 5 · 09시 미게시',",
    "'오늘 발표 카카오 7 · 네이버 5 · 09시 미게시',")
rep("'카카오 108 · 네이버 36 · 무신사 20 🌸',",
    "'카카오 123 · 네이버 44 · 무신사 20 🌸',")
rep("'모집중 후보 350건 · 대표 8종 정리했어요'",
    "'모집중 후보 335건 · 대표 8종 정리했어요'")
rep("'사이트 답변만 조용히 기다려요',",
    "'1372는 처리완료, 소비자원만 기다려요',")
rep("['kkungi', '다실님, 12-07 아침 브리핑 준비됐어요 🐰 오늘은 하루 종일 비예요', 0],",
    "['kkungi', '다실님, 12-09 아침 브리핑 준비됐어요 🐰 오늘 21시 출국이에요', 0],")
rep("['ruby', '체험단 누적 164건 · 후보 350건 정리 끝! 오늘 발표 9건 중 5건이 대기예요 🌸', 7],",
    "['ruby', '체험단 누적 123건 · 후보 335건 정리 끝! 어제 9건은 전원 미당첨, 오늘 12건 대기예요 🌸', 7],")
rep("var STATUS_VER = '20261209_0600';",
    "var STATUS_VER = '20261209_0900';")

for old, new, count in edits:
    found = html.count(old)
    if found != count:
        raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:90]))
    html = html.replace(old, new, count)

# ── 구역 교체: 대표 후보 8종 ──────────────────────────
start_anchor = '<div class="eyebrow">모집중 후보 · 대표 8종</div>'
end_anchor = '<p class="note">공개 API <b>473건 전수</b>'
si = html.index(start_anchor)
ei = html.index(end_anchor)
if ei <= si:
    raise SystemExit("anchor order wrong")

items = [
    ("몽클로스 [이니셜키링] 펩타이드 플렁핌 립 세럼 10g 2종 택1", "이니셜", "p",
     "19,200원 · 20명 모집(7,644 신청) · 발표 12-10 · 후기 12-26 · 옵션 피치누드/퍼피 · 클리어/하트 키링",
     '<span class="tag a">오늘</span>', "a"),
    ("정샘물 new 컬러 뉴클래식 샤인 립스틱", "워시드 핑크", "p",
     "25,500원 · 10명 모집(515 신청) · 발표 12-17 · 후기 2027-01-05", "12-16", "g"),
    ("저스트러버 카이아 하트 이어링", "주얼리", "g",
     "33,900원 · 5명 모집(325 신청) · 발표 12-21 · 옵션 실버/THANK YOU · 진주귀걸이 증정", "12-16", "g"),
    ("트렌데코 핑크 쁘띠 미니 하트 무드등", "핑크", "p",
     "8,900원 · 5명 모집(362 신청) · 발표 12-21 · 옵션 2.핑크 M", "12-16", "g"),
    ("마크니 [오픈특가] 이어 워머 7종 귀도리", "", "",
     "24,800원 · 35명 모집(498 신청) · 발표 12-17 · 7색(핑크 없음)", "12-16", "g"),
    ("라라르떼 헬로키티 설향 딸기 750g", "", "",
     "31,800원 · 10명 모집(553 신청) · 발표 12-17", "12-16", "g"),
    ("정미소 KEKKU 케꾸 DIY 케이크 꾸미기 키트", "", "",
     "32,900원 · 10명 모집(573 신청) · 발표 12-17", "12-16", "g"),
    ("포토토 미니 카메라 소형 고화질", "", "",
     "47,000원 · 5명 모집(554 신청) · 발표 12-21 · 옵션 블랙", "12-16", "g"),
]

rows = []
for title, tag, cls, sub, when, dot in items:
    tag_html = (' <span class="tag %s">%s</span>' % (cls, tag)) if tag else ""
    when_html = when if when.startswith("<") else when
    rows.append('''            <div class="row">
              <i class="dot %s"></i>
              <div class="body">
                <div class="t">%s%s</div>
                <div class="s">%s</div>
              </div>
              <div class="when">%s</div>
            </div>''' % (dot, title, tag_html, sub, when_html))

new_block = ('<div class="eyebrow">모집중 후보 · 대표 8종</div>\n'
             '            <div class="head-note">335건</div>\n'
             '          </div>\n'
             '          <div class="rows">\n' + "\n".join(rows) + '\n          </div>\n          ')
html = html[:si] + new_block + html[ei:]

# note 문단 교체
old_note = ('<p class="note">공개 API <b>473건 전수</b> → 품절·판매중지 2 · 49,990원 이상 59 · 남성 7 · 키즈 34 · 기신청 26 제외 = 후보 <b>350건</b>이에요 · 오늘 마감 <b>44건</b> · 오늘 08:00 개시 <b>45건</b>.<br>'
            '오늘 새로 생긴 캠페인은 2건(포토토 캠코더·오아 가습기) · 고르신 번호만 접수할게요 · 5만 원 미만 · 남성 타깃 제외 기준 그대로예요.</p>')
new_note = ('<p class="note">공개 API <b>472건 전수</b> → 판매중지·품절 2 · 49,990원 이상 59 · 남성 7 · 키즈 34 · 기신청 20 제외 = 후보 <b>335건</b>이에요 · 오늘 마감 <b>46건</b> · 오늘 08:00 개시 <b>43건</b>.<br>'
            '오늘 마감 급한 건 <b>코스알엑스 펩타이드-132 샴푸·트리트먼트(각 7,000원 · 30명/약 7,800명)</b>과 몽클로스 립 세럼이에요 · 12-08 09:00 이후 새 캠페인은 0건 · 고르신 번호만 접수할게요.</p>')
if html.count(old_note) != 1:
    raise SystemExit("[MISS-note] %d회" % html.count(old_note))
html = html.replace(old_note, new_note, 1)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)

print("OK")
