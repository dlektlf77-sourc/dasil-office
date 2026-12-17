#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-18 09:00 아침 점검 (발표 결과·카카오 후보 291·추천 6 · 위버스 품절 유지 · 듀오링고 2위 11,251)
import io

P = 'index.html'
s = io.open(P, encoding='utf-8').read()
orig = s
miss = []


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n < count:
        miss.append('REP:' + old[:70])
        return False
    s = s.replace(old, new, count)
    return True


def between(a, b, new):
    global s
    i = s.find(a)
    j = s.find(b, i + 1) if i >= 0 else -1
    if i < 0 or j < 0:
        miss.append('BETWEEN:' + a[:60])
        return False
    s = s[:i] + new + s[j:]
    return True


# ── 1) 헤더·버전 ─────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.17 09:00</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.18 09:00</div>')
rep("var STATUS_VER = '20261218_0600';", "var STATUS_VER = '20261218_0900';")

# ── 2) 히어로 칩 ─────────────────────────────
rep('<span class="chip a"><i></i>오늘 발표 6건 · 확인 대기</span>',
    '<span class="chip a"><i></i>오늘 발표 7건 · 결과 대기</span>')
rep('🔥 823일 연속 스트릭', '🔥 824일 연속 스트릭')

# ── 3) 아침 브리핑 카드 ──────────────────────
rep('<div class="eyebrow">오늘 브리핑 · 12.17 THU</div>',
    '<div class="eyebrow">오늘 브리핑 · 12.18 FRI</div>')
rep('<div class="head-note">19:00 저녁 기준</div>', '<div class="head-note">09:00 아침 기준</div>')
rep('<div class="v">3~6<small>℃</small></div>', '<div class="v">-2~4<small>℃</small></div>')
rep('<div class="m">지금 이슬비 3℃(체감 0℃) · 오전 이슬비 뒤 <b>12시부터 맑음</b><br>미세먼지 좋음(PM10 10) · 초미세먼지 좋음(PM2.5 9) · 내일 -3~4℃</div>',
    '<div class="m">지금 <b>구름 조금 -1℃</b>(체감 -3℃) · 종일 구름 많고 <b>강수 0%</b><br>미세먼지 보통(PM10 38) · 초미세먼지 보통(PM2.5 29) · 내일 <b>-5~1℃</b> 더 추워져요</div>')

between('<p class="sub" style="margin-top:12px">🔮 <b>오늘의 운세</b>', '</p>',
        '<p class="sub" style="margin-top:12px">🔮 <b>오늘의 운세</b> · 98년생 호랑이띠 · 사수자리 — <b>병인(丙寅)일, 호랑이 기운이 겹치는 날</b>. 좋고 싫음이 분명해져 <b>결정이 쉬운</b> 대신, 내 생각이 단단해져 남의 말이 덜 들리기 쉬워요. 98년생은 낯선 분야에 끌리되 <b>한 번 더 따져 보는</b> 게 좋아요. 행운 색 <b>검정·남색</b>, 행운 숫자 <b>1·6</b>.</p>')

between('<p class="sub" style="margin-top:8px">🌸 <b>체험단</b>', '</p>',
        '🌸 <b>체험단</b> · 카카오 <b>오늘(12-18) 발표 7건은 09:00 기준 전부 「당첨자 선정중」</b>(결과 미게시 · 밤에 반영) · 어제(12-17) 발표 6건은 <b>전원 미당첨</b> · 「신청한 체험단」 <b>215행</b>(응모 60 · 선정중 26 · 미당첨 129 · 당첨 0) · 모집중 <b>468건 스캔 → 후보 291건</b>(오늘 새로 열린 D-7 <b>43건</b> · 추천 <b>6종</b> 선택 대기, 자동 신청 없음) · 네이버 MY <b>52건</b>(당첨 3 · 대기 8 · 미당첨 49) <b>아베아 워터글로우 리치 크림 미당첨</b>')

between('<p class="sub" style="margin-top:8px">🌇 <b>저녁 마무리</b>', '</p>',
        '☀️ <b>오늘의 점검</b> · 캡차 없이 카카오 「신청한 체험단」 <b>215행</b>을 끝까지 읽었어요 — 오늘 발표 7건은 아직 <b>선정중</b>이라 결과가 안 떴고(어제도 11:50에 확정), <b>오늘 밤·내일 아침에 다시 확인</b>하면 돼요 · 네이버는 <b>아베아 워터 글로우 미치 크림 미당첨</b>으로 정리됐어요(화면 10시 표기) · 추천 6종은 사진과 함께 <b>선택만 남았어요</b>')

rep('(<b>18:44</b> 감시 정상·실패 0 · 10분 주기)', '(<b>08:30</b> 감시 정상·실패 0 · 10분 주기)')
rep('<span>823일 연속 · 보석 462</span>', '<span>824일 연속 · 보석 477</span>')
rep('<small>12.18 07:12 · 토너먼트 2위 11,251 XP · 824일 · 하트 5/5</small>',
    '<small>12.18 09:00 · 토너먼트 2위 11,251 XP · 824일 · 하트 5/5</small>')

# ── 4) 점검 요약 1. 발표 결과 ────────────────
SEC1 = '''<h3><span class="n">1</span>발표 결과<small>카카오 오늘 7건 결과 대기</small></h3>
            <div class="chk-box">
              <div class="bt">카카오 선물하기 · 「신청한 체험단」 <b>215행 전수 확인</b></div>
              <div class="chk-num"><b>응모 60</b><b>선정중 26</b><b>미당첨 129</b><b>당첨 0</b></div>
              <p class="chk-li"><b>오늘(12-18) 발표 7건 — 09:00 기준 전부 「당첨자 선정중」</b> · 초코 크레이프 케이크(빌리엔젤) · 무선 빗고데기 [단독]핑크 · 쿠오카 핸드&amp;바디워시 300ml · 쿠오카 퍼퓸 핸드크림 50ml · 대용량 퍼퓸 디퓨저 500ml×2 · 정샘물 피팅 미스트 듀오 · 오아 듀얼글로우 가습기</p>
              <p class="chk-li">어제(12-17) 발표 6건은 <b>전원 미당첨</b> 확정 · 발표일이 지난 129행 모두 미당첨 · <b>당첨 0</b> 유지</p>
              <p class="chk-li">다음 발표 · 12-21 <b>11건</b> · 12-22 <b>21건</b> · 12-23 11건 · 12-24 13건 · 12-28 15건 · 12-29 6건 · 12-30 2건</p>
              <p class="chk-li"><span class="mu">카카오는 발표일 23:59 이후(또는 당일 낮~저녁)에 결과가 반영돼요 — 어제도 09:00엔 선정중, 11:50엔 미당첨이었어요 · 로그인은 간편로그인 자동 통과, 캡차 없음</span></p>
            </div>
            <div class="chk-box">
              <div class="bt">네이버 MY 무료체험 · 52건 전수 <b>(영수증 캡차 없이 열림)</b></div>
              <p class="chk-li"><b>당첨 3</b> — 이스프렌 · 닥터시드 · 메종 드 위미에르(경품 신청 완료)</p>
              <p class="chk-li"><b>아베아 워터 글로우 리치 크림 → 미당첨</b> <span class="mu">(화면 표기 「12.17 10시 발표」 · 예정은 14:00 · @루나 19:00 보고와 일치)</span></p>
              <p class="chk-li"><b>발표 대기 8</b> — 리쥬란 블레미쉬·하이드로 카밍·쥬스투클렌즈(12-21 17시) · 로이어 클렌징폼(12-21 23시) · 하이드로겔 마스크 3종(12-22 10시) · 힌스 립밤(12-22 11시) · 닥터지 시카(12-22 17시) · 산다화 로션(12-23 12시)</p>
              <p class="chk-li">미당첨 <b>49</b> · 무신사는 <b>발표일 도래 없음</b>(신규 탐색 제외)</p>
              <p class="chk-li"><span class="mu">대기 8건 중 로이어·하이드로겔·쥬스투클렌즈·아베아·산다화는 루나 접수분이에요</span></p>
            </div>
          </div>

          '''
between('<h3><span class="n">1</span>발표 결과',
        '                    <div class="chk-sec">\n            <h3><span class="n">2</span>신규 후보',
        SEC1)

# ── 5) 점검 요약 2. 신규 후보 ────────────────
rep('<h3><span class="n">2</span>신규 후보<small>카카오 292건</small></h3>',
    '<h3><span class="n">2</span>신규 후보<small>카카오 291건</small></h3>')
rep('<p class="chk-li">공개 목록 <b>472건</b> 전수 조회 → 판매중지·품절 <b>4</b> · 49,990원 초과 <b>71</b> · 남성 <b>14</b> · 키즈·유아 <b>23</b> · 기신청 <b>57</b> · 출산·유아·반려동물 카테고리 <b>11</b> 제외 = <b>후보 292건</b></p>',
    '<p class="chk-li">공개 목록 <b>468건</b> 전수 조회 → 판매중지·품절 <b>4</b> · 49,990원 초과 <b>68</b> · 남성용 <b>14</b> · 출산·유아·키즈 <b>30</b> · 반려동물 <b>4</b> · 골프 <b>1</b> · 기신청(ID 47 + 제목 유사 9) 제외 = <b>후보 291건</b></p>')

between('<div class="chk-dd">', '<p class="chk-li" style="margin-top:6px"><span class="mu">사진 45장',
        '''<div class="chk-dd">
              <span class="hot"><i>D-0</i>45</span>
              <span><i>D-1</i>35</span>
              <span><i>D-2</i>43</span>
              <span><i>D-3</i>34</span>
              <span><i>D-4</i>30</span>
              <span><i>D-5</i>36</span>
              <span><i>D-6</i>25</span>
              <span class="new"><i>D-7</i>43</span>
            </div>
            <div class="chk-lab">추천 6종 (오늘 새로 열린 D-7 · 선택 대기 · 자동 신청 없음)</div>
            <div class="chk-rows">
              <div class="chk-row nw">
                <span class="no">1</span>
                <span class="nm">디바테일 [선물포장] 오닉스 수호석 거북이 팔찌<span class="tg">전체 271번</span><span class="ex">주얼리 · 경쟁률 57</span></span>
                <span class="rt"><b>35,800원</b><small>5/287</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">2</span>
                <span class="nm">센슬 타임 블러쉬 (3 colors)<span class="tg">전체 267번</span><span class="ex">블러셔 · 경쟁률 39 · 3색</span></span>
                <span class="rt"><b>25,000원</b><small>10/392</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">3</span>
                <span class="nm">북해도스위트코리아 "기분 좋은 선물" 수제 레어치즈케이크<span class="tg">전체 261번</span><span class="ex">디저트 · 경쟁률 31</span></span>
                <span class="rt"><b>23,500원</b><small>15/459</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">4</span>
                <span class="nm">데데리트 하트리본 큐빅 핑거홀 터치 울니트 장갑<span class="tg">전체 284번</span><span class="ex">장갑 · 경쟁률 86</span></span>
                <span class="rt"><b>16,900원</b><small>5/430</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">5</span>
                <span class="nm">랑데자뷰 포레드 비자 퍼퓸 디퓨저 200ml<span class="tg">전체 254번</span><span class="ex">디퓨저 · 경쟁률 18</span></span>
                <span class="rt"><b>28,900원</b><small>20/350</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">6</span>
                <span class="nm">스윙셋X영아트 키디&amp;지니 쌍둥이 키체인<span class="tg">전체 265번</span><span class="ex">키링 · 경쟁률 35</span></span>
                <span class="rt"><b>27,000원</b><small>5/173</small></span>
              </div>
            </div>
            <p class="chk-li" style="margin-top:6px"><span class="mu">사진 18장(3장씩) — downloads/trials/2026-12-18/ · 옵션 2개 이상(센슬 3색·데데리트 장갑)은 사진 보고 본인이 선택 · 6종 모두 12-25 23:59 마감 · 센슬은 발표 12-30(수) 실측</span></p>

            ''')

rep('<div class="bt">네이버 스토어 무료체험 — 신규 1건 (미신청)</div>',
    '<div class="bt">네이버 스토어 무료체험 — 신규 탐색은 @루나 담당 <span style="font-weight:700">(12-16 확인분 참고)</span></div>')

# ── 6) 점검 요약 3. 위버스 ──────────────────
rep('<h3><span class="n">3</span>위버스 TWS<small>18:44 · 품절 유지</small></h3>',
    '<h3><span class="n">3</span>위버스 TWS<small>08:30 · 품절 유지</small></h3>')
rep('10분 감시 정상 <span class="mu">(08:52 확인 · 실패 0 · 장바구니 4개)</span>',
    '10분 감시 정상 <span class="mu">(08:30 확인 · last_matched=false · 실패 0 · 장바구니 4개)</span>')
rep('<p class="chk-li">1372 <b>처리완료</b>(12-03 \'조정 불성립\') · 한국소비자원 <b>대기 10,272번</b> · 담당자 배정 전 <span class="mu">(12-17 09:00 @뮤즈 점검 · 변동 없음)</span></p>',
    '<p class="chk-li">1372 <b>처리완료</b>(12-03 \'조정 불성립\') · 한국소비자원 <b>대기 10,272번</b> · 담당자 배정 전 <span class="mu">(12-17 19:00 @뮤즈 보고 · 변동 없음)</span></p>')

# ── 7) 점검 요약 4. 듀오링고 요약줄 ─────────
rep('<p class="chk-li"><b>823일</b> 연속 · 보석 <b>462</b>(결제 0) · 하트 <b>4/5</b> · 마감 <b>12-20 19:00</b>(2일 남음 · 상위 10위 준결승) · <b>다음 회차는 섹션 8 유닛 104 점프</b>(<code>/lesson/unit/929/test</code>)</p>',
    '<p class="chk-li"><b>824일</b> 연속 · 보석 <b>477</b>(결제 0) · 하트 <b>5/5</b> · 마감 <b>12-20 19:00</b>(2일 남음 · 상위 10위 준결승) · <b>다음 회차는 섹션 8 유닛 122 점프</b>(<code>/lesson/unit/947/test</code>)</p>')

# ── 8) foot ────────────────────────────────
rep('<p class="chk-foot">09:00 갱신 기준 · 자동 신청 없음 · 주문번호 등 개인정보는 빼고 정리했어요. 전체 후보 292건 목록은 따로 보관 중이에요.</p>',
    '<p class="chk-foot">09:00 갱신 기준 · 자동 신청 없음 · 주문번호 등 개인정보는 빼고 정리했어요. 전체 후보 291건 목록은 <span class="mono">downloads/trials_2026-12-18_0900_카카오_전체.md</span>에 있어요.</p>')

# ── 9) 체험단 탭 ───────────────────────────
rep('<h2>체험단 누적 <b>228건</b><br>모집중 후보 <b>292건</b><span style="font-size:13px;color:var(--muted)"> (12-17 09:00 스캔)</span></h2>',
    '<h2>체험단 누적 <b>228건</b><br>모집중 후보 <b>291건</b><span style="font-size:13px;color:var(--muted)"> (12-18 09:00 스캔)</span></h2>')
rep('<span class="chip a"><i></i>카카오 후보 292 · 새로 40</span>',
    '<span class="chip a"><i></i>카카오 후보 291 · 새로 43</span>')
rep('<span class="chip g"><i></i>네이버 52</span>', '<span class="chip g"><i></i>네이버 52 · 당첨 3</span>')
rep('''<span class="pv">195<small>건</small></span>
          <span class="pm">오늘 신규 0 · 누적 195<br>오늘 발표 6건 확인 대기</span>''',
    '''<span class="pv">228<small>건</small></span>
          <span class="pm">오늘 신규 0 · 누적 228<br>오늘 발표 7건 결과 대기</span>''')
rep('''<span class="pm">당첨 3 · 대기 9<br>미당첨 40 · 캡차 열림</span>''',
    '''<span class="pm">당첨 3 · 대기 8<br>미당첨 49 · 캡차 열림</span>''')
rep('<div class="eyebrow" style="color:#B37E7A">오늘 발표 · 12-17</div>',
    '<div class="eyebrow" style="color:#B37E7A">오늘 발표 · 12-18</div>')
rep('<p class="big">오늘 발표 6건 · <b>전원 미당첨</b></p>',
    '<p class="big">오늘 발표 7건 · <b>결과 대기(선정중)</b></p>')
between('<p class="sub"><b>오늘(12-17) 발표 6건은 전원 미당첨</b>', '</p>',
        '<p class="sub"><b>오늘(12-18) 발표 7건</b>은 09:00 기준 전부 <b>「당첨자 선정중」</b>이라 결과가 아직 안 떴어요(빌리엔젤 초코 크레이프 케이크 · 무선 빗고데기 핑크 · 쿠오카 핸드&amp;바디워시 · 쿠오카 퍼퓸 핸드크림 · 대용량 퍼퓸 디퓨저 500ml×2 · 정샘물 피팅 미스트 듀오 · 오아 듀얼글로우 가습기). 카카오는 발표일 <b>23:59 이후</b>에 반영되니 <b>오늘 밤·내일 아침</b>에 확인하면 돼요. 어제(12-17) 6건은 <b>전원 미당첨</b>으로 마감 · 「신청한 체험단」 <b>215행</b>(응모 60 · 선정중 26 · 미당첨 129 · <b>당첨 0</b>) · 네이버 <b>아베아 워터 글로우 리치 크림 미당첨</b></p>')
rep('''<span>카카오 누적 228건 · 오늘 신규 33건</span>
            <span>네이버 52건 · 당첨 3 · 대기 9 · 미당첨 40</span>''',
    '''<span>카카오 누적 228건 · 응모 60 · 선정중 26</span>
            <span>네이버 52건 · 당첨 3 · 대기 8 · 미당첨 49</span>''')
rep('<div class="head-note">누적 195건 · 오늘 신규 0</div>',
    '<div class="head-note">누적 228건 · 오늘 신규 0</div>')
rep('<p class="crit">49,990원 이하 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 <b>195건</b> · 모집중 후보 <b>292건</b> · 오늘 <b>신규 0건</b><br><b>오늘 발표 6건 확인 대기(캡차)</b> · 응모 <b>53</b> · 선정중 <b>7</b> · 미당첨 <b>132</b> · <b>당첨 0</b></p>',
    '<p class="crit">49,990원 이하 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 <b>228건</b> · 모집중 후보 <b>291건</b> · 오늘 <b>신규 0건</b><br><b>오늘 발표 7건 결과 대기</b> · 응모 <b>60</b> · 선정중 <b>26</b> · 미당첨 <b>129</b> · <b>당첨 0</b></p>')
rep('''<div><b>195</b><span>누적 신청</span></div>
            <div><b>132</b><span>미당첨</span></div>''',
    '''<div><b>228</b><span>누적 신청</span></div>
            <div><b>129</b><span>미당첨</span></div>''')

REP = [
    ('디바테일 [선물포장] 오닉스 수호석 거북이 팔찌', '35,800원', 5, 287, 57, 'g'),
    ('센슬 타임 블러쉬 (3 colors)', '25,000원', 10, 392, 39, 'g'),
    ('북해도스위트코리아 수제 레어치즈케이크', '23,500원', 15, 459, 31, 'g'),
    ('데데리트 하트리본 큐빅 핑거홀 터치 울니트 장갑', '16,900원', 5, 430, 86, 'a'),
    ('랑데자뷰 포레드 비자 퍼퓸 디퓨저 200ml', '28,900원', 20, 350, 18, 'g'),
    ('스윙셋X영아트 키디&지니 쌍둥이 키체인', '27,000원', 5, 173, 35, 'g'),
]
rows = '<div class="rows">\n'
for i, (name, price, mo, ap, rate, dot) in enumerate(REP, 1):
    rows += ('            <div class="row">\n'
             '              <i class="dot %s"></i>\n'
             '              <div class="body">\n'
             '                <div class="t">%d %s</div>\n'
             '                <div class="s">%s · %d명 모집(%s 신청 · <b>경쟁률 %d</b>) · <b>12-25 마감</b></div>\n'
             '              </div>\n'
             '              <div class="when">12-25</div>\n'
             '            </div>\n' % (dot, i, name, price, mo, format(ap, ','), rate))
rows += '          </div>\n          '
between('<div class="rows">\n            <div class="row">\n              <i class="dot g"></i>\n              <div class="body">\n                <div class="t">1 투에이엔',
        '<p class="note">공개 목록', rows)
rep('<div class="eyebrow">오늘 추천 · 15종</div>', '<div class="eyebrow">오늘 추천 · 6종</div>')
rep('<div class="head-note">후보 292건 · 전부 미신청</div>', '<div class="head-note">후보 291건 · 전부 미신청</div>')
between('<p class="note">공개 목록 <b>472건 전수</b>', '</p>',
        '<p class="note">공개 목록 <b>468건 전수</b>에서 판매중지·품절 4 · 49,990원 초과 68 · 남성용 14 · 출산·유아·키즈 30 · 반려동물 4 · 골프 1 · 기신청 56건을 빼고 후보 <b>291건</b>이에요. <b>오늘 마감 45건</b>이고, 오늘 새로 모집이 열린 캠페인이 <b>43건</b>(모두 12-25 23:59 마감)이에요.<br>추천 6종은 <b>전부 미신청</b>이에요 · 신청할 번호만 알려 주세요. 옵션이 2개 이상인 상품(센슬 3색 · 데데리트 장갑)은 실제 사진을 보고 골라 주세요. 사진은 <span class="mono">downloads/trials/2026-12-18/</span>, 전체 목록은 <span class="mono">downloads/trials_2026-12-18_0900_카카오_전체.md</span>에 있어요.</p>')

rep('<div class="eyebrow">최근 접수 완료 · 14건</div>', '<div class="eyebrow">최근 접수 완료 · 12-16 묶음 14건</div>')
rep('<div class="head-note">12-16 접수</div>', '<div class="head-note">12-17 접수 33건은 노트 참고</div>')

io.open(P, 'w', encoding='utf-8').write(s)
print('changed:', orig != s, len(orig), '->', len(s))
print('MISS:', len(miss))
for m in miss:
    print('  ', m)
