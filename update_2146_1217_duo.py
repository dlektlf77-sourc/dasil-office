#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-17 21:20~21:46 추가 집중 회차 (사용자 "더해")
import io
import re

P = 'index.html'
s = io.open(P, encoding='utf-8').read()
miss = []


def rep(old, new, count=1):
    global s
    if s.count(old) < count:
        miss.append(old[:90])
        return False
    s = s.replace(old, new, count)
    return True


# 1) 히어로 칩
rep('<span class="chip p"><i></i>토너먼트 2위 · 9,938 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 10,288 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-17 21:09 확인 <b>토너먼트 2위</b> · 9,938 XP<br>1위 Margo Bog 17,751(<b>-7,813</b>) · 3위 MTD 5,912(<b>+4,026</b>) · 하트 4/5 · 보석 462 · 823일</div>',
    '<div class="m">12-17 21:46 확인 <b>토너먼트 2위</b> · 10,288 XP<br>1위 Margo Bog 18,126(<b>-7,838</b>) · 3위 MTD 5,912(<b>+4,376</b>) · 하트 4/5 · 보석 462 · 823일</div>')

# 3) 오늘의 핵심
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 21:46 확인 <b>토너먼트 2위 · 10,288 XP</b>'
            '(21:09 9,938 → <b>+350</b> = 추가 집중 회차 <b>영어 점프 6회 완주 300 XP</b> + 퀘스트·콤보 50) · <b>1만점 돌파</b> · '
            '1위와 <b>-7,838</b> · 3위와 <b>+4,376</b>이예요. 3위 MTD 5,912 · 4위 Lena Filyanova 4,783 · 5위 shizuka 3,203예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 2일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>462개 그대로</b>(결제 0)예요. <b>823일 연속</b> · 하트 <b>4/5</b>. 오늘 점프 6회로 <b>섹션 8 유닛 103</b>까지 왔고, '
            '다음은 <b>유닛 104</b>(<code>/lesson/unit/929/test</code>) 점프예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 9,938 XP</span>', '<span>토너먼트 2위 · 10,288 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.17 21:09 · 토너먼트 2위 9,938 XP · 823일 · 하트 4/5</small>',
    '<small>12.17 21:46 · 토너먼트 2위 10,288 XP · 823일 · 하트 4/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>21:09 확인 · 9,938 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>21:46 확인 · 10,288 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>9,938 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>10,288 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 17,751(<b>-7,813</b>) · 3위 MTD 5,912(<b>+4,026</b>) · 4위 Lena Filyanova 4,783 · 5위 shizuka 3,203</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 18,126(<b>-7,838</b>) · 3위 MTD 5,912(<b>+4,376</b>) · 4위 Lena Filyanova 4,783 · 5위 shizuka 3,203</p>')

# 7) 추가 집중 회차 줄 (20:00 회차 줄 앞에 삽입)
anchor = '            <p class="chk-li"><span class="mu">20:00 회차: 영어 점프 테스트 <b>5회 완주</b>'
new_line = ('            <p class="chk-li"><span class="mu">21:20 추가 집중 회차: 사용자 요청("더해") · 영어 점프 테스트 <b>6회 완주</b>(+300 XP) — '
            '섹션 8 <b>유닛 95·96</b>(<code>/lesson/unit/921/test</code> 한 번으로 두 유닛 잠금 해제) · <b>유닛 97</b>(<code>/922/test</code>) · '
            '<b>유닛 98</b>(<code>/923/test</code>) · <b>유닛 99</b>(<code>/924/test</code>) · <b>유닛 101</b>(<code>/926/test</code>) · '
            '<b>유닛 103</b>(<code>/928/test</code>) · 무료 2배 XP 부스트 웹 상점 없음 · 보석 462 그대로(결제 0) · 하트 4/5 유지 · 823일 · '
            '점프 뒤 일본어 코스 복귀 확인 · <b>토너먼트 2위 10,288 XP</b>(21:09 9,938 → +350)</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('20:00 회차 줄 앵커')

rep('<p class="chk-li"><b>823일</b> 연속 · 보석 <b>462</b>(결제 0) · 하트 <b>4/5</b> · 마감 <b>12-20 19:00</b>(2일 남음 · 상위 10위 준결승)</p>',
    '<p class="chk-li"><b>823일</b> 연속 · 보석 <b>462</b>(결제 0) · 하트 <b>4/5</b> · 마감 <b>12-20 19:00</b>(2일 남음 · 상위 10위 준결승)</p>')

# 8) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 9,938 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 10,288 XP!</span>')
rep('<span class="desc">823일 연속 · 토너먼트 2위 9,938 XP · 1위와 -7,813</span>',
    '<span class="desc">823일 연속 · 토너먼트 2위 10,288 XP · 1위와 -7,838</span>')

# 9) 듀오링고 탭
rep('<div class="head-note">2위 · 9,938 XP 🦉</div>', '<div class="head-note">2위 · 10,288 XP 🦉</div>')
rep('현재 <b>2위 9,938 XP</b>(1위 Margo Bog 17,751와 <b>-7,813</b>, 3위 MTD 5,912와 <b>+4,026</b>)',
    '현재 <b>2위 10,288 XP</b>(1위 Margo Bog 18,126와 <b>-7,838</b>, 3위 MTD 5,912와 <b>+4,376</b>)')

# 10) 리더보드 표
rep('              <div class="xp">17,751<small>XP</small></div>',
    '              <div class="xp">18,126<small>XP</small></div>')
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:56%"></i></div>
            </div>
            <div class="xp">9,938<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:57%"></i></div>
            </div>
            <div class="xp">10,288<small>XP</small></div>''')

# 11) foot
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 462개 · 토너먼트 2위 9,324 XP · 12-17 18:45 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 462개 · 토너먼트 2위 10,288 XP · 12-17 21:46 기준</p>')

# 12) 올빼미 대사
rep("'토너먼트 2위 9,324 XP · 1위와 8,427 차 🦉'", "'토너먼트 2위 10,288 XP · 1위와 7,838 차 🦉'")
rep("'하트 4/5예요 · 점프로 이어가요!'", "'하트 4/5예요 · 점프로 이어가요!'")

# 13) 추가 회차 상세 노트 (21시 회차 노트 앞에 삽입)
detail = ('        <p class="note">🆕 <b>12-17 21:20 추가 집중 회차</b>(21:20~21:39 학습 · 21:46 리더보드 확인) — 다실 님 <b>"더해"</b> 지시로 정기 21시 회차에 이어 바로 추가 회차를 돌렸어요. '
          '상점·퀘스트에 <b>무료 2배 XP 부스트 없음</b> 확인(보석 0소모 · 462 그대로). 영어 코스 <b>점프 테스트 6회 완주</b>(+300 XP): '
          '① 유닛 95·96(<code>/lesson/unit/921/test</code> — 유닛 96 «여기로 건너뛸까요?»로 진입해 <b>두 유닛을 한 번에 잠금 해제</b> · 마지막에 오답 1) · '
          '② 유닛 97(<code>/922/test</code> · <b>완벽한 레슨</b>) · ③ 유닛 98(<code>/923/test</code>) · ④ 유닛 99(<code>/924/test</code>) · '
          '⑤ 유닛 101(<code>/926/test</code>) · ⑥ 유닛 103(<code>/928/test</code>). 유닛 100·102는 점프 표시가 없어 건너뛰었어요. '
          '<b>영어 점프 <code>/lesson/unit/920/test</code>는 <code>/learn</code>으로 튕겨</b> 유닛 95 단독 점프는 없었고, 96 점프가 95까지 함께 넘겼어요. '
          '학습 중 <b>정답 판정 화면 구분</b>을 익혔어요: 「또 다른 정답:」·「정답입니다!」·「잘하셨어요!」는 정답, <b>「정답:」</b>만 뜨고 내 문장이 그대로 남으면 오답이에요. '
          '오답 메모: «심지어 예전 상사까지 <b>잘되라고</b> 전화했어»(제게 타일 넣어 오답) · «<b>It\'s time I packed.</b>»(to pack으로 적음) · '
          '«<b>I hope you\'ve booked</b> alternate transportation»(wish I had로 적음) · «the <b>job of managing the budget</b>»(budgeting tasks로 적음) · '
          '«We ended up flying to Chicago instead»(In the end를 덧붙여 오답) · «<b>The online ads worked!</b>»(3인칭 단수 누락). '
          '어순·조사 함정: «우리는 길을 가다가 멈췄다» · «(미루는) 것이 유일한 합리적인 선택이다». '
          '타일형은 <b>답안 영역 위의 타일을 누르면 빠지는데</b> disabled로 잡히면 <b>좌표 클릭</b>으로 빼야 넘어가요. '
          '21:46 리더보드 확인 결과 <b>2위 10,288 XP</b>(21:09 9,938 → <b>+350</b> = 점프 300 + 퀘스트·콤보 50 · <b>1만점 돌파</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 18,126(<b>-7,838</b> · 17,751 → +375) · 3위 <b>MTD</b> 5,912(<b>+4,376</b> · 변동 없음) · '
          '4위 <b>Lena Filyanova</b> 4,783 · 5위 <b>shizuka</b> 3,203 · 6위 조성호 1,663 · 7위 けっけ 1,560 · 8위 Yıldız 1,143 · 9위 Kei 532 · '
          '10위 sumaiya mahdia 485(마감 12-20 19:00 · <b>2일</b> 남음 · 상위 10위 준결승). <b>823일 연속</b> · <b>보석 462</b>(결제 0) · 하트 <b>4/5</b>(추가 회차 오답에도 차감 없음). '
          '점프 뒤 <code>/courses</code>에서 <b>일본어 카드</b>를 눌러 <b>일본어 코스 복귀 확인</b>(섹션 8 유닛 199 · 사이드바 「문자」). '
          '다음 후보 <b>섹션 8 유닛 104</b>(<code>/lesson/unit/929/test</code>). 리더보드 <code>downloads/duolingo/2026-12-17/리더보드_2146.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-17 21시 회차</b>', detail + '        <p class="note">🆕 <b>12-17 21시 회차</b>')

# 14) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 9,938 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 10,288 XP</div>')

# 15) STATUS_VER
rep("var STATUS_VER = '20261217_2109';", "var STATUS_VER = '20261217_2146';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('10,288 count:', s.count('10,288'), '| 9,938 left:', s.count('9,938'))
print('18,126:', s.count('18,126'), '| 17,751 left:', s.count('17,751'))
print('-7,838:', s.count('-7,838'), '| +4,376:', s.count('+4,376'))
