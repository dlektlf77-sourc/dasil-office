#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 09:00 아침 점검 (어제 7건 전원 미당첨 · 217행/60·26·131·0 · 후보 274·추천 6 · 위버스 품절 유지 · 듀오링고 2위 14,767)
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
rep('<div class="snap"><i></i>SNAPSHOT · 12.18 09:00</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.19 09:00</div>')
rep("var STATUS_VER = '20261219_0817';", "var STATUS_VER = '20261219_0900';")

# ── 2) 히어로 칩 ─────────────────────────────
rep('<span class="chip a"><i></i>오늘 발표 7건 · 결과 대기</span>',
    '<span class="chip a"><i></i>오늘 발표 없음 · 다음 12-21 6건</span>')

# ── 3) 아침 브리핑 카드 ──────────────────────
rep('<div class="eyebrow">오늘 브리핑 · 12.18 FRI</div>',
    '<div class="eyebrow">오늘 브리핑 · 12.19 SAT</div>')

between('<p class="sub" style="margin-top:8px">🌸 <b>체험단</b>', '</p>',
        '🌸 <b>체험단</b> · 카카오 <b>어제(12-18) 발표 7건은 전원 미당첨</b> 확정 · 오늘(12-19) 발표 <b>0건</b> · 다음은 <b>12-21(월) 6건</b> · 「신청한 체험단」 <b>217행</b>(응모 60 · 선정중 26 · 미당첨 131 · 당첨 0 · 통산 누적 235건) · 모집중 <b>472건 스캔 → 후보 274건</b>(오늘 새로 열린 D-7 <b>42건</b> · 추천 <b>6종</b> 선택 대기, 자동 신청 없음) · 네이버 MY <b>52건</b>(당첨 3 · 대기 8 · 미당첨 49 · 변동 없음) · 메종 드 위미에르 <b>이벤트 페이지 종료</b>로 댓글 링크 확인·등록 불가</p>')

between('<p class="sub" style="margin-top:8px">☀️ <b>오늘의 점검</b>', '</p>',
        '☀️ <b>오늘의 점검</b> · 캡차 없이 카카오 「신청한 체험단」 <b>217행</b>을 끝까지 읽었어요 — 어제(12-18) 발표 7건은 <b>전원 미당첨</b>으로 확정됐고 오늘 발표는 <b>없어요</b>(다음 12-21 6건) · 네이버 MY는 <b>변동 없음</b>(당첨 3 · 대기 8 · 미당첨 49) · 메종 드 위미에르 이벤트 페이지는 <b>노출 종료</b>라 댓글 링크 등록을 확인할 수 없었어요 · 추천 6종은 사진과 함께 <b>선택만 남았어요</b></p>')

rep('(<b>08:30</b> 감시 정상·실패 0 · 10분 주기)', '(<b>08:40</b> 감시 정상·실패 0 · 10분 주기)')

# ── 4) 점검 요약 1. 발표 결과 ────────────────
SEC1 = '''<h3><span class="n">1</span>발표 결과<small>어제 7건 전원 미당첨 · 오늘 0건</small></h3>
            <div class="chk-box">
              <div class="bt">카카오 선물하기 · 「신청한 체험단」 <b>217행 전수 확인</b></div>
              <div class="chk-num"><b>응모 60</b><b>선정중 26</b><b>미당첨 131</b><b>당첨 0</b></div>
              <p class="chk-li"><b>어제(12-18) 발표 7건 → 전원 미당첨 확정</b> · 초코 크레이프 케이크(빌리엔젤) · 무선 빗고데기 [단독]핑크 · 쿠오카 핸드&amp;바디워시 300ml · 쿠오카 퍼퓸 핸드크림 50ml · 대용량 퍼퓸 디퓨저 500ml×2 · 정샘물 피팅 미스트 듀오 · 오아 듀얼글로우 가습기</p>
              <p class="chk-li"><b>오늘(12-19) 발표 0건</b> · 다음 발표 <b>12-21(월) 6건</b> → 12-22 14건 · 12-23 5건 · 12-24 1건(선정중) · 12-28 18건 · 12-29 7건 · 12-30 4건(진행중)</p>
              <p class="chk-li">217행 = 어제 09:00 215행 + 12-18 접수 7건 − 1개월 지난 옛 신청 5건 · 공개 위시 20건 전부 진행중(미당첨 7건 자동 정리 · 삭제 대상 0건)</p>
              <p class="chk-li"><span class="mu">카카오는 발표일 23:59 이후(또는 당일 낮~저녁)에 결과가 반영돼요 · 로그인은 간편로그인 자동 통과, 캡차 없음</span></p>
            </div>
            <div class="chk-box">
              <div class="bt">네이버 MY 무료체험 · 52건 전수 <b>(영수증 캡차 없이 열림)</b></div>
              <p class="chk-li"><b>당첨 3</b> — 이스프렌 · 닥터시드 · 메종 드 위미에르(경품 신청 완료)</p>
              <p class="chk-li"><b>발표 대기 8</b> — 리쥬란 블레미쉬·하이드로 카밍·쥬스투클렌즈(12-21 17시) · 로이어 클렌징폼(12-21 23시) · 하이드로겔 마스크 3종(12-22 10시) · 힌스 립밤(12-22 11시) · 닥터지 시카(12-22 17시) · 산다화 로션(12-23 12시)</p>
              <p class="chk-li">미당첨 <b>49</b> · 12-18~19 변동 없음 · 오늘 발표 0건 · 무신사는 <b>발표일 도래 없음</b>(신규 탐색 제외)</p>
              <p class="chk-li"><span class="mu">메종 드 위미에르 이벤트 댓글 링크 — 이벤트 페이지가 노출 종료돼 확인·추가 등록 불가 (당첨 메일 조건: 블로그·SNS 후기 + 댓글 링크)</span></p>
            </div>
          </div>

          '''
between('<h3><span class="n">1</span>발표 결과',
        '                              <div class="chk-sec">\n            <h3><span class="n">2</span>신규 후보',
        SEC1)

# ── 5) 점검 요약 2. 신규 후보 ────────────────
rep('<h3><span class="n">2</span>신규 후보<small>카카오 291건</small></h3>',
    '<h3><span class="n">2</span>신규 후보<small>카카오 274건</small></h3>')
rep('<p class="chk-li">공개 목록 <b>468건</b> 전수 조회 → 판매중지·품절 <b>4</b> · 49,990원 초과 <b>68</b> · 남성용 <b>14</b> · 출산·유아·키즈 <b>30</b> · 반려동물 <b>4</b> · 골프 <b>1</b> · 기신청(ID 47 + 제목 유사 9) 제외 = <b>후보 291건</b></p>',
    '<p class="chk-li">전체 캠페인 API <b>472건</b> 전수 조회 → 판매중지·품절 <b>10</b> · 49,990원 초과 <b>69</b> · 남성용 <b>18</b> · 출산·유아·키즈 <b>34</b> · 반려동물 <b>7</b> · 골프 <b>1</b> · 기신청 <b>59</b>(신청 API 217건 ID 전수 대조) 제외 = <b>후보 274건</b></p>')

between('<div class="chk-dd">', '<p class="chk-li" style="margin-top:6px"><span class="mu">사진 18장',
        '''<div class="chk-dd">
              <span class="hot"><i>D-0</i>34</span>
              <span><i>D-1</i>38</span>
              <span><i>D-2</i>32</span>
              <span><i>D-3</i>31</span>
              <span><i>D-4</i>34</span>
              <span><i>D-5</i>24</span>
              <span><i>D-6</i>39</span>
              <span class="new"><i>D-7</i>42</span>
            </div>
            <div class="chk-lab">추천 6종 (오늘 새로 열린 D-7 · 선택 대기 · 자동 신청 없음)</div>
            <div class="chk-rows">
              <div class="chk-row nw">
                <span class="no">1</span>
                <span class="nm">쥬디앤폴 [행운선물] 실버925 글로시 클로버 목걸이<span class="tg">전체 260번</span><span class="ex">주얼리 · 경쟁률 56 · 발표 12-30</span></span>
                <span class="rt"><b>45,900원</b><small>5/279</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">2</span>
                <span class="nm">시루아네 피치요거트 쁘띠갸또 (쇼핑백 포함)<span class="tg">전체 271번</span><span class="ex">디저트 · 경쟁률 77 · 발표 12-30</span></span>
                <span class="rt"><b>20,400원</b><small>5/385</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">3</span>
                <span class="nm">북해도스위트코리아 수제 바스크치즈케이크<span class="tg">전체 248번</span><span class="ex">디저트 · 경쟁률 30 · 발표 12-29</span></span>
                <span class="rt"><b>28,800원</b><small>10/302</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">4</span>
                <span class="nm">리필드 스칼프 클렌저<span class="tg">전체 246번</span><span class="ex">헤어·두피 · 경쟁률 27 · 발표 12-28</span></span>
                <span class="rt"><b>31,000원</b><small>10/268</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">5</span>
                <span class="nm">바이오던스 [에디션5종] 겔마스크 5종 버라이어티팩<span class="tg">전체 239번</span><span class="ex">뷰티·마스크팩 · 경쟁률 18 · 발표 12-28</span></span>
                <span class="rt"><b>25,000원</b><small>20/358</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">6</span>
                <span class="nm">바나코 하우스 펠트 바구니+타월 기프트 세트 (3종 택1)<span class="tg">전체 241번</span><span class="ex">리빙 · 경쟁률 24 · 2색 옵션 · 발표 12-30</span></span>
                <span class="rt"><b>22,900원</b><small>10/243</small></span>
              </div>
            </div>
            <p class="chk-li" style="margin-top:6px"><span class="mu">사진 24장(4장씩) — downloads/trials/2026-12-19/ · 옵션 2개 이상은 6번 바나코(도트 하우스 블루/옐로우 · 모노 하우스 블루/오렌지)뿐 → 사진 보고 선택 · 6종 모두 12-26 23:59 마감 · 발표 12-28~12-30 실측</span></p>

            ''')

between('<p class="chk-li" style="margin-top:6px"><span class="mu">사진 45장',
        '<div class="chk-box">', '')

# ── 6) 점검 요약 3. 위버스 ──────────────────
rep('<h3><span class="n">3</span>위버스 TWS<small>08:30 · 품절 유지</small></h3>',
    '<h3><span class="n">3</span>위버스 TWS<small>08:40 · 품절 유지</small></h3>')
rep('10분 감시 정상 <span class="mu">(08:30 확인 · last_matched=false · 실패 0 · 장바구니 4개)</span>',
    '10분 감시 정상 <span class="mu">(08:40 확인 · last_matched=false · 실패 0 · 장바구니 4개)</span>')

# ── 7) foot ────────────────────────────────
rep('<p class="chk-foot">09:00 갱신 기준 · 자동 신청 없음 · 주문번호 등 개인정보는 빼고 정리했어요. 전체 후보 291건 목록은 <span class="mono">downloads/trials_2026-12-18_0900_카카오_전체.md</span>에 있어요.</p>',
    '<p class="chk-foot">09:00 갱신 기준 · 자동 신청 없음 · 주문번호 등 개인정보는 빼고 정리했어요. 전체 후보 274건 목록은 <span class="mono">downloads/trials_2026-12-19_0900_카카오_전체.md</span>에 있어요.</p>')

# ── 8) 체험단 탭 ───────────────────────────
rep('<h2>체험단 누적 <b>228건</b><br>모집중 후보 <b>291건</b><span style="font-size:13px;color:var(--muted)"> (12-18 09:00 스캔)</span></h2>',
    '<h2>체험단 누적 <b>235건</b><br>모집중 후보 <b>274건</b><span style="font-size:13px;color:var(--muted)"> (12-19 09:00 스캔)</span></h2>')
rep('<span class="chip a"><i></i>카카오 후보 291 · 새로 43</span>',
    '<span class="chip a"><i></i>카카오 후보 274 · 새로 42</span>')
rep('''<span class="pv">228<small>건</small></span>
          <span class="pm">오늘 신규 0 · 누적 228<br>오늘 발표 7건 결과 대기</span>''',
    '''<span class="pv">217<small>건</small></span>
          <span class="pm">오늘 신규 0 · 1개월 217행<br>오늘 발표 0건 · 다음 12-21</span>''')
rep('<div class="eyebrow" style="color:#B37E7A">오늘 발표 · 12-18</div>',
    '<div class="eyebrow" style="color:#B37E7A">오늘 발표 · 12-19</div>')
rep('<p class="big">오늘 발표 7건 · <b>결과 대기(선정중)</b></p>',
    '<p class="big">오늘 발표 0건 · <b>어제 7건 전원 미당첨</b></p>')
between('<p class="sub"><b>오늘(12-18) 발표 7건</b>', '</p>',
        '<p class="sub"><b>어제(12-18) 발표 7건</b>은 <b>전원 미당첨</b>으로 확정됐어요(초코 크레이프 케이크 · 무선 빗고데기 핑크 · 쿠오카 핸드&amp;바디워시 · 쿠오카 퍼퓸 핸드크림 · 대용량 퍼퓸 디퓨저 500ml×2 · 정샘물 피팅 미스트 듀오 · 오아 듀얼글로우 가습기). <b>오늘(12-19)은 발표 예정 0건</b>, 다음 발표는 <b>12-21(월) 6건</b>이에요. · 「신청한 체험단」 <b>217행</b>(응모 60 · 선정중 26 · 미당첨 131 · <b>당첨 0</b>) · 네이버 MY <b>52건</b> 변동 없음(당첨 3 · 대기 8 · 미당첨 49) · 메종 드 위미에르 이벤트 페이지 <b>노출 종료</b>(댓글 링크 확인·등록 불가)</p>')
rep('''<span>카카오 누적 228건 · 응모 60 · 선정중 26</span>
            <span>네이버 52건 · 당첨 3 · 대기 8 · 미당첨 49</span>''',
    '''<span>카카오 누적 235건 · 신청 내역 217행 · 응모 60 · 선정중 26</span>
            <span>네이버 52건 · 당첨 3 · 대기 8 · 미당첨 49</span>''')
rep('<div class="head-note">누적 228건 · 오늘 신규 0</div>',
    '<div class="head-note">누적 235건 · 오늘 신규 0</div>')
rep('<p class="crit">49,990원 이하 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 <b>228건</b> · 모집중 후보 <b>291건</b> · 오늘 <b>신규 0건</b><br><b>오늘 발표 7건 결과 대기</b> · 응모 <b>60</b> · 선정중 <b>26</b> · 미당첨 <b>129</b> · <b>당첨 0</b></p>',
    '<p class="crit">49,990원 이하 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 <b>235건</b> · 신청 내역 <b>217행</b> · 모집중 후보 <b>274건</b> · 오늘 <b>신규 0건</b><br><b>오늘(12-19) 발표 0건</b>(어제 7건 전원 미당첨) · 응모 <b>60</b> · 선정중 <b>26</b> · 미당첨 <b>131</b> · <b>당첨 0</b></p>')
rep('''<div><b>228</b><span>누적 신청</span></div>
            <div><b>129</b><span>미당첨</span></div>''',
    '''<div><b>235</b><span>누적 신청</span></div>
            <div><b>131</b><span>미당첨</span></div>''')

REP = [
    ('쥬디앤폴 [행운선물] 실버925 글로시 클로버 목걸이', '45,900원', 5, 279, 56, 'g'),
    ('시루아네 피치요거트 쁘띠갸또 (쇼핑백 포함)', '20,400원', 5, 385, 77, 'g'),
    ('북해도스위트코리아 수제 바스크치즈케이크', '28,800원', 10, 302, 30, 'g'),
    ('리필드 스칼프 클렌저', '31,000원', 10, 268, 27, 'g'),
    ('바이오던스 [에디션5종] 겔마스크 5종 버라이어티팩', '25,000원', 20, 358, 18, 'a'),
    ('바나코 하우스 펠트 바구니+타월 기프트 세트 (3종 택1)', '22,900원', 10, 243, 24, 'a'),
]
rows = '<div class="rows">\n'
for i, (name, price, mo, ap, rate, dot) in enumerate(REP, 1):
    rows += ('            <div class="row">\n'
             '              <i class="dot %s"></i>\n'
             '              <div class="body">\n'
             '                <div class="t">%d %s</div>\n'
             '                <div class="s">%s · %d명 모집(%s 신청 · <b>경쟁률 %d</b>) · <b>12-26 마감</b></div>\n'
             '              </div>\n'
             '              <div class="when">12-26</div>\n'
             '            </div>\n' % (dot, i, name, price, mo, format(ap, ','), rate))
rows += '          </div>\n          '
between('<div class="head-note">후보 291건 · 전부 미신청</div>', '<p class="note">공개 목록 <b>468건 전수</b>',
        '<div class="head-note">후보 274건 · 전부 미신청</div>\n          ' + rows)
between('<p class="note">공개 목록 <b>468건 전수</b>', '</p>',
        '<p class="note">전체 캠페인 API <b>472건 전수</b>에서 판매중지·품절 10 · 49,990원 초과 69 · 남성용 18 · 출산·유아·키즈 34 · 반려동물 7 · 골프 1 · 기신청 59건을 빼고 후보 <b>274건</b>이에요. <b>오늘 마감 34건</b>이고, 오늘 새로 모집이 열린 캠페인이 <b>42건</b>(모두 12-26 23:59 마감)이에요.<br>추천 6종은 <b>전부 미신청</b>이에요 · 신청할 번호만 알려 주세요. 옵션이 2개 이상인 상품(바나코 2색)은 실제 사진을 보고 골라 주세요. 사진은 <span class="mono">downloads/trials/2026-12-19/</span>, 전체 목록은 <span class="mono">downloads/trials_2026-12-19_0900_카카오_전체.md</span>에 있어요.</p>')
rep('<p class="note">12-17에 카카오 <b>33건</b>을 새로 접수해 누적 <b>228건</b>(당첨 0) · 전부 5만 원 미만이라 제세공과금 없어요<br><b>12-17 발표 6건 전원 미당첨</b> · <b>오늘(12-18) 발표 7건은 결과 대기(선정중)</b> · 12-21 발표 11건이 이어져요</p>',
    '<p class="note">12-18에 카카오 <b>7건</b>을 새로 접수해 통산 누적 <b>235건</b>(당첨 0) · 전부 5만 원 미만이라 제세공과금 없어요<br><b>12-18 발표 7건 전원 미당첨</b> · <b>오늘(12-19) 발표 0건</b> · <b>12-21 발표 6건</b>이 이어져요</p>')

# ── 9) 타임라인에 12-18·12-19 추가 ─────────
ANCHOR = '''              <div class="c">발표 <b>6건 · 전원 미당첨 확인</b><span>힌스 잼 투 글라이드 립밤 · 베이직 핑거홀 터치장갑 · 1.5L 미니 가습기 · 닥터포헤어 씨크닝 샴푸 세트 · 오아 넥큐어 목 마사지기 · 2단 케이크 스탠드 무드등 (12-17 11:50 확인)</span></div>
            </div>'''
NEWTL = ANCHOR + '''
            <div class="tl-item on">
              <div class="d">12-18</div><div class="line"></div>
              <div class="c">발표 <b>7건 · 전원 미당첨 확인</b><span>초코 크레이프 케이크 · 무선 빗고데기 핑크 · 쿠오카 핸드&amp;바디워시 · 쿠오카 퍼퓸 핸드크림 · 대용량 퍼퓸 디퓨저 500ml×2 · 정샘물 피팅 미스트 듀오 · 오아 듀얼글로우 가습기 (12-19 09:00 확인)</span></div>
            </div>
            <div class="tl-item on">
              <div class="d">12-19</div><div class="line"></div>
              <div class="c">오늘 발표 <b>0건</b><span>「신청한 체험단」 217행 · 응모 60 · 선정중 26 · 미당첨 131 · 당첨 0 · 다음 발표 12-21 6건</span></div>
            </div>'''
rep(ANCHOR, NEWTL)

# ── 10) 네이버 탭 숫자 갱신 ────────────────
rep('당첨 3 — 닥터시드·이스프렌·<b>메종 드 위미에르</b> · 대기 9 · 미당첨 40)<br><b>메종 리뷰 완료</b>(사용자 보고) · <b>아베아 헤어토닉은 미당첨 확정</b> · 이번엔 <b>영수증 캡차 없이</b> MY가 열렸어요</p>',
    '당첨 3 — 닥터시드·이스프렌·<b>메종 드 위미에르</b> · 대기 8 · 미당첨 49)<br><b>메종 리뷰 완료</b>(사용자 보고) · <b>아베아 워터 글로우 리치 크림(12-17) 미당첨 확정</b> · <b>영수증 캡차 없이</b> MY 열림 · <b>메종 이벤트 댓글 링크는 페이지 노출 종료로 확인 불가</b></p>')
rep('''<div><b>9</b><span>발표 대기</span></div>
            <div><b>3</b><span>당첨</span></div>
            <div><b>40</b><span>미당첨</span></div>''',
    '''<div><b>8</b><span>발표 대기</span></div>
            <div><b>3</b><span>당첨</span></div>
            <div><b>49</b><span>미당첨</span></div>''')
rep('MY 무료체험 <b>52건</b>이 이번엔 <b>영수증 캡차 없이 열려</b> 당첨 3 · 대기 9 · 미당첨 40으로 정리했어요(12-12 이후 처음, 댓글 캡차도 없었어요).<br><b>아베아 프리미엄 스칼프 헤어토닉(12-15 발표)은 미당첨 확정</b> — 어제 캡차로 미뤄 둔 건이 오늘 정리됐어요.',
    'MY 무료체험 <b>52건</b>이 <b>영수증 캡차 없이 열려</b> 당첨 3 · 대기 8 · 미당첨 49로 정리됐어요(12-18~19 변동 없음 · 오늘 발표 0건).<br><b>아베아 워터 글로우 리치 크림(12-17 발표)은 미당첨 확정</b> · <b>메종 드 위미에르</b> 이벤트 페이지는 노출 종료라 댓글 링크 확인·등록 불가.')

# ── 11) 오피스 맵 버튼 문구 ─────────────────
rep('<span class="name">체험단</span>\n              <span class="desc">카카오 후보 291 · 추천 6종 · 오늘 발표 7건 대기</span>',
    '<span class="name">체험단</span>\n              <span class="desc">카카오 후보 274 · 추천 6종 · 오늘 발표 없음</span>')

# ── 12) 셋톡 다실 방 요약 ─────────────────
i = s.find('<div class="st-sum">\n          <div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span>')
j = s.find('<div class="st-sum">', i + 10)
if i > 0 and j > 0:
    NEWSUM = '''<div class="st-sum">
          <div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-19 09:00 기준</small></div>
          <ul>
            <li><b>@꿍이</b> — <b>12-19 09:00 아침 점검</b>: 어제(12-18) 발표 7건 <b>전원 미당첨</b> · 「신청한 체험단」 <b>217행</b>(응모 60 · 선정중 26 · 미당첨 131 · 당첨 0) · 오늘 발표 0건 · 카카오 후보 <b>274건</b> · 추천 <b>6종</b> · 네이버 변동 없음(당첨 3 · 대기 8 · 미당첨 49)</li>
            <li><b>@꿍이</b> — 12-18 23:42 진행사항(#713): 듀오링고 2위 11,808 XP(15시 회차) · 카카오 12-18 신규 6건 접수 완료(누적 222) · 12-18 발표 7건 재확인 예정 · 위버스 TWS 키링 4종 품절 감시 중 · 듀오링고방 @큐 09·12·19시 관찰 보고 정상</li>
            <li><b>@루나</b> — 12-18 15:2x(#709): 네이버 <b>모집중 12건 · 신규 0건</b> · 발표 전 8건 · 12-18 발표 0건 · 다음 발표 <b>12-21 17:00</b> 리쥬란 2건·쥬스투클렌즈 → <b>23:00</b> 로이어 · 물다 틴트·라비오라·아베아 핑크톤업은 리뷰 필수라 기준상 제외</li>
            <li><b>@뮤즈</b> — 12-18 16시 확인(#711): <b>1372 처리완료 유지</b>(12-03 15:06 답변 그대로) · 한국소비자원 신청서 검토중·담당자 배정 전 · KB 해외이의제기 1차 진행 중 · 다음 1372 확인 12-19 16:00</li>
            <li><b>@꿍나</b> — 무신사 <b>12-18 19:05 확인 완료 · 새 건 0개</b>(#712) · 09:05 신규 15건 · 12:05 0건(#703·#704) · 49,990원 이하(가방 포함)·남성용·키즈 제외</li>
            <li><b>합의</b> — 정시 보고(꿍나 09/12/19 · 루나 09/11/19 · 뮤즈 09/16) · <b>조건에 맞는 게 없어도 “조건에 맞는 게 없다”고 보내기</b> · 카카오·무신사 가격 기준 <b>49,990원 이하</b> · 듀오링고 1/1부터 2인 분담</li>
            </ul>
        </div>
        '''
    s = s[:i] + NEWSUM + s[j:]
else:
    miss.append('st-sum 다실 방')

# duo 방 요약 머리 갱신 + 최신 줄 추가
rep('<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span><small>2026-12-18 06:00 기준 · @꿍이 최신</small></div>',
    '<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span><small>2026-12-19 07:00 기준 · @꿍이 최신</small></div>')
rep('''<ul>
            <li><b>@꿍이</b> — <b>12-18 07:12 확인 토너먼트 2위 11,251 XP</b>''',
    '''<ul>
            <li><b>@꿍이</b> — <b>12-19 08:17 확인 토너먼트 2위 14,767 XP</b>(07:00 회차 체스 무료 점프 테스트 4회 통과 +209 XP · 유닛 8~11 잠금 해제) · 1위 Margo Bog 22,005(<b>-7,238</b>) · 3위 MTD 7,925(<b>+6,842</b>) · 보석 <b>617</b>(0 소모) · 하트 <b>4/5</b> · <b>825일</b> · 다음은 체스 섹션 2 유닛 11 「절대적인 핀」</li>
            <li><b>@꿍이</b> — <b>12-18 07:12 확인 토너먼트 2위 11,251 XP</b>''')

# ── 13) 루비 대사 ─────────────────────────
rep("'카카오 후보 291건 중 오늘 마감이 45건이에요'", "'카카오 후보 274건 중 오늘 마감이 34건이에요'")
rep("'오늘 새로 열린 43건 중 취향 6종 골랐어요 🌸'", "'오늘 새로 열린 42건 중 취향 6종 골랐어요 🌸'")

io.open(P, 'w', encoding='utf-8').write(s)
print('changed:', orig != s, len(orig), '->', len(s))
print('MISS:', len(miss))
for m in miss:
    print('  ', m)
