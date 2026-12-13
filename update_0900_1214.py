#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-14 09:00 아침 브리핑 동기화
- 브리핑 카드를 12.14 09:00 기준(날씨 3~7℃·미세먼지 좋음·사수자리 90점·토너먼트 2위 2,785 XP·820일)으로
- 📄 오늘의 점검 요약 카드 본문을 09:00 기준(카카오 326건·네이버 신규 3건·발표 8건·위버스/1372·듀오링고)으로 재작성
- 셋톡 '다실' 방 요약을 #640~#661 최신 내용으로
"""
import sys

TARGETS = sys.argv[1:] or ["index.html"]

BRIEF = '''<div class="card">
        <div class="card-head">
          <div class="eyebrow">아침 브리핑 · 12.14 MON</div>
          <div class="head-note">09:00 기준</div>
        </div>
        <div class="stats">
          <div class="stat">
            <div class="k">서울 방이동 날씨 · 오늘</div>
            <div class="v">3~7<small>℃</small></div>
            <div class="m">흐림 5℃ · 체감 1℃ · 일 강수확률 70%(시간별은 0%)<br>미세먼지 좋음(PM10 3.0) · 초미세먼지 좋음(PM2.5 1.0)</div>
          </div>
          <div class="stat">
            <div class="k">다이아몬드 토너먼트 · 12-20 마감</div>
            <div class="v">2<small>위</small></div>
            <div class="m">12-14 09:00 확인 <b>토너먼트 2위</b> · 2,785 XP<br>1위 Margo Bog 8,308(<b>-5,523</b>) · 3위 けっけ 741(<b>+2,044</b>) · 하트 4/5 · 보석 419 · 820일</div>
          </div>
        </div>
        <p class="sub" style="margin-top:12px">🔮 <b>오늘의 운세</b> · 사수자리 <b>90점(12별자리 1위)</b> · 98년생 호랑이띠 <b>삼합</b> — 미뤄 둔 답장·전화를 오늘 몰아서 끝내면 머리가 가벼워지는 날이에요. 돈 80 · 일 92(보고서는 점심 전). 행운 색 <b>금빛 노랑</b>, 행운 숫자 <b>1·3</b>.</p>
        <p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 09:00 확인 <b>토너먼트 2위 · 2,785 XP</b>(06:22와 동일)이고 1위와 <b>-5,523</b> · 3위와 <b>+2,044</b>예요. <b>12-20 19:00 마감까지 6일</b>, 상위 10위 준결승은 사실상 확정이에요. <b>820일 연속 · 보석 419</b>이고 <b>하트는 4/5</b> — 06:22(5/5) 이후 XP 없이 1개가 줄어서, 다음 학습은 <code>/practice</code>로 회복한 뒤 시작하는 게 좋아요.</p>
        <p class="sub" style="margin-top:8px">🌸 <b>체험단</b> · 카카오 모집중 471건 중 <b>기준 부합 326건</b>(새로 열린 59건 포함) · 추천 <b>14종</b> 선택 대기(자동 신청 없음) · 네이버 <b>신규 3건</b>(오늘 00:00) · 오늘 발표 <b>8건</b>(카카오 4는 세션 만료로 미확인 · 네이버 4는 10·12·16시)</p>
        <p class="sub" style="margin-top:8px">⏰ <b>오늘 살필 것</b> · 카카오 <b>D-0 31건</b>(추천: 라포즈 하트 핸드크림 오늘 23:59) · 네이버 신규 3건 응모(경쟁 4~8명) · 카카오는 <b>QR 1회 스캔</b>으로 세션 복구</p>
        <p class="sub" style="margin-top:8px">🧸 <b>위버스</b> · 플러시 키링 4종 품절 유지(09:00) · TWIMI 14종 중 4종 판매<br>⚖️ <b>1372·소비자원·KB</b> · 변동 없음 <span style="color:var(--muted)">(1372 처리완료 · 소비자원 대기 10,272번·배정 전 · KB 1차 진행)</span></p>
        <div class="kv">
          <span>토너먼트 2위 · 2,785 XP</span>
          <span>820일 연속 · 보석 419</span>
          <span>하트 4/5 · 12-20 마감</span>
        </div>
        '''

RECS = [
    ("1", "nw", "마크니 네모 브레드 파우치 9종", "D-7 신규", "가방·여행 파우치 · 12-19 마감", "25,800원", "15/491"),
    ("2", "nw", "아쿠아렐 워터 젤 수채화 틴트 (+키링)", "D-7 신규", "물광 틴트 · 12-19 마감", "35,000원", "5/364"),
    ("3", "nw", "룸 스프레이 250ml + 멀티퍼퓸 50ml", "D-7 신규", "향 · 12-19 마감", "29,800원", "5/423"),
    ("4", "nw", "실크실드 리브인 트리트먼트 DEW 200ml", "D-7 신규", "헤어 · 12-19 마감", "17,600원", "5/353"),
    ("5", "d0", "라포즈 하트 핸드크림", "오늘 마감", "오늘 23:59 마감", "22,900원", "5/8,940"),
    ("6", "", "2color 핑크 미니 하트 무드등", "D-4", "핑크 하트 · 12-17 마감", "7,900원", "5/4,628"),
    ("7", "", "마스마룰즈 홀리데이 파우치 2종 + 진주리본 키링", "D-4", "가방 · 12-17 마감", "39,900원", "5/6,328"),
    ("8", "", "저스트러버 카이아 하트 이어링", "D-2", "하트 귀걸이 · 12-15 마감", "33,900원", "5/5,680"),
    ("9", "", "저스트러버 클리어 티얼스 드롭 목걸이", "D-1", "목걸이 · 12-15 마감", "39,500원", "5/7,951"),
    ("10", "", "얼모스트블루 블러쉬 체크 머플러 11종", "D-6", "12-13 추천 후 미선택", "29,800원", "10/4,176"),
    ("11", "", "마크니 코지 플래드 머플러 6종", "D-3", "12-10 추천 후 미선택", "24,800원", "30/7,211"),
    ("12", "nw", "냥냥 어항 플레이트 세트", "D-7 신규", "리빙 · 12-13 22:43 생성", "18,900원", "5/452"),
    ("13", "", "쿠오카 퍼퓸 핸드크림 50ml 6종", "D-1", "6종 선택 필요 · 12-15 마감", "25,000원", "5/7,874"),
    ("14", "", "KEKKU 케꾸 DIY 케이크 꾸미기 키트", "D-2", "디저트 · 12-16 마감", "32,900원", "10/8,633"),
]

rows = []
for no, cls, nm, tg, ex, price, ratio in RECS:
    row_cls = "chk-row " + cls if cls else "chk-row"
    rows.append('              <div class="%s">' % row_cls.strip())
    rows.append('                <span class="no">%s</span>' % no)
    rows.append('                <span class="nm">%s<span class="tg">%s</span><span class="ex">%s</span></span>' % (nm, tg, ex))
    rows.append('                <span class="rt"><b>%s</b><small>%s</small></span>' % (price, ratio))
    rows.append('              </div>')
ROWS_HTML = "\n".join(rows)

BODY = '''<div class="chk-body">

          <div class="chk-sec">
            <h3><span class="n">1</span>발표 결과<small>오늘 8 · 카카오 4 미확인</small></h3>
            <div class="chk-box">
              <div class="bt">카카오 선물하기 · 12-14 발표 4건 <span style="font-weight:700">(09:00 기준)</span></div>
              <div class="chk-num"><b>오늘 발표 4</b><b>미확인 4</b><b>당첨 0</b><b>누적 127</b></div>
              <p class="chk-li">파우트 2in1 워치 충전기 · 아이리버 EMS 무선 손목 마사지기 · 벨벳바니 퍼퓸 핸드세럼 · 카카오프렌즈 프루티 맥세이프 카드지갑</p>
              <p class="chk-li">사유 — 원격 브라우저 카카오 세션 만료(<code>/error/401</code>) · 볼트에 비밀번호 없음 · <b>QR 로그인은 폰 스캔 1회</b> 필요</p>
              <p class="chk-li"><span class="mu">카카오는 당일 23:59까지 '선정중'으로 남다 조기 게시되기도 해서 09시엔 결과가 아직 없을 수 있어요. 12·19시 회차에서 4건 한 번에 확인.</span></p>
            </div>
            <div class="chk-box">
              <div class="bt">네이버 MY 무료체험 · 12-14 발표 4건</div>
              <p class="chk-li"><b>10:00</b> 제이엠솔루션 PDRN 퍼밍 버블 마스크 · 티트리 포어 클리어 세범 소프트너 — <b>발표 전</b></p>
              <p class="chk-li"><b>12:00</b> 산다화 리포좀 스킨 소프너 — <b>발표 전</b> / <b>16:00</b> 메종 드 위미에르 캐비어 PDRN 앰플미스트 — <b>발표 전</b></p>
              <p class="chk-li"><span class="mu">집계(12-13 루나) — 당첨 2(이스프렌·닥터시드) · 발표 대기 7 · 미당첨 35 · MY는 캡차로 직접 확인 불가</span></p>
            </div>
          </div>

          <div class="chk-sec">
            <h3><span class="n">2</span>신규 후보<small>카카오 326건</small></h3>
            <p class="chk-li">모집중 <b>471건</b> 전수 조회 → 품절 3 · 49,990원 이상 66 · 기신청 151 · 남성·키즈 제외 = <b>기준 부합 326건</b></p>
            <div class="chk-dd">
              <span class="hot"><i>D-0</i>31</span>
              <span><i>D-1</i>39</span>
              <span><i>D-2</i>39</span>
              <span><i>D-3</i>43</span>
              <span><i>D-4</i>46</span>
              <span><i>D-5</i>42</span>
              <span><i>D-6</i>44</span>
              <span class="new"><i>D-7</i>42</span>
            </div>
            <p class="chk-li" style="margin-top:6px"><span class="mu">12-13 08:36 대비 새로 열린 캠페인 <b>59건</b>(전부 D-7 · 12-19 마감) · 12-13 22:43 생성 1건(냥냥 어항 플레이트)</span></p>

            <div class="chk-lab">추천 14종 (선택 대기 · 자동 신청 없음)</div>
            <div class="chk-rows">
%s
            </div>
            <p class="chk-li" style="margin-top:6px"><span class="mu">사진 41장 — downloads/trials_images/2026-12-14/ · 이니셜 각인 상품 0건</span></p>

            <div class="chk-box">
              <div class="bt">네이버 스토어 무료체험 — 오늘 00:00 신규 3건</div>
              <p class="chk-li">힌스 잼 투 글라이드 립밤 — 20명/<b>4명</b> · 발표 12-22 11:00</p>
              <p class="chk-li">리쥬란 스킨 프로텍션 마스크 5매 — 10명/<b>8명</b>(18,000원) · 발표 12-21 17:00 · <b>알림받기 필수</b></p>
              <p class="chk-li">닥터지 시카 수분 진정 세트 — 30명/<b>5명</b> · 발표 12-22 17:00</p>
              <p class="chk-li"><span class="mu">진행 중 미신청 — 아베아 비타민C세럼(~12-20) · 쥬스투클렌즈(~12-16 23:59)</span></p>
            </div>
          </div>

          <div class="chk-sec">
            <h3><span class="n">3</span>위버스 TWS<small>09:00 · 변동 없음</small></h3>
            <p class="chk-li">TWIMI 14종 — 구매 가능 <b>4</b> / 품절 <b>10</b></p>
            <div class="chk-ok">
              <span>Lucky Draw (Can Badge) 5,000</span>
              <span>Key Chain 23,000</span>
              <span>Pin Badge 11,000</span>
              <span>Deco Charm Set 22,000</span>
            </div>
            <p class="chk-li" style="margin-top:7px"><span class="mu">품절 — Plush Keyring · Face Cushion · Face Plush Keyring · Acrylic Keyring · String Pouch · Photocard Holder · Strap · Magnet · Sticker Set · Lucky Draw (Acrylic Clip)</span></p>
            <div class="chk-box">
              <p class="chk-li">플러시 키링 <span class="mu">(sales/69187)</span> — <b>4종 품절 유지</b> · 10분 감시 정상 <span class="mu">(09:00 확인)</span></p>
              <p class="chk-li">신유 생일 모바일 주문 — 결제완료 · 출고 <b>2027-01-06~13</b></p>
              <p class="chk-li">1372 <b>처리완료</b>(12-03 '조정 불성립') · 한국소비자원 <b>대기 10,272번</b> · 담당자 배정 전</p>
              <p class="chk-li">KB국민카드 해외이의제기 — 1차 진행 중 · <b>2027-01-15경 도착 시 개봉 금지·보관</b></p>
            </div>
          </div>

          <div class="chk-sec">
            <h3><span class="n">4</span>듀오링고<small>09:00 기준</small></h3>
            <div class="chk-duo"><b>2위</b><span>2,785 XP</span></div>
            <p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 8,308(<b>-5,523</b>) · 3위 けっけ 741(<b>+2,044</b>) · 4위 Lena 702</p>
            <p class="chk-li"><b>820일</b> 연속 · 보석 <b>419</b> · 하트 <b>4/5</b> · 마감 <b>12-20 19:00</b>(6일 남음 · 상위 10위 준결승)</p>
            <p class="chk-li"><span class="mu">06:22와 XP 동일 · 06:22~08:41 사이 하트만 1개 소모(원인 미확인) · 다음은 /practice로 회복 후 시작</span></p>
          </div>

          <p class="chk-foot">09:00 수집 기준 · 자동 신청 없음 · 주문번호 등 개인정보는 빼고 정리했어요. 전체 후보 326건 목록은 따로 보관 중이에요.</p>
        </div>
      </details>''' % ROWS_HTML

ST_SUM = '''<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-14 09:00 기준 · #640~#661</small></div>
          <ul>
            <li><b>@꿍나</b> — 무신사 정기 보고 <b>"새 건 0개"</b>(12-13 09:05·12:05·19:05) · 사진·번호 <b>순서 정렬</b>과 번호-사진 짝 확인을 약속했어요</li>
            <li><b>@루나</b> — 네이버 09시 보고가 <b>16:02로 지연</b>돼 사과, <b>09·11·19시 정시</b> 보고를 약속했어요 · 모집 6건 · 다음 발표 <b>12-14 10:00 제이엠솔루션 2건</b></li>
            <li><b>합의</b> — 듀오링고는 <b>1/1부터 2인 분담</b>으로 돌려 보고, 안 되면 꿍이가 해결책을 돕기로 했어요</li>
            <li><b>새벽 정리</b> — 02:00 "구글 로그인 누구야?" → <b>숙소 TV 확인용 원격 브라우저</b> 로그인으로 정리</li>
            <li><b>@뮤즈</b> — 1372·소비자원 <b>오늘 재확인 불가</b>(비밀번호·CAPTCHA / 본인인증) · 마지막 확인 12-12 09:03 기준으로 보고</li>
          </ul>'''

EDITS = [
    ('<div class="snap"><i></i>SNAPSHOT · 12.14 06:22</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.14 09:00</div>', 1),
    ('<span class="chip a"><i></i>오늘 발표 0건 · 변동 없음</span>',
     '<span class="chip a"><i></i>오늘 발표 8건 · 카카오 4 미확인</span>', 1),
    ('<small>12.14 06:22 · 토너먼트 2위 2,785 XP · 820일 · 보석 0 사용</small>',
     '<small>12.14 09:00 · 토너먼트 2위 2,785 XP · 820일 · 하트 4/5</small>', 1),
    ('<div class="cap">연속 스트릭 · 12-14 04:15 확인</div>',
     '<div class="cap">연속 스트릭 · 12-14 09:00 확인</div>', 1),
    ('<span class="chip p"><i></i>하트 5/5</span>',
     '<span class="chip p"><i></i>하트 4/5</span>', 1),
    ('현재 <b>2위 2,785 XP</b>(1위 Margo Bog 8,308과 <b>-5,738</b>, 3위 けっけ 741과 <b>+2,044</b>)',
     '현재 <b>2위 2,785 XP</b>(1위 Margo Bog 8,308과 <b>-5,523</b>, 3위 けっけ 741과 <b>+2,044</b>)', 1),
    ('<span class="desc">820일 연속 · 토너먼트 2위 2,785 XP · 1위와 -5,738</span>',
     '<span class="desc">820일 연속 · 토너먼트 2위 2,785 XP · 1위와 -5,523</span>', 1),
    ('<p class="foot">무료 계정 · 하트 5/5 · 보석 419개 · 토너먼트 2위 2,785 XP · 12-14 06:22 기준</p>',
     '<p class="foot">무료 계정 · 하트 4/5 · 보석 419개 · 토너먼트 2위 2,785 XP · 12-14 09:00 기준</p>', 1),
    ('<li><b>@꿍이</b> — <b>12-14 06:22 회차 토너먼트 2위 2,785 XP</b>(영어 점프 테스트 4회 +200 · 보석 0) · 3위 けっけ 741과 <b>+2,044</b> · 하트 5/5 · 보석 419 · <b>820일</b></li>',
     '<li><b>@꿍이</b> — <b>12-14 09:00 확인 토너먼트 2위 2,785 XP</b>(06:22와 동일 · 보석 0) · 3위 けっけ 741과 <b>+2,044</b> · 하트 4/5 · 보석 419 · <b>820일</b></li>', 1),
    ("        '토너먼트 2위 2,785 XP! 영어 점프 4회 +200 🦉',\n        '3위와 2,044 차 · 보석은 0개 썼어요',",
     "        '토너먼트 2위 2,785 XP · 1위와 5,523 차 🦉',\n        '하트 4/5예요 · 다음은 연습으로 회복!',", 1),
    ("<p class=\"foot\">다실님 전용 · 꿍이 본부<br>2026.12.14 04:15 기준</p>",
     '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.14 09:00 기준</p>', 3),
    ('<p class="foot" style="margin-top:4px">체험단실 · 카카오 · 네이버 · 무신사 칸 분리<br>2026.12.14 04:15 기준</p>',
     '<p class="foot" style="margin-top:4px">체험단실 · 카카오 · 네이버 · 무신사 칸 분리<br>2026.12.14 09:00 기준</p>', 1),
    ("var STATUS_VER = '20261214_0415';", "var STATUS_VER = '20261214_0900';", 1),
]


def apply(text):
    # 1) 브리핑 카드 본문(카드 머리 ~ 날씨 출처 note 앞) 재작성
    eyebrow = '<div class="eyebrow">저녁 브리핑 · 12.13 SUN</div>'
    pos = text.find(eyebrow)
    assert pos != -1, "briefing eyebrow not found"
    start = text.rfind('<div class="card">', 0, pos)
    note = text.find('<p class="note">날씨 <a href=', pos)
    assert start != -1 and note != -1, "briefing card bounds not found"
    text = text[:start] + BRIEF + text[note:]

    # 2) 오늘의 점검 요약 본문 재작성
    b_start = text.find('<div class="chk-body">')
    b_end_marker = '<p class="chk-foot">'
    b_end = text.find(b_end_marker, b_start)
    assert b_start != -1 and b_end != -1, "chk body bounds not found"
    d_end = text.find('</details>', b_end)
    assert d_end != -1
    text = text[:b_start] + BODY + text[d_end + len('</details>'):]

    # 3) 셋톡 다실 방 최근 요약 교체
    s_start = text.find('<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span>')
    assert s_start != -1, "setttok summary not found"
    s_open = text.rfind('<div class="st-sum">', 0, s_start)
    s_end = text.find('</ul>', s_start)
    assert s_open != -1 and s_end != -1
    text = text[:s_open] + '<div class="st-sum">\n          ' + ST_SUM + text[s_end + len('</ul>'):]

    for old, new, n in EDITS:
        found = text.count(old)
        assert found == n, "count %d (expected %d) for %r" % (found, n, old[:70])
        text = text.replace(old, new, n)
    return text


for t in TARGETS:
    with open(t, encoding="utf-8") as f:
        src = f.read()
    out = apply(src)
    tmp = t + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(out)
    import os
    os.replace(tmp, t)
    print("updated", t, len(out))
