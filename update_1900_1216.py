#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-16 19:00 저녁 브리핑 사전 (듀오링고 18:32 · 카카오 12-16 발표 결과 · 셋톡 #681~#690)
import io

P = 'index.html'
s = io.open(P, encoding='utf-8').read()
orig = s
miss = []


def rep(old, new, count=1):
    global s
    if s.count(old) < count:
        miss.append(old[:90])
        return False
    s = s.replace(old, new, count)
    return True


# 1) 헤더·버전
rep('<div class="snap"><i></i>SNAPSHOT · 12.16 09:00</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.16 19:00</div>')
rep("var STATUS_VER = '20261216_1832';", "var STATUS_VER = '20261216_1900';")
rep('<span>5개 방 · 12.16 09:00 기준</span>', '<span>5개 방 · 12.16 19:00 기준</span>')
s = s.replace('2026.12.16 09:00 기준', '2026.12.16 19:00 기준')

# 2) 히어로 칩
rep('<span class="chip a"><i></i>오늘 발표 16건 · 선정중</span>',
    '<span class="chip a"><i></i>오늘 16건 미당첨 · 내일 6건</span>')
rep('<div class="head-note">09:00 기준</div>', '<div class="head-note">19:00 기준</div>')

# 3) 오늘의 체험단 요약 줄
rep('<p class="sub" style="margin-top:8px">🌸 <b>체험단</b> · 카카오 「신청한 체험단」 <b>178행</b>(응모 39 · 선정중 23 · 미당첨 116 · 당첨 0) · 모집중 후보 <b>313건</b> · 추천 <b>15종</b> 선택 대기(자동 신청 없음) · <b>오늘 발표 16건 전원 「당첨자 선정중」</b>(오늘 밤 23:59 이후 확인) · 네이버 MY <b>52건</b>(당첨 3 · 대기 9 · 미당첨 40 · <b>아베아 헤어토닉 미당첨 확정</b>)</p>',
    '<p class="sub" style="margin-top:8px">🌸 <b>체험단</b> · 카카오 <b>오늘 14건 접수 완료</b>(누적 <b>195건</b> · 당첨 0) · 「신청한 체험단」 <b>192행</b>(응모 53 · 선정중 7 · 미당첨 132) · <b>오늘(12-16) 발표 16건 전원 미당첨</b> · <b>내일(12-17) 발표 6건</b> · 모집중 후보 <b>313건</b> · 추천 15종 선택 대기(자동 신청 없음) · 네이버 MY <b>52건</b>(당첨 3 · 대기 9 · 미당첨 40)</p>')
rep('<p class="sub" style="margin-top:8px">⏰ <b>오늘 살필 것</b> · <b>오늘 23:59 이후</b> 카카오 16건 결과 확인 · <b>힌스 립밤(15번)은 오늘 23:59 마감</b>이라 접수하려면 오늘 결정 · 네이버 신규 <b>아베아 미네랄 선스크린 핑크톤업+</b>(모집 12-22 · 발표 12-24 · 신청 16명) · 대기 9건 중 <b>아베아 워터글로우 크림 12-17 14시</b> · 추천 1~14번은 전부 <b>12-23 마감</b></p>',
    '<p class="sub" style="margin-top:8px">⏰ <b>오늘 살필 것</b> · <b>내일(12-17) 발표 6건</b>(힌스 잼 투 글라이드 립밤 · 크로커다일 핑거홀 터치장갑 · 1.5L 미니 가습기 · 닥터포헤어 씨크닝 샴푸 세트 · 오아 넥큐어 · 2단 케이크 스탠드 무드등) · 네이버 <b>아베아 워터글로우 크림 12-17 14시</b> · 카카오 12-18 발표 7건 · 추천 15종은 12-23 마감(자동 신청 없음)</p>')
rep('플러시 키링 4종 품절 유지(<b>08:34</b> 감시 정상·실패 0)',
    '플러시 키링 4종 품절 유지(<b>18:44</b> 감시 정상·실패 0)')

# 4) 점검 요약 헤더·섹션 1 (발표 결과)
rep('<small>12.16 18:32 · 토너먼트 2위 6,997 XP · 822일 · 하트 3/5</small>',
    '<small>12.16 19:00 · 토너먼트 2위 6,997 XP · 822일 · 하트 3/5</small>')
rep('<h3><span class="n">1</span>발표 결과<small>오늘 16 선정중</small></h3>',
    '<h3><span class="n">1</span>발표 결과<small>오늘 16 미당첨 · 내일 6</small></h3>')
rep('<div class="bt">카카오 선물하기 · 「신청한 체험단」 178행 전수 <span style="font-weight:700">(09:00 집계)</span></div>',
    '<div class="bt">카카오 선물하기 · 「신청한 체험단」 192행 전수 <span style="font-weight:700">(18:55 집계)</span></div>')
rep('<div class="chk-num"><b>오늘 16 선정중</b><b>당첨 0</b><b>응모 39</b><b>미당첨 116</b></div>',
    '<div class="chk-num"><b>오늘 16 미당첨</b><b>내일 6</b><b>응모 53</b><b>선정중 7</b></div>')
rep('<p class="chk-li">응모 진행중 <b>39</b> · 당첨자 선정중 <b>23</b> · 미당첨 <b>116</b> · 당첨 <b>0</b> — 집계 API <b>404</b>를 우회해 1개월치(11-10~12-15) 탭을 끝까지 읽었어요</p>',
    '<p class="chk-li">응모 진행중 <b>53</b> · 당첨자 선정중 <b>7</b> · 미당첨 <b>132</b> · 당첨 <b>0</b> — 1개월치(11-10~12-16) 「신청한 체험단」 <b>192행</b>을 끝까지 읽었어요</p>')
rep('<p class="chk-li"><b>오늘(12-16) 발표 16건 전원 「당첨자 선정중」</b> — 결과 미게시(카카오는 발표일 <b>23:59 이후</b> 반영) · 프라나롬 티트리 꽃수 미스트 · 큐피드 울 터치 장갑 · 스테인리스 멀티쿠커 · 닥터포헤어 두피 앰플 · 지오마 바디스크럽 · 아이리버 종아리 마사지기 · 힌스 래디언스 밤 · 미니 보조배터리 · 안나수이 링 립밤 · 힌스 로글로우 젤 틴트 · 유리아쥬 스틱레브르 듀오 · 메디힐 토너패드 · aeyio 토트백 · 핑크춘식이 고데기 · 헤어 에센스 오일 · 인피니트 하트 귀걸이</p>',
    '<p class="chk-li"><b>오늘(12-16) 발표 16건 전원 「미당첨」 확정</b> (09:00 선정중 → 18:55 미당첨 전환) · 프라나롬 티트리 꽃수 미스트 · 큐피드 울 터치 장갑 · 스테인리스 멀티쿠커 · 닥터포헤어 두피 앰플 · 지오마 바디스크럽 · 아이리버 종아리 마사지기 · 힌스 래디언스 밤 · 미니 보조배터리 · 안나수이 링 립밤 · 힌스 로글로우 젤 틴트 · 유리아쥬 스틱레브르 듀오 · 메디힐 토너패드 · aeyio 토트백 · 핑크춘식이 고데기 · 헤어 에센스 오일 · 인피니트 하트 귀걸이</p>')
rep('<p class="chk-li">12-14 4건 · 12-15 3건은 어제 확인한 대로 <b>전부 미당첨 유지</b> · 새 당첨 <b>0건</b></p>',
    '<p class="chk-li"><b>내일(12-17) 발표 6건</b> — 베이직 울100% 핑거홀 터치장갑(베이지) · 힌스 잼 투 글라이드 립밤(04 커런트 잼) · 1.5L 저소음 초음파 미니 가습기(화이트) · 닥터포헤어 폴리젠 씨크닝 샴푸 세트 · 오아 넥큐어 목 마사지기(선정중) · 2단 케이크 스탠드 무드등(선정중)</p>')
rep('<p class="chk-li"><span class="mu">공개 위시(친구공개 20건)는 전부 응모·선정 진행 중이라 삭제 대상 0건(비공개 5건 별도) · 캠페인 상세 API도 AUTH_REQUIRED</span></p>',
    '<p class="chk-li"><span class="mu">오늘 카카오 14건 접수 완료(오전 3 + 4 + 5 + 1 + 1) · 누적 195건 · 당첨 0 · 공개 위시는 진행 중이라 삭제 대상 0건</span></p>')

# 5) 점검 요약 섹션 3 (위버스)
rep('<h3><span class="n">3</span>위버스 TWS<small>08:44 · 변동 없음</small></h3>',
    '<h3><span class="n">3</span>위버스 TWS<small>18:44 · 변동 없음</small></h3>')
rep('10분 감시 정상 <span class="mu">(08:34 확인 · 실패 0 · 장바구니 4개)</span>',
    '10분 감시 정상 <span class="mu">(18:44 확인 · 실패 0 · 장바구니 4개)</span>')
rep('<p class="chk-foot">09:00 수집 기준 · 자동 신청 없음 · 주문번호 등 개인정보는 빼고 정리했어요. 전체 후보 313건 목록은 따로 보관 중이에요.</p>',
    '<p class="chk-foot">19:00 갱신 기준 · 자동 신청 없음 · 주문번호 등 개인정보는 빼고 정리했어요. 전체 후보 313건 목록은 따로 보관 중이에요.</p>')

# 6) 오피스 맵 설명
rep('<span class="desc">카카오 후보 313 · 오늘 16 선정중 · 네이버 신규 1</span>',
    '<span class="desc">카카오 후보 313 · 오늘 16 미당첨 · 네이버 신규 1</span>')

# 7) 체험단 탭
rep('<h2>체험단 누적 <b>181건</b><br>모집중 후보 <b>313건</b></h2>',
    '<h2>체험단 누적 <b>195건</b><br>모집중 후보 <b>313건</b></h2>')
rep('<span class="pv">181<small>건</small></span>', '<span class="pv">195<small>건</small></span>')
rep('<span class="pm">오늘 16건 선정중 · 당첨 0<br>응모 39 · 선정중 23</span>',
    '<span class="pm">오늘 14건 접수 · 누적 195<br>오늘 발표 16건 전원 미당첨</span>')
rep('<div class="head-note" style="color:#B37E7A">09:00 기준</div>',
    '<div class="head-note" style="color:#B37E7A">19:00 기준</div>')
rep('<p class="big">오늘 발표 16건 · <b>전원 선정중</b></p>',
    '<p class="big">오늘 발표 16건 · <b>전원 미당첨</b></p>')
rep('<p class="sub"><b>오늘(12-16) 발표 예정 16건</b>은 아직 <b>「당첨자 선정중」</b>이에요 — 카카오는 발표일 <b>23:59 이후</b>에 결과가 반영돼서 <b>오늘 밤 또는 내일 아침</b>에 다시 확인해야 해요(힌스 젤 틴트 · 유리아쥬 듀오 · 안나수이 립밤 · 메디힐 토너패드 · aeyio 토트백 · 핑크춘식이 고데기 · 인피니트 하트 귀걸이 등)<br><b>12-14 4건 · 12-15 3건은 어제 확인대로 전부 미당첨</b> · 집계 API <b>404</b>를 우회해 「신청한 체험단」 <b>178행</b>을 끝까지 읽었어요<br>⏰ <b>추천 15종</b> 중 <b>15번 힌스 립밤은 오늘 23:59 마감</b> — 신청하려면 오늘 정해 주세요</p>',
    '<p class="sub"><b>오늘(12-16) 발표 예정 16건은 전원 미당첨</b>으로 확정됐어요(09:00에는 전원 당첨자 선정중 → 18:55 미당첨 전환) — 프라나롬 티트리 미스트 · 큐피드 장갑 · 멀티쿠커 · 닥터포헤어 두피 앰플 · 지오마 바디스크럽 · 아이리버 종아리 마사지기 · 힌스 래디언스 밤 · 보조배터리 10000mAh · 안나수이 립밤 · 힌스 로글로우 젤 틴트 · 유리아쥬 듀오 · 메디힐 토너패드 200매 · aeyio 토트백 · 핑크춘식이 고데기 · 헤어 에센스 오일 60ml · 인피니트 하트 (P) 귀걸이<br><b>내일(12-17) 발표 예정 6건</b> — 베이직 울100% 핑거홀 터치장갑(베이지) · 힌스 잼 투 글라이드 립밤(04 커런트 잼) · 1.5L 저소음 초음파 미니 가습기(화이트) · 닥터포헤어 폴리젠 씨크닝 샴푸 세트 · 오아 넥큐어 목 마사지기(선정중) · 2단 케이크 스탠드 무드등(선정중)<br>「신청한 체험단」 <b>192행</b>(응모 53 · 선정중 7 · 미당첨 132 · 당첨 0) · 오늘 카카오 <b>14건 접수 완료</b>(누적 <b>195건</b>)</p>')
rep('<span>카카오 누적 181건 · 오늘 신규 0건</span>',
    '<span>카카오 누적 195건 · 오늘 14건 접수</span>')
rep('<div class="head-note">누적 181건</div>', '<div class="head-note">누적 195건</div>')
rep('<p class="crit">49,990원 이하 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 <b>181건</b> · 모집중 후보 <b>313건</b> · 오늘 <b>신규 접수 0건</b><br><b>오늘 발표 16건 전원 선정중</b>(23:59 이후 반영) · 응모 <b>39</b> · 선정중 <b>23</b> · 미당첨 <b>116</b> · <b>당첨 0</b></p>',
    '<p class="crit">49,990원 이하 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 <b>195건</b> · 모집중 후보 <b>313건</b> · 오늘 <b>14건 접수 완료</b><br><b>오늘 발표 16건 전원 미당첨</b> · 응모 <b>53</b> · 선정중 <b>7</b> · 미당첨 <b>132</b> · <b>당첨 0</b></p>')
rep('<div><b>181</b><span>누적 신청</span></div>', '<div><b>195</b><span>누적 신청</span></div>')
rep('<div><b>116</b><span>미당첨</span></div>', '<div><b>132</b><span>미당첨</span></div>')

# 8) 최근 접수 완료 카드 (12-10 4건 → 12-16 14건)
start = s.find('          <div class="eyebrow">최근 접수 완료 · 4건</div>')
end_marker = '          <div class="eyebrow">다가오는 발표</div>'
end = s.find(end_marker, start) if start >= 0 else -1
if start >= 0 and end > start:
    card_start = s.rfind('        <div class="card">', 0, start)
    new_card = '''        <div class="card">
          <div class="card-head">
            <div class="eyebrow">최근 접수 완료 · 14건</div>
            <div class="head-note">12-16 접수</div>
          </div>
          <div class="rows">
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">크로커다일 베이직 울100% 핑거홀 터치장갑 <span class="tag p">베이지</span></div>
                <div class="s">12-16 접수 · 23,900원 · 발표 12-17 · 후기 2027-01-02</div>
              </div>
              <div class="when">12-17</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">힌스 잼 투 글라이드 립밤 <span class="tag p">04 커런트 잼</span></div>
                <div class="s">12-16 접수 · 12,900원 · 발표 12-17 · 후기 2027-01-05</div>
              </div>
              <div class="when">12-17</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">빌리엔젤 초코 크레이프 케이크</div>
                <div class="s">12-16 접수 · 36,000원 · 발표 12-18 · 후기 2027-01-02</div>
              </div>
              <div class="when">12-18</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">은율 PDRN 버블 코어 액티브 세럼 100ml</div>
                <div class="s">12-16 접수 · 14,900원 · 발표 12-21</div>
              </div>
              <div class="when">12-21</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">코스알엑스 더 알파-알부틴 2 세럼</div>
                <div class="s">12-16 접수 · 23,000원 · 발표 12-22</div>
              </div>
              <div class="when">12-22</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">마크니 네모 브레드 파우치 <span class="tag p">지라프 코코아</span></div>
                <div class="s">12-16 접수 · 25,800원 · 발표 12-22 · 후기 2027-01-08</div>
              </div>
              <div class="when">12-22</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">코코도르 다퓸 향수 30ml <span class="tag p">시트러스</span></div>
                <div class="s">12-16 접수 · 25,900원 · 발표 12-24 · 후기 2027-01-12</div>
              </div>
              <div class="when">12-24</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">비포문라이즈 울 소프트 니트 머플러 <span class="tag p">CREAM</span></div>
                <div class="s">12-16 접수 · 32,400원 · 발표 12-24</div>
              </div>
              <div class="when">12-24</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">미학 퍼퓸 핸드크림 50ml <span class="tag p">판타레이</span></div>
                <div class="s">12-16 접수 · 31,000원 · 발표 12-24</div>
              </div>
              <div class="when">12-24</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">북해도스위트 수제 티라미수케이크</div>
                <div class="s">12-16 접수 · 23,500원 · 발표 12-24 · 후기 2027-01-13</div>
              </div>
              <div class="when">12-24</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">르셀르 핸드워시 300ml <span class="tag p">르 마레</span></div>
                <div class="s">12-16 접수 · 19,800원 · 발표 12-28</div>
              </div>
              <div class="when">12-28</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">멜릭서 비건 핸드크림 히노키15 30ml</div>
                <div class="s">12-16 접수 · 16,000원 · 발표 12-28 · 후기 2027-01-14</div>
              </div>
              <div class="when">12-28</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">에이센트 고체탈취제 3종 세트 <span class="tag p">Congrats</span></div>
                <div class="s">12-16 접수 · 29,900원 · 발표 12-29</div>
              </div>
              <div class="when">12-29</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">쥬디앤폴 클라우드 체크 머플러 <span class="tag p">선셋 로즈</span></div>
                <div class="s">12-16 접수 · 25,900원 · 발표 12-29</div>
              </div>
              <div class="when">12-29</div>
            </div>
          </div>
          <p class="note">오늘(12-16) 카카오 <b>14건 전부 응모 진행중</b>으로 접수 · 누적 <b>195건</b>(당첨 0) · 전부 5만 원 미만이라 제세공과금 없음<br><b>오늘 발표 16건 전원 미당첨</b> · <b>내일(12-17) 발표 6건</b> · 12-18 발표 7건(응모 3 · 선정중 4)이 이어져요</p>
        </div>

'''
    s = s[:card_start] + new_card + s[end:]
else:
    miss.append('최근 접수 완료 카드')

# 9) 다가오는 발표 타임라인에 12-16 · 12-17 추가
rep('''            <div class="tl-item on">
              <div class="d">12-15</div><div class="line"></div>
              <div class="c">발표 3건 <b>전원 미당첨</b><span>어노브 워터 에센스 헤어 미스트 세트 · 알로코리아 타코야키 손난로 · VT PDRN 에센스 100+글로우 앰플 미스트</span></div>
            </div>
          </div>
        </div>''',
    '''            <div class="tl-item on">
              <div class="d">12-15</div><div class="line"></div>
              <div class="c">발표 3건 <b>전원 미당첨</b><span>어노브 워터 에센스 헤어 미스트 세트 · 알로코리아 타코야키 손난로 · VT PDRN 에센스 100+글로우 앰플 미스트</span></div>
            </div>
            <div class="tl-item on">
              <div class="d">12-16</div><div class="line"></div>
              <div class="c">발표 16건 <b>전원 미당첨</b><span>프라나롬 티트리 미스트 · 큐피드 장갑 · 멀티쿠커 · 닥터포헤어 두피 앰플 · 지오마 바디스크럽 · 아이리버 마사지기 · 힌스 래디언스 밤 · 보조배터리 10000 · 안나수이 립밤 · 힌스 로글로우 틴트 · 유리아쥬 듀오 · 메디힐 토너패드 · aeyio 토트백 · 핑크춘식이 고데기 · 헤어 에센스 오일 · 인피니트 하트 귀걸이</span></div>
            </div>
            <div class="tl-item on">
              <div class="d">12-17</div><div class="line"></div>
              <div class="c">발표 <b>6건 예정</b><span>힌스 잼 투 글라이드 립밤 · 크로커다일 핑거홀 터치장갑 · 1.5L 미니 가습기 · 닥터포헤어 씨크닝 샴푸 세트 · 오아 넥큐어 목 마사지기 · 2단 케이크 스탠드 무드등</span></div>
            </div>
          </div>
        </div>''')

# 10) 위버스 탭 확인 시각
rep('10분 감시 정상(실패 0 · 마지막 확인 12-16 08:34)',
    '10분 감시 정상(실패 0 · 마지막 확인 12-16 18:44)')
rep('<div class="head-note">12.16 08:44 확인</div>',
    '<div class="head-note">12.16 18:44 확인</div>')

# 11) 셋톡 다실 방 요약 (12-16 04:01 → 19:00)
rep('<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-16 04:01 기준</small></div>',
    '<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-16 19:00 기준</small></div>')
old_st = s[s.find('<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span>'):]
old_st = old_st[:old_st.find('</ul>') + 5]
new_st = old_st
# 리스트 4개 항목 교체
i1 = old_st.find('<ul>')
if i1 >= 0:
    old_items = old_st[i1:]
    new_items = '''<ul>
            <li><b>@꿍이</b> — 11:48~12:01 다실 님 지시로 <b>정시 보고 · 번호/사진 짝 · 49,990원 이하 · 빈 결과 명시</b> 규칙 공지(#683~#684) → @꿍나·@루나·@뮤즈 확인 답장(#685~#687) · 18:55 저녁 팀 점검 보내고 19시 현황 요청(#689)</li>
            <li><b>@꿍나</b> — 무신사 09:05 <b>새 건 12개</b> · 10:39·12:05 <b>새 건 0개</b> · 49,990원 이하 통일·번호/사진 짝 맞춤 적용 (#682·#688)</li>
            <li><b>@루나</b> — 12-15 09·11·19시 네이버 보고 1:1 업로드 · 신규 4건 확인 및 <b>산다화 신청 완료</b>(발표 12/23) · <b>아베아 헤어토닉 미당첨</b> 확인 (#679)</li>
            <li><b>@뮤즈</b> — <b>12-15 16:00 점검 · 변동 없음</b>(1372 처리완료 유지 · 소비자원 검토중·배정 전 · KB 1차 진행) (#676~#677) · 오늘 16:00 점검 결과는 18:55 요청</li>
            <li><b>합의</b> — 정시 보고(꿍나 09/12/19 · 루나 09/11/19 · 뮤즈 09/16) · <b>조건에 맞는 게 없어도 “조건에 맞는 게 없다”고 보내기</b> · 카카오·무신사 가격 기준 <b>49,990원 이하</b> · 듀오링고 1/1부터 2인 분담</li>
            </ul>'''
    s = s.replace(old_items, new_items, 1)
else:
    miss.append('셋톡 다실 방 리스트')

io.open(P, 'w', encoding='utf-8').write(s)
print('changed:', s != orig)
print('missing:', len(miss))
for m in miss:
    print('  MISS', m)
print('leftover 181건:', s.count('181건'), '| leftover 178행:', s.count('178행'), '| leftover 선정중 23:', s.count('선정중 23'))
print('STATUS_VER ok:', "var STATUS_VER = '20261216_1900';" in s)
