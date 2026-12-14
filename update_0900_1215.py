#!/usr/bin/env python3
# 다실 오피스 동기화 — 2026-12-15 09:00 아침 브리핑
import io

P = 'index.html'
s = io.open(P, encoding='utf-8').read()
orig = s
miss = []

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n < count:
        miss.append(old[:70])
        return False
    s = s.replace(old, new, count)
    return True

def between(a, b, new):
    """a(포함) 와 b(미포함) 사이를 new로 바꾼다. a는 유지."""
    global s
    i = s.find(a)
    j = s.find(b, i + 1) if i >= 0 else -1
    if i < 0 or j < 0:
        miss.append('between:' + a[:50])
        return False
    s = s[:i] + new + s[j:]
    return True

# ── 1) 헤더·버전 ───────────────────────────────────────────
rep('SNAPSHOT · 12.15 06:16', 'SNAPSHOT · 12.15 09:00')
rep("var STATUS_VER = '20261215_0616';", "var STATUS_VER = '20261215_0900';")
s = s.replace('2026.12.15 00:18 기준', '2026.12.15 09:00 기준')
rep('<span>5개 방 · 12.15 00:18 기준</span>', '<span>5개 방 · 12.15 09:00 기준</span>')

# ── 2) 히어로 칩 ──────────────────────────────────────────
rep('<span class="chip a"><i></i>오늘 발표 8건 · 카카오 4 미확인</span>',
    '<span class="chip a"><i></i>오늘 발표 3건 · 어제 4건 미확인</span>')

# ── 3) 아침 브리핑 카드 ────────────────────────────────────
rep('<div class="eyebrow">아침 브리핑 · 12.14 MON</div>', '<div class="eyebrow">아침 브리핑 · 12.15 TUE</div>')
rep('<div class="v">3~7<small>℃</small></div>', '<div class="v">3~8<small>℃</small></div>')
rep('<div class="m">흐림 5℃ · 체감 1℃ · 일 강수확률 70%(시간별은 0%)<br>미세먼지 좋음(PM10 3.0) · 초미세먼지 좋음(PM2.5 1.0)</div>',
    '<div class="m">현재 3℃ 흐림 · 15시 이슬비 5%(그 외 강수 0%)<br>미세먼지 좋음(PM10 5.0) · 초미세먼지 좋음(PM2.5 1.0)</div>')
rep('<div class="m">12-15 06:16 확인 <b>토너먼트 2위</b> · 4,543 XP<br>',
    '<div class="m">12-15 09:00 확인 <b>토너먼트 2위</b> · 4,543 XP<br>')

# 운세
rep('🔮 <b>오늘의 운세</b> · 사수자리 <b>90점(12별자리 1위)</b> · 98년생 호랑이띠 <b>삼합</b> — 미뤄 둔 답장·전화를 오늘 몰아서 끝내면 머리가 가벼워지는 날이에요. 돈 80 · 일 92(보고서는 점심 전). 행운 색 <b>금빛 노랑</b>, 행운 숫자 <b>1·3</b>.',
    '🔮 <b>오늘의 운세</b> · 98년생 호랑이띠 <b>97점 대길</b>(<b>육합</b>) — 행운 색 <b>남색</b>, 행운 숫자 <b>1</b> · 사수자리 <b>68점</b>(연보라 · <b>3·7</b>).')

# 오늘의 핵심
between('🦉 <b>오늘의 핵심</b> · 06:16 확인',
        '</p>',
        '🦉 <b>오늘의 핵심</b> · 09:00 확인 <b>토너먼트 2위 · 4,543 XP</b>(06:16 4,543 → <b>변동 없음</b> · 09시 회차는 이 브리핑 뒤 착수)이고 1위와 <b>-8,557</b> · 3위와 <b>+3,278</b>이에요. 1위(Margo 8,705 → <b>13,100</b>)가 새벽에 크게 뛰어 <b>1위 탈환은 사실상 어려움</b>, 목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 5일</b>. <b>821일 연속 · 보석 434</b>(결제 0) · 하트 <b>4/5</b> — 점프는 <b>보석 0</b>으로 계속 돌릴 수 있고(유닛 8·9·섹션 8 스킵 대기), <b>퀘스트 3종을 채운 직후</b>에 몰아 돌리면 2배 부스트가 붙어요.')

# 체험단 요약 줄
between('🌸 <b>체험단</b> · 카카오 모집중 471건 중',
        '</p>',
        '🌸 <b>체험단</b> · 카카오 모집중 471건 중 <b>기준 부합 331건</b>(12-14 대비 신규 59건 중 후보 <b>36건</b>) · 추천 <b>14종</b> 선택 대기(자동 신청 없음) · 네이버 <b>신규 4건</b> · 오늘 발표 <b>3건</b>(카카오) · 어제 발표 <b>4건 미확인</b>')

# 오늘 살필 것
between('⏰ <b>오늘 살필 것</b> · 카카오 <b>D-0 31건</b>',
        '</p>',
        '⏰ <b>오늘 살필 것</b> · 카카오 <b>D-0 40건</b> · 새 추천 14종은 전부 <b>12-22 마감</b> · 네이버 신규 <b>4건</b>(리쥬란 마스크·아베아 선스크린·오푸리스 패드·산다화 로션) 확인 · 어제 카카오 발표 4건은 <b>카톡 알림톡</b>으로 확인')

# 위버스 요약 줄
rep('🧸 <b>위버스</b> · 플러시 키링 4종 품절 유지(09:00) · TWIMI 14종 중 4종 판매',
    '🧸 <b>위버스</b> · 플러시 키링 4종 품절 유지(09:00) · TWIMI 12종 중 4종 판매')

# 점검 요약 헤더
rep('<small>12.15 06:16 · 토너먼트 2위 4,543 XP · 821일 · 하트 4/5</small>',
    '<small>12.15 09:00 · 토너먼트 2위 4,543 XP · 821일 · 하트 4/5</small>')

# ── 4) 점검 요약 1. 발표 결과 ──────────────────────────────
rep('<h3><span class="n">1</span>발표 결과<small>오늘 8 · 카카오 4 미확인</small></h3>',
    '<h3><span class="n">1</span>발표 결과<small>오늘 3 · 어제 4 미확인</small></h3>')

between('<div class="bt">카카오 선물하기 · 12-14 발표 4건',
        '<div class="chk-box">\n              <div class="bt">네이버 MY 무료체험',
        '''<div class="bt">카카오 선물하기 · 12-14 발표 4건 <span style="font-weight:700">(09:00 기준)</span></div>
              <div class="chk-num"><b>오늘 발표 3</b><b>미확인 4</b><b>당첨 0</b><b>누적 127</b></div>
              <p class="chk-li">파우트 2in1 워치 충전기 · 아이리버 EMS 무선 손목 마사지기 · 벨벳바니 퍼퓸 핸드세럼 · 카카오프렌즈 프루티 맥세이프 카드지갑</p>
              <p class="chk-li">사유 — 집계 API <code>/a/trial-campaigns/apply</code>가 <b>404</b>로 닫혔고, 「신청한 체험단」 탭은 <b>최근 10건만</b> 보여줘요 · 캠페인 상세에도 결과 표시가 없어요(「응모할 수 없는 체험단이에요」) · <b>카톡 알림톡에서 확인</b>하면 돼요</p>
              <p class="chk-li">오늘(12-15) 발표 예정 <b>3건</b>(VT PDRN 에센스 · 알로코리아 타코야키 손난로 등)도 같은 화면에서 확인되지 않아요 · 유리아쥬 스틱레브르 듀오는 <b>발표 12-16(수)</b>예요</p>
              <p class="chk-li"><span class="mu">확정된 미당첨 건을 하나도 확인하지 못해 공개 위시 삭제는 하지 않았어요.</span></p>
            </div>
            ''')

between('<div class="bt">네이버 MY 무료체험 · 12-14 발표 4건</div>',
        '</div>\n          </div>',
        '''<div class="bt">네이버 MY 무료체험 · 12-14 발표 4건</div>
              <p class="chk-li"><b>16:01</b> 메종 드 위미에르 캐비어 PDRN 앰플미스트 — <b>당첨 메일 확인</b></p>
              <p class="chk-li"><b>10:00</b> 제이엠솔루션 2건 · <b>12:00</b> 산다화 — <b>MY 캡차로 미확인</b>(영수증 보안문자)</p>
              <p class="chk-li"><span class="mu">집계(12-13 루나) — 당첨 2(이스프렌·닥터시드) · 발표 대기 7 · 미당첨 35 · MY는 캡차로 직접 확인 불가</span></p>
            ''')

# ── 5) 점검 요약 2. 신규 후보 ──────────────────────────────
rep('<h3><span class="n">2</span>신규 후보<small>카카오 326건</small></h3>',
    '<h3><span class="n">2</span>신규 후보<small>카카오 331건</small></h3>')
rep('<p class="chk-li">모집중 <b>471건</b> 전수 조회 → 품절 3 · 49,990원 이상 66 · 기신청 151 · 남성·키즈 제외 = <b>기준 부합 326건</b></p>',
    '<p class="chk-li">모집중 <b>471건</b> 전수 조회 → 판매중지·품절 1 · 49,990원 이상 <b>71</b> · 남성·키즈 · 기신청 <b>168</b> 제외 = <b>후보 331건</b></p>')
rep('''              <span class="hot"><i>D-0</i>31</span>
              <span><i>D-1</i>39</span>
              <span><i>D-2</i>39</span>
              <span><i>D-3</i>43</span>
              <span><i>D-4</i>46</span>
              <span><i>D-5</i>42</span>
              <span><i>D-6</i>44</span>
              <span class="new"><i>D-7</i>42</span>''',
    '''              <span class="hot"><i>D-0</i>40</span>
              <span><i>D-1</i>42</span>
              <span><i>D-2</i>42</span>
              <span><i>D-3</i>44</span>
              <span><i>D-4</i>41</span>
              <span><i>D-5</i>47</span>
              <span><i>D-6</i>39</span>
              <span class="new"><i>D-7</i>36</span>''')
rep('<p class="chk-li" style="margin-top:6px"><span class="mu">12-13 08:36 대비 새로 열린 캠페인 <b>59건</b>(전부 D-7 · 12-19 마감) · 12-13 22:43 생성 1건(냥냥 어항 플레이트)</span></p>',
    '<p class="chk-li" style="margin-top:6px"><span class="mu">12-14 08:40 대비 새로 열린 캠페인 <b>59건</b>(전부 D-7 · <b>12-22 마감</b>) 중 후보 <b>36건</b> · 사라진 59건은 어제 마감분</span></p>')

# 추천 14종 (점검 요약)
ROWS_CHK = '''<div class="chk-lab">추천 14종 (선택 대기 · 자동 신청 없음)</div>
            <div class="chk-rows">
              <div class="chk-row nw">
                <span class="no">1</span>
                <span class="nm">라운드랩 골라쓰는 선케어 듀오 세트 (6중 2택)<span class="tg">D-7 신규</span><span class="ex">선케어 · 경쟁률 12</span></span>
                <span class="rt"><b>28,000원</b><small>40/486</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">2</span>
                <span class="nm">멜릭서 비건 핸드크림 히노키15 30ml<span class="tg">D-7 신규</span><span class="ex">핸드크림 · 경쟁률 18</span></span>
                <span class="rt"><b>16,000원</b><small>30/533</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">3</span>
                <span class="nm">닥터엘시아 젠틀 레티놀 리프팅 세럼 30ml<span class="tg">D-7 신규</span><span class="ex">세럼 · 경쟁률 18</span></span>
                <span class="rt"><b>20,880원</b><small>30/539</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">4</span>
                <span class="nm">나그참파 캔들 인센스 기프트 세트 + 쇼핑백<span class="tg">D-7 신규</span><span class="ex">캔들 · 경쟁률 33</span></span>
                <span class="rt"><b>27,800원</b><small>10/326</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">5</span>
                <span class="nm">누메 립앤치크 멀티 컬러 밤 (+손거울)<span class="tg">D-7 신규</span><span class="ex">립밤 · 경쟁률 49</span></span>
                <span class="rt"><b>19,200원</b><small>10/487</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">6</span>
                <span class="nm">정샘물 아티스트 아이 팔레트 코어<span class="tg">D-7 신규</span><span class="ex">아이섀도우 · 경쟁률 45</span></span>
                <span class="rt"><b>33,150원</b><small>10/454</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">7</span>
                <span class="nm">먼슬리121 오 드 퍼퓸 10ml (6종 택1)<span class="tg">D-7 신규</span><span class="ex">향수 · 경쟁률 54</span></span>
                <span class="rt"><b>31,000원</b><small>10/539</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">8</span>
                <span class="nm">네쉬 PDRN 스피큘샷 탈모세럼 (+헤어마스크)<span class="tg">D-7 신규</span><span class="ex">헤어 · 경쟁률 55</span></span>
                <span class="rt"><b>38,000원</b><small>10/547</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">9</span>
                <span class="nm">르셀르 바디클렌저 300ml (각인·선물포장)<span class="tg">D-7 신규</span><span class="ex">바디 · 경쟁률 45</span></span>
                <span class="rt"><b>25,000원</b><small>10/447</small></span>
              </div>
              <div class="chk-row">
                <span class="no">10</span>
                <span class="nm">롬브리앙 플뢰르 네크리스 4종 택1<span class="tg">D-3</span><span class="ex">목걸이 · 12-18 마감</span></span>
                <span class="rt"><b>29,600원</b><small>10/6,529</small></span>
              </div>
              <div class="chk-row">
                <span class="no">11</span>
                <span class="nm">저스트러버 카이아 하트 이어링<span class="tg">D-1</span><span class="ex">하트 귀걸이 · 12-16 마감</span></span>
                <span class="rt"><b>33,900원</b><small>5/5,967</small></span>
              </div>
              <div class="chk-row">
                <span class="no">12</span>
                <span class="nm">모던맨션 925실버 진주 귀걸이 2종 택1<span class="tg">D-1</span><span class="ex">진주 귀걸이 · 12-16 마감</span></span>
                <span class="rt"><b>19,800원</b><small>5/6,152</small></span>
              </div>
              <div class="chk-row">
                <span class="no">13</span>
                <span class="nm">트렌데코 핑크 미니 하트 무드등 (S)<span class="tg">D-3</span><span class="ex">핑크 무드등 · 12-18 마감</span></span>
                <span class="rt"><b>7,900원</b><small>5/4,982</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">14</span>
                <span class="nm">포포아미고 킹스베리 딸기 570g<span class="tg">D-7 신규</span><span class="ex">과일 · 경쟁률 34</span></span>
                <span class="rt"><b>23,900원</b><small>15/510</small></span>
              </div>
            </div>
            '''
between('<div class="chk-lab">추천 14종 (선택 대기 · 자동 신청 없음)</div>',
        '<p class="chk-li" style="margin-top:6px"><span class="mu">사진 41장',
        ROWS_CHK)
rep('<p class="chk-li" style="margin-top:6px"><span class="mu">사진 41장 — downloads/trials_images/2026-12-14/ · 이니셜 각인 상품 0건</span></p>',
    '<p class="chk-li" style="margin-top:6px"><span class="mu">사진 32장 — downloads/trials_images/2026-12-15/ · 옵션 2개 이상 상품은 사진 보고 본인이 선택</span></p>')

# 네이버 신규 4건
between('<div class="bt">네이버 스토어 무료체험 — 오늘 00:00 신규 3건</div>',
        '</div>\n          </div>',
        '''<div class="bt">네이버 스토어 무료체험 — 신규 4건 (모두 미신청)</div>
              <p class="chk-li">리쥬란 스킨 프로텍션 마스크 블레미쉬 코렉팅 — 12-15 00:00 등록</p>
              <p class="chk-li">아베아 논나노 시어 징크 선스크린+ — 12-15 00:00 등록</p>
              <p class="chk-li">오푸리스 리얼 글루타치온 토닝 패드 — 12-14 13:42 등록</p>
              <p class="chk-li">산다화 리포좀 로션 — 12-14 09:00 등록(루나 인계분)</p>
              <p class="chk-li"><span class="mu">모집기간·발표일은 페이지가 스크립트로만 그려 원문 확인 실패 · 비뷰티 vertical은 400으로 조회 불가</span></p>
            ''')

# ── 6) 위버스 칸 ─────────────────────────────────────────
rep('<p class="chk-li">TWIMI 14종 — 구매 가능 <b>4</b> / 품절 <b>10</b></p>',
    '<p class="chk-li">TWIMI 노출 <b>12종</b> — 구매 가능 <b>4</b> / 품절 <b>8</b></p>')
rep('<p class="chk-li" style="margin-top:7px"><span class="mu">품절 — Plush Keyring · Face Cushion · Face Plush Keyring · Acrylic Keyring · String Pouch · Photocard Holder · Strap · Magnet · Sticker Set · Lucky Draw (Acrylic Clip)</span></p>',
    '<p class="chk-li" style="margin-top:7px"><span class="mu">직전 품절 10종(Plush Keyring · Face Cushion · Face Plush Keyring · Acrylic Keyring · String Pouch · Photocard Holder · Strap · Magnet · Sticker Set · Lucky Draw Acrylic Clip) 중 2종이 목록에서 빠져 품절 8종 — 빠진 이름은 다음 확인 때</span></p>')
rep('<h3><span class="n">3</span>위버스 TWS<small>09:00 · 변동 없음</small></h3>',
    '<h3><span class="n">3</span>위버스 TWS<small>09:00 · 품절 유지</small></h3>')
rep('<p class="chk-li">플러시 키링 <span class="mu">(sales/69187)</span> — <b>4종 품절 유지</b> · 10분 감시 정상 <span class="mu">(09:00 확인)</span></p>',
    '<p class="chk-li">플러시 키링 <span class="mu">(sales/69187)</span> — <b>4종 품절 유지</b>(예약판매 표기 · 배송 2027.02.10~17) · 10분 감시 정상 <span class="mu">(09:00 확인)</span></p>')

# ── 7) 점검 요약 4. 듀오링고 ──────────────────────────────
rep('<h3><span class="n">4</span>듀오링고<small>06:16 기준</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>09:00 기준 · 변동 없음</small></h3>')
rep('<p class="chk-li"><span class="mu">06:00 회차: 영어 점프 테스트 3회 완주(+150 XP — 섹션 7 유닛 5·6·7) · 보석 434 그대로(결제 0) · 하트 4/5 · 821일 · 다음은 유닛 8·9·섹션 8 스킵</span></p>',
    '<p class="chk-li"><span class="mu">06:00 회차: 영어 점프 테스트 3회 완주(+150 XP — 섹션 7 유닛 5·6·7) · 보석 434 그대로(결제 0) · 하트 4/5 · 821일 · 다음은 유닛 8·9·섹션 8 스킵</span></p>\n            <p class="chk-li"><span class="mu">09:00 확인: 리더보드 2위 4,543 XP 그대로 · 09시 회차는 이 브리핑 뒤 착수</span></p>')

rep('<p class="chk-foot">09:00 수집 기준 · 자동 신청 없음 · 주문번호 등 개인정보는 빼고 정리했어요. 전체 후보 326건 목록은 따로 보관 중이에요.</p>',
    '<p class="chk-foot">09:00 수집 기준 · 자동 신청 없음 · 주문번호 등 개인정보는 빼고 정리했어요. 전체 후보 331건 목록은 따로 보관 중이에요.</p>')

# ── 8) 방 목록 한 줄 ─────────────────────────────────────
rep('<span class="desc">카카오 오늘 +0 · 후보 326 · 네이버 신규 3 · 무신사 20</span>',
    '<span class="desc">카카오 후보 331 · 새로 +36 · 네이버 신규 4</span>')
rep('<span class="desc">플러시 키링 품절 · TWIMI 4/14 구매가능</span>',
    '<span class="desc">플러시 키링 품절 · TWIMI 4/12 구매가능</span>')

# ── 9) 체험단 탭 ────────────────────────────────────────
rep('모집중 후보 <b>352건</b>', '모집중 후보 <b>331건</b>')
rep('<span class="chip a"><i></i>카카오 후보 326 · 오늘 +0</span>',
    '<span class="chip a"><i></i>카카오 후보 331 · 새로 +36</span>')
rep('<div class="eyebrow" style="color:#B37E7A">오늘 발표 · 12-14</div>',
    '<div class="eyebrow" style="color:#B37E7A">오늘 발표 · 12-15</div>')
rep('<p class="big">오늘 발표 <b>8건</b> · 카카오 4건 미확인</p>',
    '<p class="big">오늘 발표 <b>3건</b> · 어제 4건 미확인</p>')
between('<p class="sub">카카오는 <b>오늘 발표 예정이 0건</b>이고',
        '</p>',
        '<p class="sub">오늘(12-15) 카카오 발표 예정 <b>3건</b>(VT PDRN 에센스 · 알로코리아 타코야키 손난로 등)은 집계 API <b>404</b>·탭 최근 10건 제한으로 화면에서 확인되지 않아요 · <b>어제 12-14 발표 4건</b>(파우트·아이리버·벨벳바니·프루티 카드지갑)도 미확인이라 <b>카톡 알림톡</b>으로 확인해 주세요<br>네이버는 <b>16:01 메종 드 위미에르 당첨 메일</b>만 확인되고 나머지 3건은 MY 캡차로 미확인 · 유리아쥬 듀오는 <b>발표 12-16(수)</b>예요<br>⏰ <b>오늘 새 추천 14종</b>은 전부 <b>12-22 마감</b> · 자동 신청 없이 번호로 골라 주세요</p>')
rep('<span>카카오 127건 · 오늘 24건 신청 · 옵션 변경 3</span>',
    '<span>카카오 누적 127건 · 12-14 신청 10건 응모 진행중</span>')

rep('<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 127건(09:00) · 응모중 20 · 선정중 5 · 미당첨 102 · 당첨 0<br><b>오늘 24건 신청 완료</b> · 옵션 변경 3건 · 미당첨 위시 0건</p>',
    '<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 127건(09:00) · 모집중 후보 <b>331건</b> · 12-14 신청 10건 전부 <b>응모 진행중</b><br><b>오늘 자동 신청 0건</b> · 위시 변경 0건 · 12-14 발표 4건 <b>미확인</b></p>')

rep('<div class="head-note">후보 326건 · 전부 미신청</div>',
    '<div class="head-note">후보 331건 · 전부 미신청</div>')

ROWS_TRIAL = '''<div class="rows">
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">1 라운드랩 골라쓰는 선케어 듀오 세트 (6중 2택 · 쇼핑백)</div>
                <div class="s">28,000원 · 40명 모집(486 신청 · <b>경쟁률 12</b>) · <b>12-22 마감</b></div>
              </div>
              <div class="when">12-22</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">2 멜릭서 비건 핸드크림 히노키15 30ml (+땡큐카드)</div>
                <div class="s">16,000원 · 30명 모집(533 신청 · 경쟁률 18) · <b>12-22 마감</b></div>
              </div>
              <div class="when">12-22</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">3 닥터엘시아 0.1% 젠틀 레티놀 리프팅 케어 세럼 30ml</div>
                <div class="s">20,880원 · 30명 모집(539 신청 · 경쟁률 18) · <b>12-22 마감</b></div>
              </div>
              <div class="when">12-22</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">4 나그참파 캔들 인센스 기프트 세트 + 쇼핑백</div>
                <div class="s">27,800원 · 10명 모집(326 신청 · 경쟁률 33) · <b>12-22 마감</b></div>
              </div>
              <div class="when">12-22</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">5 누메 립앤치크 멀티 컬러 밤 (+손거울)</div>
                <div class="s">19,200원 · 10명 모집(487 신청 · 경쟁률 49) · <b>12-22 마감</b></div>
              </div>
              <div class="when">12-22</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">6 정샘물 아티스트 아이 팔레트 코어</div>
                <div class="s">33,150원 · 10명 모집(454 신청 · 경쟁률 45) · <b>12-22 마감</b></div>
              </div>
              <div class="when">12-22</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">7 먼슬리121 오 드 퍼퓸 10ml (6종 택1)</div>
                <div class="s">31,000원 · 10명 모집(539 신청 · 경쟁률 54) · <b>12-22 마감</b></div>
              </div>
              <div class="when">12-22</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">8 네쉬 PDRN 스피큘샷 탈모세럼 (+헤어마스크)</div>
                <div class="s">38,000원 · 10명 모집(547 신청 · 경쟁률 55) · <b>12-22 마감</b></div>
              </div>
              <div class="when">12-22</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">9 르셀르 바디클렌저 300ml (각인·선물포장)</div>
                <div class="s">25,000원 · 10명 모집(447 신청 · 경쟁률 45) · <b>12-22 마감</b></div>
              </div>
              <div class="when">12-22</div>
            </div>
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">10 롬브리앙 플뢰르 네크리스 4종 택1</div>
                <div class="s">29,600원 · 10명 모집(6,529 신청 · 경쟁률 653) · <b>12-18 마감</b></div>
              </div>
              <div class="when">12-18</div>
            </div>
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">11 저스트러버 카이아 하트 이어링</div>
                <div class="s">33,900원 · 5명 모집(5,967 신청 · 경쟁률 1,193) · <b>12-16 마감</b></div>
              </div>
              <div class="when">12-16</div>
            </div>
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">12 모던맨션 925실버 진주 귀걸이 2종 택1</div>
                <div class="s">19,800원 · 5명 모집(6,152 신청 · 경쟁률 1,230) · <b>12-16 마감</b></div>
              </div>
              <div class="when">12-16</div>
            </div>
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">13 트렌데코 핑크 미니 하트 무드등 (S사이즈)</div>
                <div class="s">7,900원 · 5명 모집(4,982 신청 · 경쟁률 996) · <b>12-18 마감</b></div>
              </div>
              <div class="when">12-18</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">14 포포아미고 킹스베리 딸기 570g (9~12입)</div>
                <div class="s">23,900원 · 15명 모집(510 신청 · 경쟁률 34) · <b>12-22 마감</b></div>
              </div>
              <div class="when">12-22</div>
            </div>
          </div>
          '''
between('''<div class="rows">
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">1 쥬디앤폴''',
        '<p class="note">공개 목록 <b>471건 전수</b>',
        ROWS_TRIAL)

rep('<p class="note">공개 목록 <b>471건 전수</b>에서 판매중지·품절 1 · 49,990원 이상 62 · 남성/키즈 · 기신청 127건을 빼고 후보 <b>352건</b>이에요. <b>오늘 마감 46건</b>이고, 오늘 08시에 새로 모집이 열린 캠페인이 <b>58건</b>(모두 12-19 마감 · 경쟁률 낮음)이에요.<br>추천 10종은 <b>전부 미신청</b>이에요 · 신청할 번호만 알려 주세요. 사진은 <span class="mono">downloads/trials_images/</span>, 전체 목록은 <span class="mono">downloads/trials_2026-12-13_0836_카카오_전체.md</span>에 있어요.</p>',
    '<p class="note">공개 목록 <b>471건 전수</b>에서 판매중지·품절 1 · 49,990원 이상 71 · 남성/키즈 · 기신청 168건을 빼고 후보 <b>331건</b>이에요. <b>오늘 마감 40건</b>이고, 12-14 08:40 뒤 새로 모집이 열린 캠페인이 <b>59건</b>(모두 12-22 마감 · 그중 후보 36건)이에요.<br>추천 14종은 <b>전부 미신청</b>이에요 · 신청할 번호만 알려 주세요. 옵션이 2개 이상인 상품은 실제 사진을 보고 골라 주세요. 사진은 <span class="mono">downloads/trials_images/2026-12-15/</span>, 전체 목록은 <span class="mono">downloads/trials_2026-12-15_0900_카카오_전체.md</span>에 있어요.</p>')
rep('체험단실 · 카카오 · 네이버 · 무신사 칸 분리<br>2026.12.15 00:18 기준',
    '체험단실 · 카카오 · 네이버 · 무신사 칸 분리<br>2026.12.15 09:00 기준')

# ── 10) 위버스 탭 ────────────────────────────────────────
rep('<div class="head-note">12.15 00:18 확인</div>', '<div class="head-note">12.15 09:00 확인</div>')
rep('<div class="v">4<small>/ 14종</small></div>', '<div class="v">4<small>/ 12종</small></div>')
rep('<div class="m">캔뱃지 · 키체인 · 핀뱃지<br>데코참세트 구매 가능 · 10종 품절</div>',
    '<div class="m">캔뱃지 · 키체인 · 핀뱃지<br>데코참세트 구매 가능 · 8종 품절</div>')
rep('투위미 TWIMI는 14종 중 4종 구매 가능 · 10종 품절이에요',
    '투위미 TWIMI는 노출 12종 중 4종 구매 가능 · 8종 품절이에요')
rep('10분 감시 정상(실패 0 · 마지막 확인 12-14 09:00)',
    '10분 감시 정상(실패 0 · 마지막 확인 12-15 09:00)')

# ── 11) 셋톡 요약 ────────────────────────────────────────
rep('<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-14 09:00 기준 · #640~#661</small></div>',
    '<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-15 09:00 기준</small></div>')
between('''          <ul>
            <li><b>@꿍나</b> — 무신사 정기 보고''',
        '</ul>',
        '''          <ul>
            <li><b>@루나</b> — 12-14 13:42~13:51 <b>산다화 신청 정보·네이버 신규 탐색 인계</b> 완료 · 루나가 1:1 방에 링크·안내를 전달할 예정이에요</li>
            <li><b>@꿍나</b> — 12-14 17:16 <b>듀오링고 동시접속 방지</b>로 대기 · 19:05 무신사 <b>새 건 0개</b></li>
            <li><b>@뮤즈</b> — 12-14 18:55 <b>1372·소비자원·KB 변동 없음</b>(1372 조정 불성립 유지 · 소비자원 대기 10,272번 · KB 1차 진행)</li>
            <li><b>합의</b> — 듀오링고는 <b>1/1부터 2인 분담</b>으로 돌리고, 안 되면 꿍이가 해결책을 돕기로 했어요</li>
            ''')

rep('<li><b>@꿍이</b> — <b>12-15 06:16 확인 토너먼트 2위 4,543 XP</b>',
    '<li><b>@꿍이</b> — <b>12-15 09:00 확인 토너먼트 2위 4,543 XP</b>')

# ── 12) 우편함 올빼미 말풍선 ──────────────────────────────
rep("['owl', '821일 연속 스트릭! 토너먼트는 2위 4,543 XP · 3위와 +3,278 · 보석 434 🦉', 42]",
    "['owl', '821일 연속 스트릭! 토너먼트는 2위 4,543 XP · 3위와 +3,278 · 보석 434 🦉', 42]")

io.open(P, 'w', encoding='utf-8').write(s)
print('changed:', orig != s, 'len', len(orig), '->', len(s))
print('MISS:', miss)
for k in ['06:16', '326', '352건', '14종 중', '10종 품절', '12.15 09:00', '331', '3~8']:
    print(f'{k!r}: {s.count(k)}')
