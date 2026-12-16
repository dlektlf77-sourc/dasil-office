#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-16 09:00 아침 점검 요약 (체험단 178행·후보 313·추천 15 · 네이버 52 · 위버스 · 1372 · ChatGPT 환불)
import io

P = 'index.html'
s = io.open(P, encoding='utf-8').read()
orig = s
miss = []


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n < count:
        miss.append(old[:80])
        return False
    s = s.replace(old, new, count)
    return True


def between(a, b, new):
    """a(포함) ~ b(미포함) 사이를 new로 바꾼다."""
    global s
    i = s.find(a)
    j = s.find(b, i + 1) if i >= 0 else -1
    if i < 0 or j < 0:
        miss.append('between:' + a[:50])
        return False
    s = s[:i] + new + s[j:]
    return True


# ── 1) 헤더·버전·푸터 ────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.16 06:31</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.16 09:00</div>')
rep("var STATUS_VER = '20261216_0915';", "var STATUS_VER = '20261216_0900';")
rep('<span>5개 방 · 12.16 06:31 기준</span>', '<span>5개 방 · 12.16 09:00 기준</span>')
rep('2026.12.15 20:05 기준', '2026.12.16 09:00 기준', count=4)

# ── 2) 히어로 칩 ─────────────────────────────────────────
rep('<span class="chip a"><i></i>오늘 발표 3건 전원 미당첨</span>',
    '<span class="chip a"><i></i>오늘 발표 16건 · 선정중</span>')

# ── 3) 아침 브리핑 카드 ──────────────────────────────────
rep('<div class="eyebrow">아침 브리핑 · 12.15 TUE</div>',
    '<div class="eyebrow">아침 브리핑 · 12.16 WED</div>')
rep('<div class="v">3~8<small>℃</small></div>', '<div class="v">4~6<small>℃</small></div>')
rep('<div class="m">현재 3℃ 흐림 · 15시 이슬비 5%(그 외 강수 0%)<br>미세먼지 좋음(PM10 5.0) · 초미세먼지 좋음(PM2.5 1.0)</div>',
    '<div class="m">하루 종일 비·이슬비 · 강수확률 100%<br>미세먼지 좋음(PM10 9) · 초미세먼지 좋음(PM2.5 3)</div>')

# 운세
rep('🔮 <b>오늘의 운세</b> · 98년생 호랑이띠 <b>97점 대길</b>(<b>육합</b>) — 행운 색 <b>남색</b>, 행운 숫자 <b>1</b> · 사수자리 <b>68점</b>(연보라 · <b>3·7</b>).',
    '🔮 <b>오늘의 운세</b> · 98년생 호랑이띠 · 사수자리 — 작게 쌓아 온 감각과 꾸준함이 빛나는 날, 할 일은 <b>세 가지로 추려서</b>. 행운 색 <b>빨강</b>, 행운 숫자 <b>9·4</b>.')

# 오늘의 핵심
between('🦉 <b>오늘의 핵심</b> · 09:15 확인', '</p></p>',
        '🦉 <b>오늘의 핵심</b> · 09:00 점검 <b>토너먼트 2위 · 6,140 XP</b>(08:41 6,140 → <b>변동 없음</b> · 09시 회차는 웹 <b>reCAPTCHA 오류로 XP 0</b>) · 1위와 <b>-8,524</b> · 3위와 <b>+3,561</b>이에요. 1위 Margo Bog 14,664는 밤사이 +1,554 올라 <b>1위 탈환은 사실상 어려움</b>, 목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 4일</b> · 영어 점프는 <b>섹션 8 유닛 22</b>부터 — reCAPTCHA가 풀리면 바로 재도전할게요. <b>822일 연속</b> · 보석 <b>448</b>(결제 0) · 하트 <b>4/5</b>.</p>')

# 체험단 요약 줄
between('🌸 <b>체험단</b> · 카카오 누적', '</p>',
        '🌸 <b>체험단</b> · 카카오 「신청한 체험단」 <b>178행</b>(응모 39 · 선정중 23 · 미당첨 116 · 당첨 0) · 모집중 후보 <b>313건</b> · 추천 <b>15종</b> 선택 대기(자동 신청 없음) · <b>오늘 발표 16건 전원 「당첨자 선정중」</b>(오늘 밤 23:59 이후 확인) · 네이버 MY <b>52건</b>(당첨 3 · 대기 9 · 미당첨 40 · <b>아베아 헤어토닉 미당첨 확정</b>)')

# 오늘 살필 것
between('⏰ <b>오늘 살필 것</b> · 카카오 <b>12-14·12-15', '</p>',
        '⏰ <b>오늘 살필 것</b> · <b>오늘 23:59 이후</b> 카카오 16건 결과 확인 · <b>힌스 립밤(15번)은 오늘 23:59 마감</b>이라 접수하려면 오늘 결정 · 네이버 신규 <b>아베아 미네랄 선스크린 핑크톤업+</b>(모집 12-22 · 발표 12-24 · 신청 16명) · 대기 9건 중 <b>아베아 워터글로우 크림 12-17 14시</b> · 추천 1~14번은 전부 <b>12-23 마감</b>')

# 위버스·1372 줄
between('🧸 <b>위버스</b> · 플러시 키링', '</p>',
        '🧸 <b>위버스</b> · 플러시 키링 4종 품절 유지(<b>08:34</b> 감시 정상·실패 0) · TWIMI <b>14종 중 4종</b> 판매 · 신유 주문 <b>58,000원 결제완료</b>(출고 2027-01-06~13)<br>⚖️ <b>1372·소비자원·KB</b> · 변동 없음 <span style="color:var(--muted)">(1372 처리완료 · 소비자원 대기 10,272번·배정 전 · KB 1차 진행)</span>')

# ── 4) 점검 요약 카드 헤더 ───────────────────────────────
rep('<small>12.16 09:15 · 토너먼트 2위 6,140 XP · 822일 · 하트 4/5</small>',
    '<small>12.16 09:00 · 오늘 발표 16건 선정중 · 후보 313건 · 2위 6,140 XP</small>')

# ── 5) 점검 요약 1. 발표 결과 ────────────────────────────
rep('<h3><span class="n">1</span>발표 결과<small>미당첨 7 · 내일 14</small></h3>',
    '<h3><span class="n">1</span>발표 결과<small>오늘 16 선정중</small></h3>')

between('<div class="bt">카카오 선물하기 · 12-14 4건', '          <div class="chk-sec">\n            <h3><span class="n">2</span>신규 후보',
        '''<div class="bt">카카오 선물하기 · 「신청한 체험단」 178행 전수 <span style="font-weight:700">(09:00 집계)</span></div>
              <div class="chk-num"><b>오늘 16 선정중</b><b>당첨 0</b><b>응모 39</b><b>미당첨 116</b></div>
              <p class="chk-li">응모 진행중 <b>39</b> · 당첨자 선정중 <b>23</b> · 미당첨 <b>116</b> · 당첨 <b>0</b> — 집계 API <b>404</b>를 우회해 1개월치(11-10~12-15) 탭을 끝까지 읽었어요</p>
              <p class="chk-li"><b>오늘(12-16) 발표 16건 전원 「당첨자 선정중」</b> — 결과 미게시(카카오는 발표일 <b>23:59 이후</b> 반영) · 프라나롬 티트리 꽃수 미스트 · 큐피드 울 터치 장갑 · 스테인리스 멀티쿠커 · 닥터포헤어 두피 앰플 · 지오마 바디스크럽 · 아이리버 종아리 마사지기 · 힌스 래디언스 밤 · 미니 보조배터리 · 안나수이 링 립밤 · 힌스 로글로우 젤 틴트 · 유리아쥬 스틱레브르 듀오 · 메디힐 토너패드 · aeyio 토트백 · 핑크춘식이 고데기 · 헤어 에센스 오일 · 인피니트 하트 귀걸이</p>
              <p class="chk-li">12-14 4건 · 12-15 3건은 어제 확인한 대로 <b>전부 미당첨 유지</b> · 새 당첨 <b>0건</b></p>
              <p class="chk-li"><span class="mu">공개 위시(친구공개 20건)는 전부 응모·선정 진행 중이라 삭제 대상 0건(비공개 5건 별도) · 캠페인 상세 API도 AUTH_REQUIRED</span></p>
            </div>
            <div class="chk-box">
              <div class="bt">네이버 MY 무료체험 · 52건 전수 <b>(캡차 없이 열림)</b></div>
              <p class="chk-li"><b>당첨 3</b> — 이스프렌 · 닥터시드 · 메종 드 위미에르(경품 신청 완료 · 메종은 12-15 후기 작성 완료)</p>
              <p class="chk-li"><b>아베아 프리미엄 스칼프 헤어토닉(12-15 10:00 발표) → 미당첨 확정</b> · 블랙빈 비건 샴푸(12-11)도 미당첨 재확인</p>
              <p class="chk-li"><b>발표 대기 9</b> — 아베아 워터글로우 크림(12-17 14시) · 로이어 클렌징폼(12-21 23시) · 쥬스투클렌즈(12-21 17시) · 리쥬란 카밍·블레미쉬(12-21 17시) · 하이드로겔 마스크 3종(12-22 10시) · 힌스 립밤(12-22 11시) · 닥터지 시카(12-22 17시) · 산다화 로션(12-23 12시)</p>
              <p class="chk-li">미당첨 <b>40</b> · 무신사는 <b>발표일 도래 없음</b>(탐색 제외) · MY 중복 행 3쌍은 네이버 표시 오류로 추정</p>
              <p class="chk-li"><span class="mu">12-12 이후 처음으로 영수증 캡차 없이 MY가 열렸어요 · 대기 9건 중 로이어·하이드로겔·쥬스투클렌즈·아베아 워터글로우 4건은 루나 접수분</span></p>
            </div>
          </div>

          ''')

# ── 6) 점검 요약 2. 신규 후보 ────────────────────────────
rep('<h3><span class="n">2</span>신규 후보<small>카카오 331건</small></h3>',
    '<h3><span class="n">2</span>신규 후보<small>카카오 313건</small></h3>')
rep('<p class="chk-li">모집중 <b>471건</b> 전수 조회 → 판매중지·품절 1 · 49,990원 이상 <b>71</b> · 남성·키즈 · 기신청 <b>168</b> 제외 = <b>후보 331건</b></p>',
    '<p class="chk-li">모집중 <b>471건</b> 전수 조회 → 판매중지·품절 <b>3</b> · 49,990원 초과 <b>66</b> · 남성·키즈 <b>36</b> · 기신청 <b>53</b> 제외 = <b>후보 313건</b></p>')

between('<span class="hot"><i>D-0</i>40</span>', '<span class="new"><i>D-7</i>36</span>',
        '''<span class="hot"><i>D-0</i>35</span>
              <span><i>D-1</i>35</span>
              <span><i>D-2</i>41</span>
              <span><i>D-3</i>41</span>
              <span><i>D-4</i>39</span>
              <span><i>D-5</i>37</span>
              <span><i>D-6</i>37</span>
              ''')
rep('<span class="new"><i>D-7</i>36</span>', '<span class="new"><i>D-7</i>48</span>')
rep('<p class="chk-li" style="margin-top:6px"><span class="mu">12-14 08:40 대비 새로 열린 캠페인 <b>59건</b>(전부 D-7 · <b>12-22 마감</b>) 중 후보 <b>36건</b> · 사라진 59건은 어제 마감분</span></p>',
    '<p class="chk-li" style="margin-top:6px"><span class="mu">12-15 11:50 대비 새로 열린 캠페인 <b>59건</b>(전부 D-7 · <b>12-23 마감</b>) · 사라진 59건은 어제 마감분 · D-0(오늘 마감)은 <b>35건</b></span></p>')

# 추천 15종 (점검 요약)
CHK_ROWS = '''<div class="chk-lab">추천 15종 (선택 대기 · 자동 신청 없음)</div>
            <div class="chk-rows">
              <div class="chk-row nw">
                <span class="no">1</span>
                <span class="nm">디어에이 모공블러 플러피 블러쉬 2종+브러쉬<span class="tg">D-7 신규</span><span class="ex">블러쉬 · 경쟁률 22</span></span>
                <span class="rt"><b>25,900원</b><small>20/446</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">2</span>
                <span class="nm">랑데자뷰 뷰티 퍼퓸 바디케어 세트<span class="tg">D-7 신규</span><span class="ex">바디케어 · 경쟁률 56</span></span>
                <span class="rt"><b>46,900원</b><small>20/1,126</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">3</span>
                <span class="nm">에이센트 고체탈취제 3종 세트 (꾸미기키트)<span class="tg">D-7 신규</span><span class="ex">탈취제 · 경쟁률 66</span></span>
                <span class="rt"><b>29,900원</b><small>15/992</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">4</span>
                <span class="nm">아로마티카 편백 에센셜오일 5ML<span class="tg">D-7 신규</span><span class="ex">아로마오일 · 경쟁률 83</span></span>
                <span class="rt"><b>39,200원</b><small>10/831</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">5</span>
                <span class="nm">라스트버튼 솔리드 퍼퓸 30ml (+키링)<span class="tg">D-7 신규</span><span class="ex">퍼퓸 · 경쟁률 86</span></span>
                <span class="rt"><b>39,800원</b><small>10/856</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">6</span>
                <span class="nm">비포문라이즈 울 소프트 니트 머플러 (6color)<span class="tg">D-7 신규</span><span class="ex">머플러 · 경쟁률 104</span></span>
                <span class="rt"><b>32,400원</b><small>10/1,044</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">7</span>
                <span class="nm">쥬디앤폴 클라우드 체크 머플러 선셋 로즈<span class="tg">D-7 신규</span><span class="ex">머플러 · 경쟁률 157</span></span>
                <span class="rt"><b>25,900원</b><small>5/787</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">8</span>
                <span class="nm">르셀르 핸드워시 300ml (집들이 선물)<span class="tg">D-7 신규</span><span class="ex">핸드워시 · 경쟁률 171</span></span>
                <span class="rt"><b>19,800원</b><small>5/856</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">9</span>
                <span class="nm">세인트스코트 탄생석·별자리 두줄 팔찌<span class="tg">D-7 신규</span><span class="ex">팔찌 · 경쟁률 146</span></span>
                <span class="rt"><b>14,900원</b><small>5/731</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">10</span>
                <span class="nm">미학 퍼퓸 핸드크림 50ml (4종 택1)<span class="tg">D-7 신규</span><span class="ex">핸드크림 · 경쟁률 226</span></span>
                <span class="rt"><b>31,000원</b><small>5/1,132</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">11</span>
                <span class="nm">코코도르 다퓸 향수 30ml (+메세지카드)<span class="tg">D-7 신규</span><span class="ex">향수 · 경쟁률 71</span></span>
                <span class="rt"><b>25,900원</b><small>10/707</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">12</span>
                <span class="nm">코코도르 걸이형 탈취제 2개입 X 2세트<span class="tg">D-7 신규</span><span class="ex">탈취제 · 경쟁률 67</span></span>
                <span class="rt"><b>21,900원</b><small>10/667</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">13</span>
                <span class="nm">모던맨션 925실버 레이어드 반지<span class="tg">D-7 신규</span><span class="ex">반지 · 경쟁률 151</span></span>
                <span class="rt"><b>28,310원</b><small>5/754</small></span>
              </div>
              <div class="chk-row nw">
                <span class="no">14</span>
                <span class="nm">픽켄드 소플립 파자마 홈웨어 세트<span class="tg">D-7 신규</span><span class="ex">파자마 · 경쟁률 197</span></span>
                <span class="rt"><b>39,900원</b><small>5/985</small></span>
              </div>
              <div class="chk-row d0">
                <span class="no">15</span>
                <span class="nm">힌스 잼 투 글라이드 립밤<span class="tg">D-0 오늘 마감</span><span class="ex">립밤 · 경쟁률 469 · 23:59</span></span>
                <span class="rt"><b>12,900원</b><small>20/9,380</small></span>
              </div>
            </div>
            '''
between('<div class="chk-lab">추천 14종 (선택 대기 · 자동 신청 없음)</div>',
        '<p class="chk-li" style="margin-top:6px"><span class="mu">사진 32장',
        CHK_ROWS)
rep('<p class="chk-li" style="margin-top:6px"><span class="mu">사진 32장 — downloads/trials_images/2026-12-15/ · 옵션 2개 이상 상품은 사진 보고 본인이 선택</span></p>',
    '<p class="chk-li" style="margin-top:6px"><span class="mu">사진 45장 — downloads/trials_2026-12-16/ · 옵션 2개 이상 상품은 사진 보고 본인이 선택 · 1~14번은 12-23 마감</span></p>')

# 네이버 신규 (점검 요약)
between('<div class="bt">네이버 스토어 무료체험 — 신규 4건 (모두 미신청)</div>',
        '</div>\n          </div>\n\n          <div class="chk-sec">\n            <h3><span class="n">3</span>위버스',
        '''<div class="bt">네이버 스토어 무료체험 — 신규 1건 (미신청)</div>
              <p class="chk-li"><b>아베아 미네랄 선스크린 핑크톤업+</b> 무료체험단 — 무기자차 선크림 50g · 25,600원 · <b>모집 12-16~12-22 23:59 · 25명 · 발표 12-24 10:00 · 신청 16명</b>(10시 기준, 경쟁률 낮음)</p>
              <p class="chk-li">로이어 클렌징폼은 이미 접수 완료분이라 제외 · 리쥬란·오푸리스·산다화는 12-14~15 확인분 그대로</p>
              <p class="chk-li"><span class="mu">신청은 루나 담당 범위와 겹치지 않게 확인만 했어요 · 원문 페이지에서 모집기간·발표일까지 확인</span></p>
              ''')

# ── 7) 점검 요약 3. 위버스 ───────────────────────────────
rep('<h3><span class="n">3</span>위버스 TWS<small>09:00 · 품절 유지</small></h3>',
    '<h3><span class="n">3</span>위버스 TWS<small>08:44 · 변동 없음</small></h3>')
rep('<p class="chk-li">TWIMI 노출 <b>12종</b> — 구매 가능 <b>4</b> / 품절 <b>8</b></p>',
    '<p class="chk-li">TWIMI <b>14종</b> — 구매 가능 <b>4</b> / 품절 <b>10</b></p>')
between('<p class="chk-li" style="margin-top:7px"><span class="mu">직전 품절 10종',
        '<div class="chk-box">',
        '<p class="chk-li" style="margin-top:7px"><span class="mu">품절 10종 — Plush Keyring 28,000 · Face Cushion 38,000 · Face Plush Keyring 25,000 · Acrylic Keyring 11,000 · String Pouch 29,000 · Photocard Holder 24,000 · Strap 25,000 · Magnet 18,000 · Sticker Set 12,000 · Lucky Draw(Acrylic Clip) 11,000 · 시즌그리팅 2025·2026·2027도 전부 품절</span></p>\n            ')
rep('<p class="chk-li">플러시 키링 <span class="mu">(sales/69187)</span> — <b>4종 품절 유지</b>(예약판매 표기 · 배송 2027.02.10~17) · 10분 감시 정상 <span class="mu">(18:44 확인 · 실패 0)</span></p>',
    '<p class="chk-li">플러시 키링 <span class="mu">(sales/69187)</span> — <b>4종 품절 유지</b>(예약판매 표기 · 배송 2027.02.10~17) · 10분 감시 정상 <span class="mu">(08:34 확인 · 실패 0 · 장바구니 4개)</span></p>')
rep('<p class="chk-li">신유 생일 모바일 주문 — 결제완료 · 출고 <b>2027-01-06~13</b></p>',
    '<p class="chk-li">신유 생일 모바일 주문 — <b>결제완료 · 2개 · 58,000원</b> · 출고 <b>2027-01-06~13</b></p>')
rep('<p class="chk-li">KB국민카드 해외이의제기 — 1차 진행 중 · <b>2027-01-15경 도착 시 개봉 금지·보관</b></p>',
    '<p class="chk-li">KB국민카드 해외이의제기 — 1차 진행 중 · <b>2027-01-15경 도착 시 개봉 금지·보관</b></p>\n              <p class="chk-li"><span class="mu">멤버십 약관 개정(12-15 12:00부터)은 42 GLOBAL 멤버십 대상이라 신유 모바일 굿즈 건과는 별개예요</span></p>')

# ── 8) 점검 요약 4. 듀오링고 ────────────────────────────
rep('<h3><span class="n">4</span>듀오링고<small>09:15 확인</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>09:00 회차 · 6,140 XP</small></h3>')

# ── 9) 점검 요약 5. 결제·메일 추가 + foot ───────────────
rep('<p class="chk-foot">09:00 수집 기준 · 자동 신청 없음 · 주문번호 등 개인정보는 빼고 정리했어요. 전체 후보 331건 목록은 따로 보관 중이에요.</p>',
    '''<div class="chk-sec">
            <h3><span class="n">5</span>결제·메일<small>ChatGPT 환불 확정</small></h3>
            <div class="chk-box">
              <div class="bt">ChatGPT 구독 — <b>13,000원 전액 환불 · 구독 해지 확정</b> (12-16 05:37 메일)</div>
              <p class="chk-li">OpenAI 케이스 <b>22952653</b> — 13,000원 전액 환불(부가세 포함 · 수일~10영업일 내 반영) · <b>구독 즉시 취소, 자동 갱신 없음</b></p>
              <p class="chk-li">Stripe 환불 <b>#3577-6045</b> · 크레딧노트 <b>EDEC2R4X-0007-CN-01</b>(11,818원 + 부가세 1,182원 = 13,000원 · 환불 수단 네이버페이)</p>
              <p class="chk-li">네이버페이 「취소하신 내역」 안내도 도착 — 결제측 취소까지 끝났어요</p>
              <p class="chk-li"><span class="mu">15분마다 돌던 결제 답변 감시는 목적 달성으로 일시중지 · 결제번호·계정 같은 개인정보는 빼고 적었어요</span></p>
            </div>
          </div>

          <p class="chk-foot">09:00 수집 기준 · 자동 신청 없음 · 주문번호 등 개인정보는 빼고 정리했어요. 전체 후보 313건 목록은 따로 보관 중이에요.</p>''')

# ── 10) 방 목록 한 줄 ───────────────────────────────────
rep('<span class="desc">카카오 후보 331 · 새로 +36 · 네이버 신규 4</span>',
    '<span class="desc">카카오 후보 313 · 오늘 16 선정중 · 네이버 신규 1</span>')
rep('<span class="desc">플러시 키링 품절 · TWIMI 4/12 구매가능</span>',
    '<span class="desc">플러시 키링 품절 · TWIMI 4/14 구매가능</span>')

# ── 11) 체험단 탭 ───────────────────────────────────────
rep('<h2>체험단 누적 <b>181건</b><br>모집중 후보 <b>331건</b></h2>',
    '<h2>체험단 누적 <b>181건</b><br>모집중 후보 <b>313건</b></h2>')
rep('<span class="chip a"><i></i>카카오 후보 331 · 새로 +36</span>',
    '<span class="chip a"><i></i>카카오 후보 313 · 새로 59</span>')
rep('<span class="chip g"><i></i>네이버 44</span>', '<span class="chip g"><i></i>네이버 52</span>')
rep('<span class="pm">12-14·12-15 7건 미당첨<br>응모 48 · 선정중 14</span>',
    '<span class="pm">오늘 16건 선정중 · 당첨 0<br>응모 39 · 선정중 23</span>')
rep('<span class="pv">44<small>건</small></span>', '<span class="pv">52<small>건</small></span>')
rep('<span class="pm">당첨 3 · 대기 6<br>미당첨 35 · 캡차 미확인</span>',
    '<span class="pm">당첨 3 · 대기 9<br>미당첨 40 · 캡차 열림</span>')

rep('<div class="eyebrow" style="color:#B37E7A">오늘 발표 · 12-15</div>',
    '<div class="eyebrow" style="color:#B37E7A">오늘 발표 · 12-16</div>')
rep('<div class="head-note" style="color:#B37E7A">20:05 기준</div>',
    '<div class="head-note" style="color:#B37E7A">09:00 기준</div>')
rep('<p class="big">오늘 발표 3건 · <b>전원 미당첨</b></p>',
    '<p class="big">오늘 발표 16건 · <b>전원 선정중</b></p>')
between('<p class="sub"><b>오늘(12-15) 3건</b>', '</p>',
        '<p class="sub"><b>오늘(12-16) 발표 예정 16건</b>은 아직 <b>「당첨자 선정중」</b>이에요 — 카카오는 발표일 <b>23:59 이후</b>에 결과가 반영돼서 <b>오늘 밤 또는 내일 아침</b>에 다시 확인해야 해요(힌스 젤 틴트 · 유리아쥬 듀오 · 안나수이 립밤 · 메디힐 토너패드 · aeyio 토트백 · 핑크춘식이 고데기 · 인피니트 하트 귀걸이 등)<br><b>12-14 4건 · 12-15 3건은 어제 확인대로 전부 미당첨</b> · 집계 API <b>404</b>를 우회해 「신청한 체험단」 <b>178행</b>을 끝까지 읽었어요<br>⏰ <b>추천 15종</b> 중 <b>15번 힌스 립밤은 오늘 23:59 마감</b> — 신청하려면 오늘 정해 주세요</p>')
rep('<span>카카오 누적 181건 · 오늘 13건 접수</span>',
    '<span>카카오 누적 181건 · 오늘 신규 0건</span>')
rep('<span>네이버 44건 · 당첨 3 · 대기 6 · 미당첨 35</span>',
    '<span>네이버 52건 · 당첨 3 · 대기 9 · 미당첨 40</span>')

rep('누적 <b>181건</b> · 모집중 후보 <b>331건</b> · 오늘 13건 접수(네쉬 1 + 12건)<br><b>12-14 4건 · 12-15 3건 전부 미당첨</b>(20:05) · 응모 48 · 선정중 14 · 미당첨 117 · <b>당첨 0</b>',
    '누적 <b>181건</b> · 모집중 후보 <b>313건</b> · 오늘 <b>신규 접수 0건</b><br><b>오늘 발표 16건 전원 선정중</b>(23:59 이후 반영) · 응모 <b>39</b> · 선정중 <b>23</b> · 미당첨 <b>116</b> · <b>당첨 0</b>')
rep('<div><b>117</b><span>미당첨</span></div>', '<div><b>116</b><span>미당첨</span></div>')
rep('<div class="eyebrow">오늘 추천 · 14종</div>', '<div class="eyebrow">오늘 추천 · 15종</div>')
rep('<div class="head-note">후보 331건 · 전부 미신청</div>', '<div class="head-note">후보 313건 · 전부 미신청</div>')

ROWS_TRIAL = '''<div class="rows">
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">1 디어에이 모공블러 플러피 블러쉬 2종+브러쉬 세트</div>
                <div class="s">25,900원 · 20명 모집(446 신청 · <b>경쟁률 22</b>) · <b>12-23 마감</b></div>
              </div>
              <div class="when">12-23</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">2 랑데자뷰 뷰티 퍼퓸 바디케어 세트</div>
                <div class="s">46,900원 · 20명 모집(1,126 신청 · 경쟁률 56) · <b>12-23 마감</b></div>
              </div>
              <div class="when">12-23</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">3 에이센트 크리스마스 고체탈취제 3종 세트</div>
                <div class="s">29,900원 · 15명 모집(992 신청 · 경쟁률 66) · <b>12-23 마감</b></div>
              </div>
              <div class="when">12-23</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">4 아로마티카 편백 에센셜오일 5ML</div>
                <div class="s">39,200원 · 10명 모집(831 신청 · 경쟁률 83) · <b>12-23 마감</b></div>
              </div>
              <div class="when">12-23</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">5 라스트버튼 솔리드 퍼퓸 30ml (+송태석 키링)</div>
                <div class="s">39,800원 · 10명 모집(856 신청 · 경쟁률 86) · <b>12-23 마감</b></div>
              </div>
              <div class="when">12-23</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">6 비포문라이즈 울 소프트 니트 머플러 (6color)</div>
                <div class="s">32,400원 · 10명 모집(1,044 신청 · 경쟁률 104) · <b>12-23 마감</b></div>
              </div>
              <div class="when">12-23</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">7 쥬디앤폴 클라우드 체크 머플러 선셋 로즈</div>
                <div class="s">25,900원 · 5명 모집(787 신청 · 경쟁률 157) · <b>12-23 마감</b></div>
              </div>
              <div class="when">12-23</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">8 르셀르 핸드워시 300ml (집들이 선물)</div>
                <div class="s">19,800원 · 5명 모집(856 신청 · 경쟁률 171) · <b>12-23 마감</b></div>
              </div>
              <div class="when">12-23</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">9 세인트스코트 탄생석·별자리 두줄 팔찌</div>
                <div class="s">14,900원 · 5명 모집(731 신청 · 경쟁률 146) · <b>12-23 마감</b></div>
              </div>
              <div class="when">12-23</div>
            </div>
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">10 미학 퍼퓸 핸드크림 50ml (4종 택1)</div>
                <div class="s">31,000원 · 5명 모집(1,132 신청 · 경쟁률 226) · <b>12-23 마감</b></div>
              </div>
              <div class="when">12-23</div>
            </div>
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">11 코코도르 다퓸 향수 30ml (+메세지카드)</div>
                <div class="s">25,900원 · 10명 모집(707 신청 · 경쟁률 71) · <b>12-23 마감</b></div>
              </div>
              <div class="when">12-23</div>
            </div>
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">12 코코도르 걸이형 탈취제 2개입 X 2세트</div>
                <div class="s">21,900원 · 10명 모집(667 신청 · 경쟁률 67) · <b>12-23 마감</b></div>
              </div>
              <div class="when">12-23</div>
            </div>
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">13 모던맨션 925실버 드망쉬 레이어드 반지</div>
                <div class="s">28,310원 · 5명 모집(754 신청 · 경쟁률 151) · <b>12-23 마감</b></div>
              </div>
              <div class="when">12-23</div>
            </div>
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">14 픽켄드 소플립 파자마 홈웨어 세트</div>
                <div class="s">39,900원 · 5명 모집(985 신청 · 경쟁률 197) · <b>12-23 마감</b></div>
              </div>
              <div class="when">12-23</div>
            </div>
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">15 힌스 잼 투 글라이드 립밤 <span class="tag p">오늘 마감</span></div>
                <div class="s">12,900원 · 20명 모집(9,380 신청 · 경쟁률 469) · <b>오늘 23:59 마감</b></div>
              </div>
              <div class="when">12-16</div>
            </div>
          </div>
          '''
between('<div class="rows">\n            <div class="row">\n              <i class="dot g"></i>\n              <div class="body">\n                <div class="t">1 라운드랩',
        '<p class="note">공개 목록 <b>471건 전수</b>',
        ROWS_TRIAL)

rep('<p class="note">공개 목록 <b>471건 전수</b>에서 판매중지·품절 1 · 49,990원 이상 71 · 남성/키즈 · 기신청 168건을 빼고 후보 <b>331건</b>이에요. <b>오늘 마감 40건</b>이고, 12-14 08:40 뒤 새로 모집이 열린 캠페인이 <b>59건</b>(모두 12-22 마감 · 그중 후보 36건)이에요.<br>추천 14종은 <b>전부 미신청</b>이에요 · 신청할 번호만 알려 주세요. 옵션이 2개 이상인 상품은 실제 사진을 보고 골라 주세요. 사진은 <span class="mono">downloads/trials_images/2026-12-15/</span>, 전체 목록은 <span class="mono">downloads/trials_2026-12-15_0900_카카오_전체.md</span>에 있어요.</p>',
    '<p class="note">공개 목록 <b>471건 전수</b>에서 판매중지·품절 3 · 49,990원 초과 66 · 남성/키즈 36 · 기신청 53건을 빼고 후보 <b>313건</b>이에요. <b>오늘 마감 35건</b>이고, 12-15 11:50 뒤 새로 모집이 열린 캠페인이 <b>59건</b>(모두 12-23 마감)이에요.<br>추천 15종은 <b>전부 미신청</b>이에요 · 신청할 번호만 알려 주세요. 옵션이 2개 이상인 상품은 실제 사진을 보고 골라 주세요. 사진은 <span class="mono">downloads/trials_2026-12-16/</span>, 전체 목록은 <span class="mono">downloads/trials_2026-12-16_0900_카카오_전체.md</span>에 있어요.</p>')

# 네이버 pane
rep('<div class="head-note">누적 44건</div>', '<div class="head-note">누적 52건</div>')
rep('남성용 제외 · MY 44행(당첨 3 — 닥터시드·이스프렌·<b>메종 드 위미에르</b> · 대기 6 · 미당첨 35)<br><b>메종 리뷰 완료</b>(사용자 보고) · 12-15 아베아 헤어토닉은 <b>영수증 캡차로 미확인</b>',
    '남성용 제외 · MY <b>52행</b>(당첨 3 — 닥터시드·이스프렌·<b>메종 드 위미에르</b> · 대기 9 · 미당첨 40)<br><b>메종 리뷰 완료</b>(사용자 보고) · <b>아베아 헤어토닉은 미당첨 확정</b> · 이번엔 <b>영수증 캡차 없이</b> MY가 열렸어요')
rep('<div><b>6</b><span>발표 대기</span></div>', '<div><b>9</b><span>발표 대기</span></div>')
rep('<div><b>35</b><span>미당첨</span></div>', '<div><b>40</b><span>미당첨</span></div>')
rep('<div class="c">아베아 스칼프 헤어토닉 <b>미확인</b><span>10:00 발표 · 로그인 영수증 캡차(총 구매 금액)로 MY 진입 막힘 · 캡차만 넘기면 바로 확인</span></div>',
    '''<div class="c">아베아 스칼프 헤어토닉 <b>미당첨 확정</b><span>12-15 10:00 발표 · 12-16 MY 전수(52건)에서 미당첨 확인</span></div>
            </div>
            <div class="tl-item on">
              <div class="d">12-16</div><div class="line"></div>
              <div class="c">MY 무료체험 <b>52건 전수 확인</b><span>당첨 3 · 대기 9 · 미당첨 40 · 영수증 캡차 없이 열림(12-12 이후 처음)</span></div>''')

rep('<div class="eyebrow">오늘 새로 열림 · 1건</div>\n            <div class="head-note">네이버 12-13</div>',
    '<div class="eyebrow">오늘 새로 열림 · 1건</div>\n            <div class="head-note">네이버 12-16</div>')
rep('<div class="t">아베아 주름미백 비타민C세럼 20% 무료체험 <span class="tag p">오늘 시작</span></div>\n                <div class="s">0원 무료체험 · 20명 모집 · 12-13 00:00~12-20 23:59 · 발표 12-22 14:00</div>',
    '<div class="t">아베아 미네랄 선스크린 핑크톤업+ 무료체험단 <span class="tag p">오늘 시작</span></div>\n                <div class="s">25,600원 · 25명 모집(신청 16명) · 12-16~12-22 23:59 · 발표 12-24 10:00</div>')
between('<p class="note"><b>메종 드 위미에르는 리뷰 작성 완료</b>', '\n        </div>',
        '''<p class="note"><b>아베아 미네랄 선스크린 핑크톤업+</b>는 무기자차 선크림 50g · 25명 모집에 신청 16명(10시 기준)이라 경쟁률이 낮아요 · <b>미신청</b>이고 접수는 루나 담당 범위와 겹치지 않게 확인만 했어요.<br>MY 무료체험 <b>52건</b>이 이번엔 <b>영수증 캡차 없이 열려</b> 당첨 3 · 대기 9 · 미당첨 40으로 정리했어요(12-12 이후 처음, 댓글 캡차도 없었어요).<br><b>아베아 프리미엄 스칼프 헤어토닉(12-15 발표)은 미당첨 확정</b> — 어제 캡차로 미뤄 둔 건이 오늘 정리됐어요.''' )

# ── 12) 위버스 탭 ──────────────────────────────────────
rep('<div class="head-note">12.15 09:00 확인</div>', '<div class="head-note">12.16 08:44 확인</div>')
rep('<div class="v">4<small>/ 12종</small></div>', '<div class="v">4<small>/ 14종</small></div>')
rep('<div class="m">캔뱃지 · 키체인 · 핀뱃지<br>데코참세트 구매 가능 · 8종 품절</div>',
    '<div class="m">캔뱃지 · 키체인 · 핀뱃지<br>데코참세트 구매 가능 · 10종 품절</div>')
rep('투위미 TWIMI는 노출 12종 중 4종 구매 가능 · 8종 품절이에요',
    '투위미 TWIMI는 14종 중 4종 구매 가능 · 10종 품절이에요')
rep('10분 감시 정상(실패 0 · 마지막 확인 12-15 09:00)',
    '10분 감시 정상(실패 0 · 마지막 확인 12-16 08:34)')

# ── 13) 1372 탭 ────────────────────────────────────────
rep('<div class="head-note">12-15 16:00 점검 · 변동 없음</div>',
    '<div class="head-note">12-16 09:00 점검 · 변동 없음</div>')
rep('''<div class="c">16:00 점검 · <b>변동 없음</b><span>1372 처리완료(12-03 15:06 답변) · 소비자원 신청서 검토중·배정 전 · KB 해외이의제기 1차 진행 중 · 16:00 확인</span></div>''',
    '''<div class="c">16:00 점검 · <b>변동 없음</b><span>1372 처리완료(12-03 15:06 답변) · 소비자원 신청서 검토중·배정 전 · KB 해외이의제기 1차 진행 중 · 16:00 확인</span></div>
          </div>
          <div class="tl-item on">
            <div class="d">12-16</div><div class="line"></div>
            <div class="c">09:00 점검 · <b>변동 없음</b><span>1372 처리완료 그대로 · 소비자원 신청서 검토중·담당자 배정 전(대기 10,272번) · KB 1차 이의제기 진행 중</span></div>''')
rep('<div class="head-note">@뮤즈 12-15 16:00 · 변동 없음</div>',
    '<div class="head-note">@뮤즈 12-16 09:00 · 변동 없음</div>')
between('<p class="note">오늘 19시 점검은 로그인 보안 절차', '<br>네 갈래 모두',
        '<p class="note">1372·소비자원 두 점검 액션은 <b>일시중지(paused)</b> 상태라 마지막 사이트 실확인은 <b>12-15 16:00(@뮤즈)</b>이고, <b>12-16 09:00 점검에서도 변동 없음</b>이에요 — 1372 처리완료 · 소비자원 신청서 검토중(담당자 배정 전 · 대기 10,272번) · KB 1차 이의제기 진행 중.')

# ── 14) 우편함 캐릭터 대사 최신값 ─────────────────────
rep("'카카오 후보 331건 중 오늘 마감이 40건이에요'", "'카카오 후보 313건 중 오늘 마감이 35건이에요'")
rep("'카카오 127 · 네이버 44 · 무신사 20 🌸'", "'카카오 181 · 네이버 52 · 무신사 20 🌸'")
rep("'오늘 08시에 새로 열린 58건 중 취향 3종 골랐어요 🌸'", "'오늘 새로 열린 59건 중 취향 15종 골랐어요 🌸'")
rep("'토너먼트 2위 2,949 XP · 1위와 5,359 차 🦉'", "'토너먼트 2위 6,140 XP · 1위와 8,524 차 🦉'")
rep("'키링 6종 품절 · 10분마다 확인 중'", "'키링 4종 품절 · 10분마다 확인 중'")

io.open(P, 'w', encoding='utf-8').write(s)
print('changed:', orig != s, 'len', len(orig), '->', len(s))
print('MISS:', miss)
for k in ['12.16 09:00', '313', '331', '6,140', '5,819', '14종', '12종', '178행', '22952653', '</p></p>']:
    print(repr(k), s.count(k))
