#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-20 09:00 아침 점검 + 09:02 정기 회차(스페인어 코스 무료 점프 테스트 5회 통과 · 23,866 XP · 09:42 리더보드)
import io
import re

P = 'index.html'
s = io.open(P, encoding='utf-8').read()
orig = s
miss = []


def rep(old, new, count=1):
    global s
    if s.count(old) < count:
        miss.append('REP:' + old[:80])
        return False
    s = s.replace(old, new, count)
    return True


def between(a, b, new, include_a=False, include_b=False):
    global s
    i = s.find(a)
    j = s.find(b, i + 1) if i >= 0 else -1
    if i < 0 or j < 0:
        miss.append('BETWEEN:' + a[:60])
        return False
    start = i if include_a else i
    end = j + len(b) if include_b else j
    s = s[:start] + new + s[end:]
    return True


# ════════════════════════════════════════════════════════════
# 1) 헤더·버전·브리핑 카드
# ════════════════════════════════════════════════════════════
rep('<div class="snap"><i></i>SNAPSHOT · 12.19 19:00</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.20 09:00</div>')
rep('<span>5개 방 · 12.19 19:00 기준</span>', '<span>5개 방 · 12.20 09:00 기준</span>')
rep('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.19 19:00 기준</p>',
    '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.20 09:00 기준</p>')

# 히어로 칩
rep('<span class="chip p"><i></i>토너먼트 2위 · 23,616 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 23,866 XP</span>')
rep('<span class="chip a"><i></i>오늘 발표 없음 · 다음 12-21 6건</span>',
    '<span class="chip a"><i></i>오늘 발표 없음 · 다음 12-21 11건</span>')

# 브리핑 카드 머리
rep('<div class="eyebrow">오늘 브리핑 · 12.19 SAT</div>',
    '<div class="eyebrow">오늘 브리핑 · 12.20 SUN</div>')
rep('''<div class="eyebrow">오늘 브리핑 · 12.20 SUN</div>
          <div class="head-note">19:00 저녁 기준</div>''',
    '''<div class="eyebrow">오늘 브리핑 · 12.20 SUN</div>
          <div class="head-note">09:00 아침 기준</div>''')

# 날씨 stat
rep('''<div class="v">-2~4<small>℃</small></div>
            <div class="m">지금 <b>구름 조금 -1℃</b>(체감 -3℃) · 종일 구름 많고 <b>강수 0%</b><br>미세먼지 보통(PM10 38) · 초미세먼지 보통(PM2.5 29) · 내일 <b>-5~1℃</b> 더 추워져요</div>''',
    '''<div class="v">-6~3<small>℃</small></div>
            <div class="m">지금 <b>대체로 맑음 -6℃</b>(체감 -4℃) · 오전 -6~-4℃ · 오후 0~3℃ · <b>강수 0%</b><br>미세먼지 <b>좋음</b>(PM10 19) · 초미세먼지 <b>좋음</b>(PM2.5 11) · 일출 07:41 · 일몰 17:16</div>''')

# 대표 카드 (듀오링고)
rep('<div class="m">12-20 08:59 확인 <b>토너먼트 2위</b> · 23,616 XP<br>1위 Margo Bog 32,062(<b>-8,446</b>) · 3위 MTD 9,463(<b>+14,153</b>) · 하트 4/5 · 보석 777 · 826일</div>',
    '<div class="m">12-20 09:42 확인 <b>토너먼트 2위</b> · 23,866 XP<br>1위 Margo Bog 32,062(<b>-8,196</b>) · 3위 MTD 9,463(<b>+14,403</b>) · 하트 4/5 · 보석 777 · 826일</div>')

# 운세 문단
between('<p class="sub" style="margin-top:12px">🔮 <b>오늘의 운세</b>', '</p>',
        '<p class="sub" style="margin-top:12px">🔮 <b>오늘의 운세</b> · 98년생 호랑이띠 · 사수자리 — <b>무진(戊辰)일, 외부 변수 없이 내 계획대로 가는 날</b>. 호랑이띠 총운 <b>74~75점(길)</b>, 98년생은 비견이라 <b>"새로 벌이기보다 하던 것을 마무리"</b>가 좋고 비슷한 처지의 사람과 말이 잘 통해요. 분야별 <b>재물 94 · 직장·사업 85 · 애정 84 · 건강 76 · 학업 74</b>(재물 "미뤄둔 정산·환급을 오늘 확인" · 직장 "필요한 요청은 오늘"). 사수자리 <b>71~77점(길)</b> "손을 뻗으면 잡히는 날" · 금전 81 · 오후 83점. 행운: 색 <b>검정</b> · 숫자 <b>1</b> · 방향 <b>북쪽</b> · 시간 <b>21:30~23:30</b>(돼지띠 빨강·주황 · 남쪽 · 2·7) / 사수자리 짙은 파랑 · 6 · 북쪽. 조언은 할 일을 세 가지로 추려 순서대로 마무리, 남의 일에 끼어들기·옛일 들추기 피하기.</p>')

# 오늘의 핵심
between('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>', '</p>',
        '<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 09:42 확인 <b>토너먼트 2위 · 23,866 XP</b>(23,616 → <b>+250</b> = 09:02 정기 회차 스페인어 코스 무료 점프 테스트 5회 +50 × 5) · 1위와 <b>-8,196</b> · 3위와 <b>+14,403</b>예요. 1위 Margo Bog 32,062 · 3위 MTD 9,463 · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966예요. 목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 9시간</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> 보석은 <b>777개</b>(0 소모)예요. <b>826일 연속</b> · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · 스페인어 점수 <b>18</b>. 스페인어 코스 <b>섹션 2 유닛 22~26</b> 무료 점프 테스트를 통과해 <b>유닛 22~26 잠금 해제</b>(오답 7)예요. 다음 시작점은 <b>스페인어 섹션 2 유닛 27</b> 점프 링크예요.</p>')

# 체험단 문단
between('<p class="sub" style="margin-top:8px">🌸 <b>체험단</b>', '</p>',
        '<p class="sub" style="margin-top:8px">🌸 <b>체험단</b> · 카카오 <b>오늘(12-20) 발표 0건</b>(어제 12-19도 0건) · 다음은 <b>12-21(월) 11건</b> · 「신청한 체험단」 <b>215행</b>(응모 56 · 선정중 33 · 미당첨 126 · 당첨 0 · 통산 누적 238건) · 12-19 09:15 이후 <b>신규 접수 0건</b> · 모집중 <b>472건 스캔 → 후보 272건</b>(오늘 새로 열린 D-7 <b>36건</b> · 추천 <b>7종</b> 선택 대기 · 자동 신청 없음) · 네이버 MY <b>52건</b>(당첨 3 · 대기 8 · 미당첨 49 · 12-19 보고 기준, 09:00 회차 확인 예정)</p>')

# 오늘의 점검 문단
between('<p class="sub" style="margin-top:8px">☀️ <b>오늘의 점검</b>', '</p>',
        '<p class="sub" style="margin-top:8px">☀️ <b>오늘의 점검</b> · 카카오 「신청한 체험단」 <b>215행</b> 전수 확인(3페이지 100+100+15) — 12-19 09:15 220건에서 <b>1개월 지난 옛 신청 5건 이탈</b>, 신규 접수 0건 · 오늘(12-20) 발표 <b>0건</b> · 다음 발표 <b>12-21(월) 11건</b> → 12-22 21건 → 12-23 12건 → 12-24 13건 → 12-28 21건 → 12-29 7건 → 12-30 4건(대기 합계 89) · 네이버 MY는 <b>변동 없음</b>(당첨 3 · 대기 8 · 미당첨 49 · 오늘 발표 0건 · 09:00 회차 확인 예정) · 후보 272건 중 추천 <b>7종</b>(모두 D-7 · 전부 미신청)은 <b>선택만 남았어요</b></p>')

# 위버스·1372·정리 문단
between('<p class="sub" style="margin-top:8px">🧸 <b>위버스</b>', '</p>',
        '<p class="sub" style="margin-top:8px">🧸 <b>위버스</b> · 플러시 키링 4종 <b>OutOfStock 유지</b>(<b>08:50</b> 감시 정상·실패 0 · 10분 주기) · Face Plush Keyring 2종 OutOfStock 유지 · <b>SHINYU\'S BDAY FANTASY KIT 구매 가능 ₩39,000</b> · TWIMI <b>14종 중 3종</b> 판매(Key Chain · Pin Badge · Deco Charm Set) · 신유 주문 <b>58,000원 결제완료</b>(출고 2027-01-06~13)<br>⚖️ <b>1372·소비자원·KB</b> · 변동 없음 <span style="color:var(--muted)">(1372 조정 불성립 유지 · 소비자원 대기 10,272번·배정 전 · KB 1차 진행)</span><br>🧾 <b>오늘 정리된 것</b> · 카카오 체험단 215행 전수 대조(신규 접수 0 · 후보 272건 · 추천 7종) · 위버스샵 TWS 키링 4종 품절 유지·신유 키트 구매 가능·TWIMI 3/14 판매 · 듀오링고 <b>2위 추격</b>(23,866 XP · 826일) · 스페인어 코스 유닛 22~26 잠금 해제<br>⚠️ <b>남은 확인</b> · 12-21(월) 카카오 발표 11건 · 네이버 12-21 17시·23시 발표 · 소비자원 담당자 배정·KB 1차 진행 · 신유 상품 1월 배송 시 미개봉 보관</p>')

# kv 칩
rep('<span>토너먼트 2위 · 23,616 XP</span>', '<span>토너먼트 2위 · 23,866 XP</span>')

# ════════════════════════════════════════════════════════════
# 2) 오늘의 점검 요약
# ════════════════════════════════════════════════════════════
rep('<small>12.20 08:59 · 토너먼트 2위 23,616 XP · 826일 · 하트 4/5</small>',
    '<small>12.20 09:00 아침 점검 · 토너먼트 2위 23,866 XP · 826일 · 하트 4/5</small>')

# ── 1. 발표 결과 ─────────────────────────────
i = s.find('<h3><span class="n">1</span>발표 결과')
j = s.find('<h3><span class="n">2</span>신규 후보')
if i > 0 and j > i:
    SEC1 = '''<h3><span class="n">1</span>발표 결과<small>오늘 0건 · 다음 12-21 11건</small></h3>
            <div class="chk-box">
              <div class="bt">카카오 선물하기 · 「신청한 체험단」 <b>215행 전수 확인</b> (3페이지 100+100+15)</div>
              <div class="chk-num"><b>응모 56</b><b>선정중 33</b><b>미당첨 126</b><b>당첨 0</b></div>
              <p class="chk-li">신청 API 상태 집계: <b>APPLIED/IN_PROGRESS 56</b> · <b>APPLIED/SELECTION 33</b> · <b>LOSE/REVIEW_WRITING 77</b> · <b>LOSE/SHIPPING 12</b> · <b>LOSE/COMPLETED 37</b> · <b>WIN 0</b></p>
              <p class="chk-li"><b>오늘(12-20) 발표 예정 0건 · 어제(12-19) 발표 예정 0건</b> — 12-19~12-20 <code>announceAt</code>에 해당하는 신청 건 없음</p>
              <p class="chk-li">다음 발표 <b>12-21(월) 11건</b>(선정중 9 + 진행중 2) → 12-22 21건 → 12-23 12건 → 12-24 13건 → 12-28 21건 → 12-29 7건 → 12-30 4건 (대기 합계 <b>89</b>)</p>
              <p class="chk-li">215건 = 12-19 09:15 <b>220건에서 1개월 지난 옛 신청 5건 이탈</b> · 12-19 09:15 이후 <b>신규 접수 0건</b> (진행중 63→56 · 선정중 26→33: 선정 단계로 7건 이동) · 통산 누적 <b>238건 · 당첨 0</b></p>
              <p class="chk-li">12-19 09:12~09:13 접수 3건(리필드 스칼프 클렌저 · 바이오던스 5종 겔마스크 · 리필드 부스터 토닉+이펙터) 모두 응모 진행중 · 발표 12-28 · 공개 위시 이번 회차 변경 없음(12-19 20건 그대로) — 자동 신청 0 · 위시 변경 0</p>
              <p class="chk-li"><span class="mu">로그인 간편로그인 클릭 한 번으로 통과 · 캡차 없음 · UA Chrome/156 Linux 확인 · 카카오는 발표일 23:59 이후(또는 당일 낮~저녁)에 결과 반영</span></p>
            </div>
            <div class="chk-box">
              <div class="bt">네이버 MY 무료체험 · 52건 전수 <span style="font-weight:700">(직전 확인 12-19 @루나 18:55 보고 기준)</span></div>
              <p class="chk-li"><b>당첨 3</b> — 이스프렌 매직언더암솔루션 · 닥터시드 페퍼민트&amp;레몬 스크럽 샴푸 · 메종 드 위미에르 캐비어 PDRN (경품 신청 완료)</p>
              <p class="chk-li"><b>발표 대기 8</b> — 리쥬란 블레미쉬·하이드로 카밍·쥬스투클렌즈(12-21 17시) · 로이어 클렌징폼(12-21 23시) · 하이드로겔 마스크 3종(12-22 10시) · 힌스 립밤(12-22 11시) · 닥터지 시카(12-22 17시) · 산다화 로션(12-23 12시)</p>
              <p class="chk-li">미당첨 <b>49</b> · 오늘(12-20) 발표 예정 0건 · 모집 중 11건(신규 0건) · 무신사는 <b>발표일 도래 없음</b>(신규 탐색 제외) · 오늘 09:00 회차에서 @루나 확인 예정</p>
              <p class="chk-li"><span class="mu">MY 당첨 3건 리뷰 조건과 메종 드 위미에르 이벤트 댓글 링크는 이전 회차 그대로 (이벤트 페이지 노출 종료)</span></p>
            </div>
          </div>

                                        <div class="chk-sec">
            '''
    s = s[:i] + SEC1 + s[j:]
else:
    miss.append('SEC1 range')

# ── 2. 신규 후보 ─────────────────────────────
i = s.find('<h3><span class="n">2</span>신규 후보')
j = s.find('<h3><span class="n">3</span>위버스 TWS')
if i > 0 and j > i:
    REC = [
        (265, '먼슬리121 [단독/선물포장] 영피치 오 드 퍼퓸 30ML (+쁘띠 모자&amp;목도리 증정)', '48,600원', '6/323', '경쟁률 53.8 · 옵션 1개 Merry &amp; Bright · 발표 12-30', '12-27'),
        (271, '입소문뷰티템 [하트괄사&amp;쇼핑백증정] 헤이글로우 핑크 에너지 피치캄 배리어 바디로션 450ml', '22,400원', '5/317', '경쟁률 63.4 · 옵션 없음 · 발표 12-30', '12-27'),
        (267, '바쏠 "신혼부부/집들이 선물 추천" 하트 머그컵&amp;미니 플레이트 세트 (2 Colors)', '16,900원', '5/269', '경쟁률 53.8 · 열린 옵션 1개 하트 머그컵 세트(핑크) · 발표 12-30', '12-27'),
        (247, '센슬 퀵 틴트 (6 colors)', '19,000원', '10/213', '경쟁률 21.3 · 열린 옵션 1개 블라인드 터치 모브 아워 · 발표 12-30', '12-27'),
        (240, '엘로리아 [카카오 단독 | 2만원 기프트 바우처 증정] 2ml*5 디스커버리 세트 7종 택1 (시즌 한정 쇼핑백 포함)', '40,000원', '35/258', '경쟁률 7.4 · 옵션 7개(어바웃 러브·베스트 셀러·플로럴·우디·프레쉬·웜·구어망드) → 사진 보고 선택 · 발표 12-28', '12-27'),
        (259, '티아니모 잠 못 이루는 밤을 위한 블렌딩 티 박스 세트 (23티백)', '39,800원', '5/229', '경쟁률 45.8 · 옵션 없음 · 발표 12-28', '12-27'),
        (237, '라임유 퓨어 니치 고체향수 7종', '32,000원', '95/285', '경쟁률 3.0 · 옵션 7개(CH24 플로럴·CH24 시트러스·마일드 코튼·시트러스 마린·로즈 머스크·로맨틱 우디·아로마틱 시트러스) → 사진 보고 선택 · 발표 12-30', '12-27'),
    ]
    rows = []
    for n, (no, nm, price, cnt, ex, when) in enumerate(REC, 1):
        rows.append('''              <div class="chk-row nw">
                <span class="no">%d</span>
                <span class="nm">%s<span class="tg">전체 %d번</span><span class="ex">%s</span></span>
                <span class="rt"><b>%s</b><small>%s</small></span>
              </div>''' % (n, nm, no, ex, price, cnt))
    SEC2 = '''<h3><span class="n">2</span>신규 후보<small>카카오 272건</small></h3>
            <p class="chk-li">전체 캠페인 API <b>472건</b> 전수 조회 → 판매중지·품절 <b>9</b> · 49,990원 초과 <b>72</b> · 남성용 <b>21</b> · 출산·유아·키즈 <b>37</b> · 반려동물 <b>5</b> · 골프 <b>1</b> · 기신청 <b>55</b>(신청 API 215건 ID 전수 대조) 제외 = <b>후보 272건</b></p>
            <div class="chk-dd">
              <span class="hot"><i>D-0</i>38</span>
              <span><i>D-1</i>32</span>
              <span><i>D-2</i>30</span>
              <span><i>D-3</i>34</span>
              <span><i>D-4</i>24</span>
              <span><i>D-5</i>39</span>
              <span><i>D-6</i>39</span>
              <span class="new"><i>D-7</i>36</span>
            </div>
            <div class="chk-lab">추천 7종 (모두 오늘 새로 열린 D-7 · 12-27 23:59 마감 · 전부 미신청 · 선택 대기 · 자동 신청 없음)</div>
            <div class="chk-rows">
%s
            </div>
            <p class="chk-li" style="margin-top:6px"><span class="mu">사진 35장 — downloads/trials/2026-12-20/ · 옵션 2개 이상은 5번 엘로리아(7개) · 7번 라임유(7개) → 사진 보고 선택 · 전 상품 49,990원 이하 → 제세공과금 없음 · 리뷰 조건: 카카오 선물 후기만 사진/동영상 5장 이상 + 200자 이상</span></p>
            <p class="chk-li"><span class="mu">참고 후보(추천 제외, 경쟁률 높음): 리필드 속눈썹 세럼 10ml(전체 209번 · D-6 · 28,900원 · 10/4,379=438배 · 옵션 없음 · 발표 12-28) · 누아네임 듀얼지퍼 파우치 7종 택1(전체 176번 · D-5 · 24,900원 · 10/6,376=638배 · 열린 옵션 2개 &lt;1번&gt; 카밀티룸 &lt;3번&gt; 엠마블루 · 발표 12-31) — 원하시면 접수 가능</span></p>
          </div>

          <div class="chk-sec">
            ''' % '\n'.join(rows)
    s = s[:i] + SEC2 + s[j:]
else:
    miss.append('SEC2 range')

# ── 3. 위버스 TWS ────────────────────────────
i = s.find('<h3><span class="n">3</span>위버스 TWS')
j = s.find('<h3><span class="n">4</span>듀오링고')
if i > 0 and j > i:
    SEC3 = '''<h3><span class="n">3</span>위버스 TWS<small>08:50 · 품절 유지</small></h3>
            <p class="chk-li">TWIMI <b>14종</b> — 구매 가능 <b>3</b> / 품절 <b>11</b> <span class="mu">(12-20 08:40~08:45 확인 · KR 기준)</span></p>
            <div class="chk-ok">
              <span>Key Chain 23,000</span>
              <span>Pin Badge 11,000</span>
              <span>Deco Charm Set 22,000</span>
            </div>
            <p class="chk-li" style="margin-top:7px"><span class="mu">품절 11종 — Plush Keyring 28,000 · Face Cushion 38,000 · Face Plush Keyring 25,000 · Acrylic Keyring 11,000 · String Pouch 29,000 · Photocard Holder 24,000 · Strap 25,000 · Magnet 18,000 · Sticker Set 12,000 · Lucky Draw(Can Badge) 5,000 · Lucky Draw(Acrylic Clip) 11,000</span></p>
            <div class="chk-box">
              <p class="chk-li">TWS Plush Keyring 4종 <span class="mu">(sales/69187)</span> — <b>OutOfStock 유지</b>(예약판매 표기 · 배송 2027.02.10~17 · ₩28,000) · 10분 감시 정상 <span class="mu">(12-20 08:50 확인 · 다음 09:00 · check_fail_count 0 · last_matched=false)</span></p>
              <p class="chk-li">Face Plush Keyring 2종 <span class="mu">(69097 · 68436)</span> — <b>OutOfStock 유지</b> · ₩25,000</p>
              <p class="chk-li"><b>SHINYU\'S BDAY FANTASY KIT</b> <span class="mu">(71158)</span> — <b>InStock · 구매 가능</b> · ₩39,000 (VAT 포함 · JSON-LD 공급가 35,455원)</p>
              <p class="chk-li">신유 생일 모바일 주문 — <b>결제완료 · 2개 · 58,000원</b> · 출고 <b>2027-01-06~13</b> · 재팬 주문 ¥4,600(2027-01-15~29) 변동 없음</p>
              <p class="chk-li">1372 <b>처리완료</b>(12-03 15:06 \'조정 불성립\') · 한국소비자원 <b>등록대기중 · 대기순번 10,272</b> · 담당자 배정 전 · KB국민카드 <b>해외이의제기 1차 진행 중</b> — 변동 없음</p>
              <p class="chk-li">KB국민카드 해외이의제기 — 1차 진행 중 · <b>2027-01-15경 도착 시 개봉 금지·보관</b></p>
            </div>
          </div>

          <div class="chk-sec">
            '''
    s = s[:i] + SEC3 + s[j:]
else:
    miss.append('SEC3 range')

# ── 4. 듀오링고 ──────────────────────────────
rep('<h3><span class="n">4</span>듀오링고<small>08:59 확인 · 23,616 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>09:42 확인 · 23,866 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>23,616 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>23,866 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 32,062(<b>-8,446</b>) · 3위 MTD 9,463(<b>+14,153</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 32,062(<b>-8,196</b>) · 3위 MTD 9,463(<b>+14,403</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966</p>')

new_round_09 = ('<p class="chk-li"><span class="mu">09:02 정기 회차(09:03~09:38 학습 · 09:42 리더보드 확인): 스페인어 코스 무료 점프 테스트 '
                '<b>5회 통과</b>(보석 0 · +50 × 5 = +250 XP) — '
                '<b>섹션 2 유닛 22 「식단에 대해 논의하기」</b>(<code>/lesson/unit/32/test</code> · 오답 2) → <b>유닛 22 잠금 해제</b> '
                '<b>유닛 23</b>(<code>/lesson/unit/33/test</code> · 오답 0) → <b>유닛 23 잠금 해제</b> '
                '<b>유닛 24</b>(<code>/lesson/unit/34/test</code> · 오답 0) → <b>유닛 24 잠금 해제</b> '
                '<b>유닛 25</b>(<code>/lesson/unit/35/test</code> · 오답 3) → <b>유닛 25 잠금 해제</b> '
                '<b>유닛 26</b>(<code>/lesson/unit/36/test</code> · 오답 2) → <b>유닛 26 잠금 해제</b>. '
                '오답 7: 유닛 22 \'estudian\'→\'caminan\' · \'¡Sus poemas son increíbles!\'→\'Su poema es increíblemente bueno\' / '
                '유닛 25 \'손과 얼굴\'→\'항상 손과 얼굴 양치하다\' · \'diente\'→\'este\' · \'¿A qué hora entrenas los sábados?\'→\'¿A qué hora haces ejercicio el sábado?\' / '
                '유닛 26 \'Nunca\'→\'Normalmente\' · \'Regresa los lunes.\'→\'Él vuelve el lunes\'. '
                '<code>/shop</code>·<code>/quests</code> 확인 결과 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b> · Super 팝업 없음 · '
                '일본어 코스(섹션 8 유닛 200) 복귀 · 46초 대기 후 09:42 리더보드 확인 · <b>토너먼트 2위 23,866 XP</b>(23,616 → <b>+250</b>) · '
                '1위 Margo Bog 32,062(<b>-8,196</b>, 08:23 32,062에서 변동 없음) · 3위 MTD 9,463(<b>+14,403</b>) · '
                '4위 Lena Filyanova 7,352 · 5위 shizuka 3,966 · 6위 Kei 2,728 · 7위 けっけ 2,080 · 8위 조성호 1,938 · 9위 Yıldız 1,683 · '
                '10위 sumaiya mahdia 905 · 보석 <b>777</b>(0 소모) · <b>826일 연속</b> · 하트 <b>4/5</b> · 영어 점수 128 · 스페인어 점수 <b>18</b> · '
                '마감까지 <b>9시간</b> · 다음은 <b>스페인어 섹션 2 유닛 27</b></span></p>\n            ')
anchor_0830 = '<p class="chk-li"><span class="mu">08:30 정기 회차('
if anchor_0830 in s:
    s = s.replace(anchor_0830, new_round_09 + anchor_0830, 1)
else:
    miss.append('08:30 회차 줄 앵커')

# 점검 요약 하단 현재 상태 줄
m = re.search(r'<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>\(결제 0\).*?노드</p>', s, flags=re.S)
if m:
    s = s[:m.start()] + ('<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · 스페인어 점수 <b>18</b> · 마감 <b>12-20 19:00</b>(9시간 남음 · 상위 10위 준결승) · '
                         '<b>다음은 스페인어 섹션 2 유닛 27</b> 점프 링크(섹션 2 유닛 1~26 잠금 해제) · 체스는 섹션 1~7뿐(섹션 8 없음 · 유닛 48까지), 영어는 <b>유닛 180 스토리</b> 노드</p>') + s[m.end():]
else:
    miss.append('하단 현재 상태 줄')

# chk-foot
rep('<p class="chk-foot">19:00 갱신 기준 · 자동 신청 없음 · 주문번호 등 개인정보는 빼고 정리했어요. 전체 후보 274건 목록은 <span class="mono">downloads/trials_2026-12-19_0900_카카오_전체.md</span>에 있어요.</p>',
    '<p class="chk-foot">09:00 아침 점검 + 09:42 듀오링고 회차 갱신 기준 · 자동 신청 없음 · 주문번호 등 개인정보는 빼고 정리했어요. 전체 후보 272건 목록은 <span class="mono">downloads/trials_2026-12-20_0900_카카오_전체.md</span>에 있어요.</p>')

# ════════════════════════════════════════════════════════════
# 3) 체험단 탭
# ════════════════════════════════════════════════════════════
rep('<h2>체험단 누적 <b>238건</b><br>모집중 후보 <b>274건</b><span style="font-size:13px;color:var(--muted)"> (12-19 09:20 갱신)</span></h2>',
    '<h2>체험단 누적 <b>238건</b><br>모집중 후보 <b>272건</b><span style="font-size:13px;color:var(--muted)"> (12-20 09:00 스캔)</span></h2>')
rep('<span class="chip a"><i></i>카카오 후보 274 · 새로 42</span>',
    '<span class="chip a"><i></i>카카오 후보 272 · 새로 36</span>')
rep('''<span class="pv">220<small>건</small></span>
          <span class="pm">오늘 신규 3 · 1개월 220행<br>오늘 발표 0건 · 다음 12-21</span>''',
    '''<span class="pv">215<small>건</small></span>
          <span class="pm">오늘 신규 0 · 1개월 215행<br>오늘 발표 0건 · 다음 12-21</span>''')

rep('<div class="eyebrow" style="color:#B37E7A">오늘 발표 · 12-19</div>\n            <div class="head-note" style="color:#B37E7A">19:00 기준</div>',
    '<div class="eyebrow" style="color:#B37E7A">오늘 발표 · 12-20</div>\n            <div class="head-note" style="color:#B37E7A">09:00 기준</div>')
rep('<p class="big">오늘 발표 0건 · <b>어제 7건 전원 미당첨</b></p>',
    '<p class="big">오늘 발표 0건 · <b>어제(12-19)도 0건</b></p>')
if s.find('<p class="sub"><b>어제(12-18) 발표 7건</b>') > 0:
    between('<p class="sub"><b>어제(12-18) 발표 7건</b>', '</p>',
            '<p class="sub"><b>오늘(12-20)</b>은 발표 예정 <b>0건</b>, 어제(12-19)도 0건이었어요. 다음 발표는 <b>12-21(월) 11건</b>이에요. · 「신청한 체험단」 <b>215행</b>(응모 56 · 선정중 33 · 미당첨 126 · <b>당첨 0</b> · 12-19 09:15 이후 신규 접수 0) · 네이버 MY <b>52건</b> 변동 없음(당첨 3 · 대기 8 · 미당첨 49 · 09:00 회차 확인 예정) · 카카오 후보 <b>272건</b> · 새로 열린 D-7 <b>36건</b> · 추천 <b>7종</b> 선택 대기</p>')
else:
    miss.append('오늘 발표 sub 문단')

rep('''<span>카카오 누적 238건 · 신청 내역 220행 · 응모 63 · 선정중 26</span>
            <span>네이버 52건 · 당첨 3 · 대기 8 · 미당첨 49</span>''',
    '''<span>카카오 누적 238건 · 신청 내역 215행 · 응모 56 · 선정중 33</span>
            <span>네이버 52건 · 당첨 3 · 대기 8 · 미당첨 49</span>''')

rep('<div class="head-note">누적 238건 · 오늘 신규 3</div>', '<div class="head-note">누적 238건 · 오늘 신규 0</div>')
rep('<p class="crit">49,990원 이하 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 <b>238건</b> · 신청 내역 <b>220행</b> · 모집중 후보 <b>274건</b> · 오늘 <b>신규 3건</b><br><b>오늘(12-19) 발표 0건</b>(어제 7건 전원 미당첨) · 응모 <b>63</b> · 선정중 <b>26</b> · 미당첨 <b>131</b> · <b>당첨 0</b></p>',
    '<p class="crit">49,990원 이하 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 <b>238건</b> · 신청 내역 <b>215행</b> · 모집중 후보 <b>272건</b> · 오늘 <b>신규 0건</b><br><b>오늘(12-20) 발표 0건</b>(어제도 0건) · 응모 <b>56</b> · 선정중 <b>33</b> · 미당첨 <b>126</b> · <b>당첨 0</b></p>')
rep('''<div><b>238</b><span>누적 신청</span></div>
            <div><b>131</b><span>미당첨</span></div>''',
    '''<div><b>238</b><span>누적 신청</span></div>
            <div><b>126</b><span>미당첨</span></div>''')

# 오늘 추천 6종 → 7종
i = s.find('<div class="eyebrow">오늘 추천 · 6종</div>')
j = s.find('<div class="head-note">후보 274건 · 4·5번 접수 완료</div>')
if i > 0 and j > i:
    s = s[:i] + '<div class="eyebrow">오늘 추천 · 7종</div>' + s[j:]
else:
    miss.append('오늘 추천 머리')
rep('<div class="head-note">후보 274건 · 4·5번 접수 완료</div>',
    '<div class="head-note">후보 272건 · 전부 미신청</div>')

# 추천 rows 블록 교체 (오늘 추천 card 안의 <div class="rows"> ... </div>)
i = s.find('<div class="head-note">후보 272건 · 전부 미신청</div>')
if i > 0:
    r0 = s.find('<div class="rows">', i)
    r1 = s.find('</div>\n          <p class="note">', r0)
    if r0 > 0 and r1 > 0:
        rows_html = ['          <div class="rows">']
        dots = ['g', 'g', 'g', 'a', 'g', 'g', 'a']
        for n, (name, price, moap, rate, when) in enumerate([
            ('먼슬리121 [단독/선물포장] 영피치 오 드 퍼퓸 30ML (+쁘띠 모자&amp;목도리 증정)', '48,600원', '6명 모집(323 신청', '53.8', '12-27'),
            ('입소문뷰티템 [하트괄사&amp;쇼핑백증정] 헤이글로우 핑크 에너지 피치캄 배리어 바디로션 450ml', '22,400원', '5명 모집(317 신청', '63.4', '12-27'),
            ('바쏠 "신혼부부/집들이 선물 추천" 하트 머그컵&amp;미니 플레이트 세트 (2 Colors)', '16,900원', '5명 모집(269 신청', '53.8', '12-27'),
            ('센슬 퀵 틴트 (6 colors)', '19,000원', '10명 모집(213 신청', '21.3', '12-27'),
            ('엘로리아 [카카오 단독 | 2만원 기프트 바우처 증정] 2ml*5 디스커버리 세트 7종 택1 (시즌 한정 쇼핑백 포함)', '40,000원', '35명 모집(258 신청', '7.4', '12-27'),
            ('티아니모 잠 못 이루는 밤을 위한 블렌딩 티 박스 세트 (23티백)', '39,800원', '5명 모집(229 신청', '45.8', '12-27'),
            ('라임유 퓨어 니치 고체향수 7종', '32,000원', '95명 모집(285 신청', '3.0', '12-27'),
        ], 1):
            rows_html.append('''            <div class="row">
              <i class="dot %s"></i>
              <div class="body">
                <div class="t">%d %s</div>
                <div class="s">%s · %s · <b>경쟁률 %s</b>) · <b>12-27 마감</b></div>
              </div>
              <div class="when">12-27</div>
            </div>''' % (dots[n - 1], n, name, price, moap, rate))
        rows_html.append('          ')
        s = s[:r0] + '\n'.join(rows_html) + s[r1:]
    else:
        miss.append('오늘 추천 rows 범위')

# 추천 아래 note
if s.find('<p class="note">전체 캠페인 API <b>472건 전수</b>에서 판매중지·품절') > 0:
    between('<p class="note">전체 캠페인 API <b>472건 전수</b>에서 판매중지·품절', '</p>',
            '<p class="note">전체 캠페인 API <b>472건 전수</b>에서 판매중지·품절 9 · 49,990원 초과 72 · 남성용 21 · 출산·유아·키즈 37 · 반려동물 5 · 골프 1 · 기신청 55건을 빼고 후보 <b>272건</b>이에요. <b>오늘 마감 38건</b>이고, 오늘 새로 모집이 열린 캠페인이 <b>36건</b>(모두 12-27 23:59 마감)이에요.<br>추천 7종은 <b>전부 미신청</b>이에요 · 신청할 번호만 알려 주세요. 옵션이 2개 이상인 상품(5번 엘로리아 7개 · 7번 라임유 7개)은 실제 사진을 보고 골라 주세요. 사진은 <span class="mono">downloads/trials/2026-12-20/</span>, 전체 목록은 <span class="mono">downloads/trials_2026-12-20_0900_카카오_전체.md</span>에 있어요.</p>')
else:
    miss.append('추천 note')

# 최근 접수 완료 카드 주석(최근 접수 12-19 그대로) -> 소제목만 오늘 기준으로 살짝
rep('<div class="eyebrow">최근 접수 완료 · 12-19 묶음 3건 + 12-16 묶음 14건</div>',
    '<div class="eyebrow">최근 접수 완료 · 12-19 묶음 3건 + 12-16 묶음 14건</div>')

# 타임라인에 12-20 추가
anchor_tl = '''            <div class="tl-item on">
              <div class="d">12-19</div><div class="line"></div>
              <div class="c">카카오 <b>3건 접수</b> (통산 238건)<span>4번 리필드 스칼프 클렌저 · 5번 바이오던스 [에디션5종] 겔마스크 5종 버라이어티팩 · 추가 245번 리필드 부스터 토닉 + 이펙터 — 친구 공개 위시 → 신청 완료 · 전부 응모 진행중 · 12-28 당첨자 발표</span></div>
            </div>'''
new_tl = anchor_tl + '''
            <div class="tl-item on">
              <div class="d">12-20</div><div class="line"></div>
              <div class="c">오늘 발표 <b>0건</b><span>「신청한 체험단」 215행 · 응모 56 · 선정중 33 · 미당첨 126 · 당첨 0 · 다음 발표 12-21 11건 · 후보 272건 · 추천 7종</span></div>
            </div>'''
rep(anchor_tl, new_tl)

# 네이버 탭 note
rep('당첨 3 · 대기 8 · 미당첨 49로 정리됐어요(12-18~19 변동 없음 · 오늘 발표 0건).<br><b>아베아 워터 글로우 리치 크림(12-17 발표)은 미당첨 확정</b> · <b>메종 드 위미에르</b> 이벤트 페이지는 노출 종료라 댓글 링크 확인·등록 불가.</p>',
    '당첨 3 · 대기 8 · 미당첨 49로 정리됐어요(12-19 @루나 보고 기준 변동 없음 · 오늘 발표 0건 · 모집 중 11건).<br><b>아베아 워터 글로우 리치 크림(12-17 발표)은 미당첨 확정</b> · <b>메종 드 위미에르</b> 이벤트 페이지는 노출 종료라 댓글 링크 확인·등록 불가.</p>')

# 오피스 맵 룸 설명
rep('<span class="name">체험단</span>\n              <span class="desc">카카오 후보 274 · 오늘 3건 접수 · 발표 없음</span>',
    '<span class="name">체험단</span>\n              <span class="desc">카카오 후보 272 · 추천 7종 · 오늘 발표 없음</span>')
rep('<span class="desc">826일 연속 · 토너먼트 2위 23,616 XP · 1위와 -8,446</span>',
    '<span class="desc">826일 연속 · 토너먼트 2위 23,866 XP · 1위와 -8,196</span>')
rep('<span class="desc">플러시 키링 품절 · TWIMI 4/14 구매가능</span>',
    '<span class="desc">플러시 키링 품절 · TWIMI 3/14 · 신유 키트 구매 가능</span>')

# ════════════════════════════════════════════════════════════
# 4) 듀오링고 탭
# ════════════════════════════════════════════════════════════
rep('<div class="cap">연속 스트릭 · 12-20 08:59 확인</div>',
    '<div class="cap">연속 스트릭 · 12-20 09:42 확인</div>')
rep('<div class="head-note">2위 · 23,616 XP 🦉</div>', '<div class="head-note">2위 · 23,866 XP 🦉</div>')
rep('현재 <b>2위 23,616 XP</b>(1위 Margo Bog 32,062와 <b>-8,446</b>, 3위 MTD 9,463와 <b>+14,153</b>)',
    '현재 <b>2위 23,866 XP</b>(1위 Margo Bog 32,062와 <b>-8,196</b>, 3위 MTD 9,463와 <b>+14,403</b>)')
rep('''              <div class="bar"><i style="width:74%"></i></div>
            </div>
            <div class="xp">23,616<small>XP</small></div>''',
    '''              <div class="bar"><i style="width:75%"></i></div>
            </div>
            <div class="xp">23,866<small>XP</small></div>''')

# 새 회차 상세 노트 (08:30 노트 앞)
detail = ('        <p class="note">🆕 <b>12-20 09:02 정기 회차</b>(09:03~09:38 학습 · 09:42 리더보드 확인) — 일요일 오전 9시 02분 정기 회차예요. '
          '지난 08:30 회차에 스페인어 섹션 2 유닛 17~21을 통과했으므로 이어서 <b>섹션 2 유닛 22부터 무료 점프 테스트</b>를 5회 진행했어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>(Super 팝업 없음). '
          '① <b>섹션 2 유닛 22 「식단에 대해 논의하기」 점프 테스트</b>(<code>/lesson/unit/32/test</code> · 오답 2: 「caminan」→정답 「estudian」 · 「Su poema es increíblemente bueno」→정답 「¡Sus poemas son increíbles!」) → <b>유닛 22 잠금 해제</b>(+50 XP) '
          '② <b>유닛 23 점프 테스트</b>(<code>/lesson/unit/33/test</code> · 오답 0) → <b>유닛 23 잠금 해제</b> '
          '③ <b>유닛 24 점프 테스트</b>(<code>/lesson/unit/34/test</code> · 오답 0) → <b>유닛 24 잠금 해제</b> '
          '④ <b>유닛 25 점프 테스트</b>(<code>/lesson/unit/35/test</code> · 오답 3: 「las manos y la cara」→정답 「손과 얼굴」 · 「이」→정답 「diente」 · 「¿A qué hora entrenas los sábados?」→「¿A qué hora haces ejercicio el sábado?」) → <b>유닛 25 잠금 해제</b> '
          '⑤ <b>유닛 26 점프 테스트</b>(<code>/lesson/unit/36/test</code> · 오답 2: 「Normalmente」→정답 「Nunca」 · 「Regresa los lunes.」→「Él vuelve el lunes」) → <b>유닛 26 잠금 해제</b>. '
          '다섯 테스트 모두 마지막 문제 뒤 「계속하기」 스피너가 멈춰 <code>/learn</code>으로 다시 들어가 잠금 해제를 확인했어요. '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 46초 이상 대기한 뒤 09:42 리더보드 확인 결과 <b>2위 23,866 XP</b>(23,616 → <b>+250</b> = 점프 5회 × +50) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 32,062(<b>-8,196</b> · 08:23 32,062에서 변동 없음) · 3위 <b>MTD</b> 9,463(<b>+14,403</b>) · '
          '4위 <b>Lena Filyanova</b> 7,352 · 5위 <b>shizuka</b> 3,966 · 6위 <b>Kei</b> 2,728 · 7위 けっけ 2,080 · 8위 조성호 1,938 · 9위 <b>Yıldız</b> 1,683 · '
          '10위 <b>sumaiya mahdia</b> 905 · 11위 <b>Jenny He</b> 851 · 12위 <b>Sneha Dey</b> 397 · 13위 naorion 282 · 14위 Janice 280 · 15위 cuevas 222 '
          '(마감 12-20 19:00 · 리더보드 표시 <b>9시간</b> 남음 · 상위 10위 준결승). '
          '<b>826일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · 스페인어 점수 <b>18</b>. '
          '다음 시작점은 <b>스페인어 섹션 2 유닛 27</b> 점프 링크(섹션 2 유닛 1~26 잠금 해제) · '
          '일본어는 섹션 8 유닛 200, 영어는 유닛 180 스토리 노드, 체스는 섹션 7 유닛 48. '
          '리더보드 <code>downloads/duolingo/2026-12-20/리더보드_0902.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-20 08:30 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-20 08:30 정기 회차</b>')

# 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 23,616 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 23,866 XP</div>')

# 하단 요약
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 777개 · 토너먼트 2위 23,616 XP · 826일 · 12-20 08:59 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 777개 · 토너먼트 2위 23,866 XP · 826일 · 12-20 09:42 기준</p>')

# ════════════════════════════════════════════════════════════
# 5) 우편함 말풍선·셋톡 요약·올빼미 대사·루비 대사
# ════════════════════════════════════════════════════════════
rep('<span class="t">🦉 토너먼트 2위 · 23,616 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 23,866 XP!</span>')
rep('<span class="desc">826일 연속 · 토너먼트 2위 23,616 XP · 1위와 -8,446</span>',
    '<span class="desc">826일 연속 · 토너먼트 2위 23,866 XP · 1위와 -8,196</span>')

# 셋톡 최신 줄
sektok_new = ('            <li><b>@꿍이</b> — <b>12-20 09:42 확인 토너먼트 2위 23,866 XP</b>'
              '(09:02 정기 회차 스페인어 코스 무료 점프 테스트 5회 통과 +250 XP — 섹션 2 유닛 22~26 잠금 해제) · '
              '1위 Margo Bog 32,062(<b>-8,196</b>) · 3위 MTD 9,463(<b>+14,403</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>4/5</b> · <b>826일</b> · '
              '다음은 스페인어 섹션 2 유닛 27</li>\n'
              '            <li><b>@꿍이</b> — <b>12-20 09:00 아침 점검</b>: 카카오 「신청한 체험단」 <b>215행</b>(응모 56 · 선정중 33 · 미당첨 126 · 당첨 0) · '
              '오늘 발표 0건 · 다음 12-21 11건 · 카카오 후보 <b>272건</b> · 추천 <b>7종</b> · 통산 누적 238건 · 네이버 변동 없음(당첨 3 · 대기 8 · 미당첨 49) · '
              '위버스 TWS 키링 4종 품절 유지 · 신유 키트 구매 가능 · TWIMI 3/14</li>\n')
old_sektok = '            <li><b>@꿍이</b> — <b>12-20 08:59 확인 토너먼트 2위 23,616 XP</b>'
if old_sektok in s:
    s = s.replace(old_sektok, sektok_new + old_sektok, 1)
else:
    miss.append('셋톡 08:59 줄')
rep('<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span><small>2026-12-19 19:00 기준 · @꿍이 최신</small></div>',
    '<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span><small>2026-12-20 09:42 기준 · @꿍이 최신</small></div>')

# 올빼미·루비 대사
rep("'토너먼트 2위 23,616 XP · 1위와 8,446 차 🦉'", "'토너먼트 2위 23,866 XP · 1위와 8,196 차 🦉'")
rep("'카카오 후보 274건 중 오늘 마감이 34건이에요'", "'카카오 후보 272건 중 오늘 마감이 38건이에요'")
rep("'오늘 새로 열린 42건 중 취향 6종 골랐어요 🌸'", "'오늘 새로 열린 36건 중 취향 7종 골랐어요 🌸'")
rep("'오늘 카카오 24건 신청 · 23:59 마감 대기 있어요'", "'오늘 카카오 신규 접수 0건 · 추천 7종 선택 대기 중이에요'")

# ════════════════════════════════════════════════════════════
# 6) 위버스 탭
# ════════════════════════════════════════════════════════════
rep('<div class="head-note">12.19 09:00 확인</div>', '<div class="head-note">12.20 08:50 확인</div>')
rep('''<div class="v">4<small>/ 14종</small></div>
            <div class="m">캔뱃지 · 키체인 · 핀뱃지<br>데코참세트 구매 가능 · 10종 품절</div>''',
    '''<div class="v">3<small>/ 14종</small></div>
            <div class="m">키체인 · 핀뱃지 · 데코참세트 구매 가능<br>11종 품절 · 신유 생일 키트(71158) 구매 가능 ₩39,000</div>''')
rep('10분 감시 정상(실패 0 · 마지막 확인 12-18 08:30) · 재입고 없이 <b>4종 전 옵션 품절 유지</b>',
    '10분 감시 정상(실패 0 · 마지막 확인 12-20 08:50 · 다음 09:00) · 재입고 없이 <b>4종 전 옵션 품절 유지</b>')

# ════════════════════════════════════════════════════════════
# 7) STATUS_VER
# ════════════════════════════════════════════════════════════
rep("var STATUS_VER = '20261220_0859';", "var STATUS_VER = '20261220_0942';")

io.open(P, 'w', encoding='utf-8').write(s)
print('changed:', orig != s, len(orig), '->', len(s))
print('MISS:', len(miss))
for m in miss:
    print('  ', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('23,866:', s.count('23,866'), '| 23,616:', s.count('23,616'))
print('-8,196:', s.count('-8,196'), '| +14,403:', s.count('+14,403'), '| -8,446:', s.count('-8,446'), '| +14,153:', s.count('+14,153'))
print('272건:', s.count('272건'), '| 274건:', s.count('274건'), '| 215행:', s.count('215행'), '| 220행:', s.count('220행'))
print('추천 7종:', s.count('추천 7종'), '| 12-21 11건:', s.count('12-21 11건'))
print('리더보드_0902:', s.count('리더보드_0902'), '| 스페인어 점수 <b>18</b>:', s.count('스페인어 점수 <b>18</b>'))
print('09:42:', s.count('09:42'), '| 09:00 아침 점검:', s.count('09:00 아침 점검'))
