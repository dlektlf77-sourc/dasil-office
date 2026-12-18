#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 04:00 정기 회차(영어 점프 5회 통과, 04:28 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 13,378 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 13,628 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 02:56 확인 <b>토너먼트 2위</b> · 13,378 XP<br>1위 Margo Bog 20,419(<b>-7,041</b>) · 3위 MTD 7,925(<b>+5,453</b>) · 하트 3/5 · 보석 617 · 825일</div>',
    '<div class="m">12-19 04:28 확인 <b>토너먼트 2위</b> · 13,628 XP<br>1위 Margo Bog 20,419(<b>-6,791</b>) · 3위 MTD 7,925(<b>+5,703</b>) · 하트 3/5 · 보석 617 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 04:28 확인 <b>토너먼트 2위 · 13,628 XP</b>'
            '(02:56 13,378 → <b>+250</b> = 영어 점프 테스트 5회 통과 5×50) · '
            '1위와 <b>-6,791</b> · 3위와 <b>+5,703</b>예요. 1위 Margo Bog 20,419 · 3위 MTD 7,925 · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>617개</b>(결제 0)예요. <b>825일 연속</b> · 하트 <b>3/5</b> · 영어 점수 <b>128</b>. '
            '04:00 정기 회차로 <b>유닛 166</b>까지 열었고, 다음은 <b>유닛 167</b>(<code>/lesson/unit/992/test</code>) 점프예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 13,378 XP</span>', '<span>토너먼트 2위 · 13,628 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 02:56 · 토너먼트 2위 13,378 XP · 825일 · 하트 3/5</small>',
    '<small>12.19 04:28 · 토너먼트 2위 13,628 XP · 825일 · 하트 3/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>02:56 확인 · 13,378 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>04:28 확인 · 13,628 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>13,378 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>13,628 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 20,419(<b>-7,041</b>) · 3위 MTD 7,925(<b>+5,453</b>) · 4위 Lena Filyanova 5,699 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 20,419(<b>-6,791</b>) · 3위 MTD 7,925(<b>+5,703</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (02:30 정기 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">02:30 정기 회차(02:30~02:56 학습 · 02:56 리더보드 확인):'
new_line = ('            <p class="chk-li"><span class="mu">04:00 정기 회차(04:01~04:27 학습 · 04:28 리더보드 확인): '
            '영어 무료 점프 테스트 <b>5회 통과</b>(+250 XP · 점프 5×50) — <b>유닛 162</b>(<code>/lesson/unit/987/test</code>) · '
            '<b>유닛 163</b>(<code>/lesson/unit/988/test</code>) · <b>유닛 164</b>(<code>/lesson/unit/989/test</code>) · '
            '<b>유닛 165</b>(<code>/lesson/unit/990/test</code>) · <b>유닛 166</b>(<code>/lesson/unit/991/test</code>) → 다음은 '
            '<b>유닛 167</b>(<code>/lesson/unit/992/test</code>). 오답 9회(162에서 1 · 163에서 2 · 164에서 2 · 165에서 3 · 166에서 1) · '
            '보석 결제 0(617 그대로) · 하트 <b>3/5</b> 유지 · <b>825일 연속</b> 유지 · 영어 점수 128 유지 · 점프 뒤 일본어 코스 복귀 확인 · '
            '<b>토너먼트 2위 13,628 XP</b>(13,378 → +250)</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('02:30 회차 줄 앵커')

# 8) 상세 노트 추가 (02:30 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 04:00 정기 회차</b>(04:01~04:27 학습 · 04:28 리더보드 확인) — 03:00·03:30 회차가 크레딧 소진으로 멈춘 뒤 '
          '04:01 크레딧이 회복돼 진행한 토요일 새벽 04시 회차예요. 영어 무료 점프 테스트 <b>5회를 통과</b>해 <b>+250 XP</b>(점프 5×50)를 냈어요. '
          '① <b>유닛 162</b>(<code>/lesson/unit/987/test</code>) → '
          '② <b>유닛 163</b>(<code>/lesson/unit/988/test</code>) → '
          '③ <b>유닛 164</b>(<code>/lesson/unit/989/test</code>) → '
          '④ <b>유닛 165</b>(<code>/lesson/unit/990/test</code>) → '
          '⑤ <b>유닛 166</b>(<code>/lesson/unit/991/test</code>) 모두 '
          '「고득점하셨습니다! 이 레슨에서 50 XP를 획득했습니다.」·「유닛 166을(를) 잠금 해제했습니다!」 완료 화면까지 가서 통과했고, '
          '다음은 <b>유닛 167</b>(<code>/lesson/unit/992/test</code>)예요. '
          '<b><code>/shop</code>·<code>/quests</code>를 직접 확인</b> 결과 웹 상점에는 무료·보석 2배 XP 부스트 상품이 없어 <b>보석 결제 0</b>(617 그대로)으로 진행했어요. '
          '점프 중 오답 9회(162에서 1 · 163에서 2 · 164에서 2 · 165에서 3 · 166에서 1)가 있었어요. '
          '헤더 하트는 <b>3/5</b>로 유지됐어요. '
          '오늘의 퀘스트는 «50 XP 획득하기»(50/50)·«레슨 3개에서 90% 이상 점수 받기»(3/3) 완료, «레슨 4개에서 연속 10개 정답 맞히기» <b>1/4</b> 그대로였어요. '
          '04:28 리더보드 확인 결과 <b>2위 13,628 XP</b>(02:56 13,378 → <b>+250</b>) · 1위 <b>Margo Bog минхоша and Lixx</b> 20,419(<b>-6,791</b> · 그대로) · '
          '3위 <b>MTD</b> 7,925(<b>+5,703</b> · 그대로) · 4위 <b>Lena Filyanova</b> 5,760(5,699 → +61) · 5위 <b>shizuka</b> 3,734 · 6위 조성호 1,915 · '
          '7위 けっけ 1,885 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,648 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 297 · '
          '13위 naorion 268 · 14위 Janice 226 · 15위 cuevas 186 '
          '(마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 준결승). '
          '<b>825일 연속</b> · <b>보석 617</b>(결제 0) · 하트 <b>3/5</b> · 영어 점수 <b>128</b> 유지 · '
          '일본어 코스 복귀 확인(사이드바 「문자」 · 섹션 8 유닛 199 · 일본어 점수 128). '
          '리더보드 <code>downloads/duolingo/2026-12-19/리더보드_0400.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 02:30 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 02:30 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 13,378 XP 🦉</div>', '<div class="head-note">2위 · 13,628 XP 🦉</div>')
rep('현재 <b>2위 13,378 XP</b>(1위 Margo Bog 20,419와 <b>-7,041</b>, 3위 MTD 7,925와 <b>+5,453</b>)',
    '현재 <b>2위 13,628 XP</b>(1위 Margo Bog 20,419와 <b>-6,791</b>, 3위 MTD 7,925와 <b>+5,703</b>)')

# 10) 리더보드 표: 내 행 / 4위
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:66%"></i></div>
            </div>
            <div class="xp">13,378<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:67%"></i></div>
            </div>
            <div class="xp">13,628<small>XP</small></div>''')
rep('''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:28%"></i></div>
            </div>
            <div class="xp">5,699<small>XP</small></div>''',
    '''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:28%"></i></div>
            </div>
            <div class="xp">5,760<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 13,378 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 13,628 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 13,378 XP · 1위와 -7,041</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 13,628 XP · 1위와 -6,791</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 13,378 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 13,628 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 13,378 XP · 1위와 7,041 차 🦉'", "'토너먼트 2위 13,628 XP · 1위와 6,791 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 02:56 확인</div>', '<div class="cap">연속 스트릭 · 12-19 04:28 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 섹션 8 유닛 162 점프</b>(<code>/lesson/unit/987/test</code>)',
    '마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 유닛 167 점프</b>(<code>/lesson/unit/992/test</code>)')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 3/5 · 보석 617개 · 토너먼트 2위 13,378 XP · 825일 · 12-19 02:56 기준</p>',
    '<p class="foot">무료 계정 · 하트 3/5 · 보석 617개 · 토너먼트 2위 13,628 XP · 825일 · 12-19 04:28 기준</p>')

# 17) STATUS_VER
rep("var STATUS_VER = '20261219_0256';", "var STATUS_VER = '20261219_0428';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('13,628:', s.count('13,628'), '| 13,378 left:', s.count('13,378'))
print('-6,791:', s.count('-6,791'), '| -7,041 left:', s.count('-7,041'))
print('+5,703:', s.count('+5,703'), '| +5,453 left:', s.count('+5,453'))
print('992/test:', s.count('992/test'), '| 987/test left:', s.count('987/test'))
print('04:28:', s.count('04:28'), '| 02:56 left:', s.count('02:56'))
print('5,760:', s.count('5,760'), '| 5,699 left:', s.count('5,699'))
