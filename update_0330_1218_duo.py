#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-18 02:57 요청 회차(10분 단위 집중 학습, 03:30 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 10,731 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 10,986 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-18 03:25 확인 <b>토너먼트 2위</b> · 10,731 XP<br>1위 Margo Bog 19,517(<b>-8,786</b>) · 3위 MTD 5,912(<b>+4,819</b>) · 하트 5/5 · 보석 477 · 824일</div>',
    '<div class="m">12-18 03:30 확인 <b>토너먼트 2위</b> · 10,986 XP<br>1위 Margo Bog 19,517(<b>-8,531</b>) · 3위 MTD 5,912(<b>+5,074</b>) · 하트 5/5 · 보석 477 · 824일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 03:30 확인 <b>토너먼트 2위 · 10,986 XP</b>'
            '(03:25 10,731 → <b>+255</b> = 영어 점프 <b>5회 완주 250 XP</b> + 무료 연습 5) · '
            '1위와 <b>-8,531</b> · 3위와 <b>+5,074</b>예요. 1위 Margo Bog 19,517(변동 없음) · 3위 MTD 5,912 · 4위 Lena Filyanova 4,783 · 5위 shizuka 3,203예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 2일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>477개</b>(결제 0)예요. <b>824일 연속</b> 갱신 · 하트 <b>5/5</b>. '
            '이번 새벽 요청 회차로 <b>섹션 8 유닛 116</b>까지 열었고, 다음은 <b>유닛 117</b>(<code>/lesson/unit/942/test</code>) 점프예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 10,731 XP</span>', '<span>토너먼트 2위 · 10,986 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.18 03:25 · 토너먼트 2위 10,731 XP · 824일 · 하트 5/5</small>',
    '<small>12.18 03:30 · 토너먼트 2위 10,986 XP · 824일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>03:25 확인 · 10,731 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>03:30 확인 · 10,986 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>10,731 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>10,986 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 19,517(<b>-8,786</b>) · 3위 MTD 5,912(<b>+4,819</b>) · 4위 Lena Filyanova 4,783 · 5위 shizuka 3,203</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 19,517(<b>-8,531</b>) · 3위 MTD 5,912(<b>+5,074</b>) · 4위 Lena Filyanova 4,783 · 5위 shizuka 3,203</p>')

# 7) 새 회차 줄 삽입 (01:52 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">01:52 요청 회차(다실 님 "듀오링고해줘"'
new_line = ('            <p class="chk-li"><span class="mu">02:57 요청 회차(다실 님 "3시30분까지10분단위로해줘" · 02:57~03:27 학습): '
            '<b>10분 단위 3구간</b>으로 영어 점프 테스트 <b>5회 완주</b>(+250 XP) — 섹션 8 <b>유닛 112</b>(<code>/lesson/unit/937/test</code> · 고득점) · '
            '<b>유닛 113</b>(<code>/938/test</code> · <b>완벽한 레슨</b>) · <b>유닛 114</b>(<code>/939/test</code> · 고득점) · '
            '<b>유닛 115</b>(<code>/940/test</code> · 고득점) · <b>유닛 116</b>(<code>/941/test</code> · 고득점 · 잠금 해제). '
            '유닛 115 오답이 쌓여 <b>하트가 0</b>이 되자 <code>/practice</code> 무료 연습 한 판으로 <b>하트 5/5 회복(+5 XP)</b> 뒤 재개 · '
            '보석 결제 0(477 그대로) · <b>824일 연속</b> 갱신 · 점프 뒤 일본어 코스 복귀 확인 · <b>토너먼트 2위 10,986 XP</b>(10,731 → +255)</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('01:52 회차 줄 앵커')

# 8) 상세 노트 추가 (01:52 노트 앞)
detail = ('        <p class="note">🆕 <b>12-18 02:57 요청 회차</b>(다실 님 "3시30분까지10분단위로해줘" · 02:57~03:27 학습 · 03:30 리더보드 확인) — '
          '10분 단위로 끊어 <b>3구간</b>을 돌렸고, 영어 무료 점프 테스트 <b>5회 완주</b>(+250 XP)에 무료 연습 1회(+5 XP)까지 <b>+255 XP</b>였어요. '
          '① <b>유닛 112</b>(<code>/lesson/unit/937/test</code> · 고득점 · 오답 2) → ② <b>유닛 113</b>(<code>/938/test</code> · <b>완벽한 레슨</b>) → '
          '③ <b>유닛 114</b>(<code>/939/test</code> · 고득점 · 오답 1) → ④ <b>유닛 115</b>(<code>/940/test</code> · 고득점) → '
          '⑤ <b>유닛 116</b>(<code>/941/test</code> · 고득점 · <b>유닛 116 잠금 해제</b>) → 다음은 <b>유닛 117</b>(<code>/lesson/unit/942/test</code>)예요. '
          '중간에 <b>하트가 0</b>이 되어(이번 회차는 점프 오답도 하트를 깎았어요) <code>/practice</code> 무료 연습을 완주해 <b>하트 5/5 회복 + 5 XP</b>로 이어갔어요 — '
          '오디오 문항은 「지금 들을 수 없어요」로 넘겨 15분간 듣기 문항을 껐어요. 보석은 <b>477개 그대로</b>(결제 0) · 무료 2배 XP 부스트는 웹 상점에 없음. '
          '<b>새로 익힌 진행 요령</b>: ① 객관식은 <b>숫자키+Enter</b>로 선택과 확인이 한 번에 넘어가고, 영작은 입력 후 <b>Enter</b>로 제출까지 이어져 점프 1회가 <b>2~4분</b>으로 줄었어요(이전 회차 8~13분). '
          '② 타일형에서 잘못 고른 타일은 <b>답안 영역을 좌표 클릭</b>하면 빠져요(disabled로 잡혀도 동작). ③ 어순 함정: «잃어버렸던 장갑 <b>한 짝을</b> 찾았다» · «누군가 이미 <b>그</b> 책장을» · «<b>왜</b> 그 계획이 선택되었나요»처럼 '
          '<b>수량·지시어·의문사 타일</b>을 빠뜨리거나 순서를 놓치기 쉬워요. ④ 듣기 문항이 섞인 연습은 «지금 들을 수 없어요»가 15분간 듣기를 꺼 줘요. '
          '03:30 리더보드 확인 결과 <b>2위 10,986 XP</b>(03:25 10,731 → <b>+255</b>) · 1위 <b>Margo Bog минхоша and Lixx</b> 19,517(<b>-8,531</b> · 변동 없음) · '
          '3위 <b>MTD</b> 5,912(<b>+5,074</b> · 변동 없음) · 4위 <b>Lena Filyanova</b> 4,783 · 5위 <b>shizuka</b> 3,203 · 6위 조성호 1,663 · 7위 けっけ 1,560 · 8위 Yıldız 1,284 · 9위 Kei 552 · 10위 sumaiya mahdia 525 · '
          '11위 Jenny He 482 · 12위 Sneha Dey 200(마감 12-20 19:00 · <b>2일</b> 남음 · 상위 10위 준결승). <b>824일 연속</b> · <b>보석 477</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>125</b>. '
          '점프 뒤 <code>/courses</code>에서 <b>일본어 카드</b>를 눌러 <b>일본어 코스 복귀 확인</b>(섹션 8 유닛 199 · 사이드바 「문자」 · 일본어 점수 128). 리더보드 <code>downloads/duolingo/2026-12-18/리더보드_0330.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-18 01:52 요청 회차</b>', detail + '        <p class="note">🆕 <b>12-18 01:52 요청 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 10,731 XP 🦉</div>', '<div class="head-note">2위 · 10,986 XP 🦉</div>')
rep('현재 <b>2위 10,731 XP</b>(1위 Margo Bog 19,517와 <b>-8,786</b>, 3위 MTD 5,912와 <b>+4,819</b>)',
    '현재 <b>2위 10,986 XP</b>(1위 Margo Bog 19,517와 <b>-8,531</b>, 3위 MTD 5,912와 <b>+5,074</b>)')

# 10) 리더보드 표 — 다율 행
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:55%"></i></div>
            </div>
            <div class="xp">10,731<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:56%"></i></div>
            </div>
            <div class="xp">10,986<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 10,731 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 10,986 XP!</span>')
rep('<span class="desc">824일 연속 · 토너먼트 2위 10,731 XP · 1위와 -8,786</span>',
    '<span class="desc">824일 연속 · 토너먼트 2위 10,986 XP · 1위와 -8,531</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 10,731 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 10,986 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 10,731 XP · 1위와 8,786 차 🦉'", "'토너먼트 2위 10,986 XP · 1위와 8,531 차 🦉'")

# 14) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 477개 · 토너먼트 2위 10,731 XP · 824일 · 12-18 03:25 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 477개 · 토너먼트 2위 10,986 XP · 824일 · 12-18 03:30 기준</p>')

# 15) STATUS_VER
rep("var STATUS_VER = '20261218_0100';", "var STATUS_VER = '20261218_0257';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('10,986:', s.count('10,986'), '| 10,731 left:', s.count('10,731'))
print('-8,531:', s.count('-8,531'), '| -8,786 left:', s.count('-8,786'))
print('+5,074:', s.count('+5,074'), '| +4,819 left:', s.count('+4,819'))
print('보석 477:', s.count('보석 477'), '| 824일:', s.count('824일'))
