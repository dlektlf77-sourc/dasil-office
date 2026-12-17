#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-17 22:00 정기 회차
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


# 1) 숫자 일괄 갱신 (현재값 → 22:00 값)
before = {k: s.count(k) for k in ['10,288', '18,126', '-7,838', '+4,376']}
s = s.replace('10,288', '10,438')
s = s.replace('18,126', '19,517')
s = s.replace('-7,838', '-9,079')
s = s.replace('+4,376', '+4,526')
after = {k: s.count(k) for k in ['10,288', '18,126', '-7,838', '+4,376']}

# 2) 올빼미 대사 차이
rep('토너먼트 2위 10,438 XP · 1위와 7,838 차 🦉', '토너먼트 2위 10,438 XP · 1위와 9,079 차 🦉')

# 3) 헤더 타임스탬프
rep('12-17 21:46 확인 <b>토너먼트 2위</b>', '12-17 22:00 확인 <b>토너먼트 2위</b>')
rep('<small>12.17 21:46 · 토너먼트 2위 10,438 XP · 823일 · 하트 4/5</small>',
    '<small>12.17 22:00 · 토너먼트 2위 10,438 XP · 823일 · 하트 4/5</small>')
rep('<h3><span class="n">4</span>듀오링고<small>21:46 확인 · 10,438 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>22:00 확인 · 10,438 XP</small></h3>')
rep('무료 계정 · 하트 4/5 · 보석 462개 · 토너먼트 2위 10,438 XP · 12-17 21:46 기준',
    '무료 계정 · 하트 4/5 · 보석 462개 · 토너먼트 2위 10,438 XP · 12-17 22:00 기준')

# 4) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 22:00 확인 <b>토너먼트 2위 · 10,438 XP</b>'
            '(21:46 10,288 → <b>+150</b> = 22시 회차 <b>영어 점프 3회 완주 150 XP</b>) · '
            '1위와 <b>-9,079</b> · 3위와 <b>+4,526</b>이예요. 1위 Margo Bog 19,517(하루 +1,391) · 3위 MTD 5,912 · 4위 Lena Filyanova 4,783 · 5위 shizuka 3,203예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 2일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>462개 그대로</b>(결제 0)예요. <b>823일 연속</b> · 하트 <b>4/5</b>. 오늘 점프로 <b>섹션 8 유닛 106</b>까지 왔고, '
            '다음은 <b>유닛 107</b>(<code>/lesson/unit/932/test</code>) 재도전이에요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 5) 점검 요약 — 22:00 회차 줄 삽입
anchor = '            <p class="chk-li"><span class="mu">21시 회차(20:50 시작): 영어 점프 테스트'
new_line = ('            <p class="chk-li"><span class="mu">22:00 정기 회차: 영어 점프 테스트 <b>3회 완주</b>(+150 XP) — '
            '섹션 8 <b>유닛 104</b>(<code>/lesson/unit/929/test</code> · <b>완벽한 레슨</b>) · <b>유닛 105</b>(<code>/930/test</code> · 고득점) · '
            '<b>유닛 106</b>(<code>/931/test</code> · 고득점 · 영어 점수 125로 상승) · <b>유닛 107</b>(<code>/932/test</code>)은 오답 누적으로 잠금 해제 실패(+XP 없음 · 나중에 재도전). '
            '무료 2배 XP 부스트 웹 상점 없음 · 보석 462 그대로(결제 0) · 하트 4/5 유지 · 823일 · 점프 뒤 일본어 코스 복귀 확인 · '
            '<b>토너먼트 2위 10,438 XP</b>(21:46 10,288 → +150)</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('21시 회차 줄 앵커')

# 6) 상세 노트 추가 (21:20 노트 앞)
detail = ('        <p class="note">🆕 <b>12-17 22:00 정기 회차</b>(22:00~23:59 학습 · 12-18 00:10 리더보드 확인) — 상점·퀘스트에 <b>무료 2배 XP 부스트 없음</b> 확인(보석 0소모 · 462 그대로). '
          '브리프 시작점 <b>유닛 104</b>(<code>/lesson/unit/929/test</code>)부터 순서대로 <b>3회 완주</b>(+150 XP): '
          '① <b>유닛 104</b>(<b>완벽한 레슨</b> · 오답 0) → ② <b>유닛 105</b>(<code>/lesson/unit/930/test</code>) → ③ <b>유닛 106</b>(<code>/931/test</code> · 유닛 106 잠금 해제 · 영어 점수 <b>125</b>로 상승). '
          '④ <b>유닛 107</b>(<code>/932/test</code>)은 오답이 쌓여 <b>잠금 해제 실패</b>(XP 없음 · 재도전 가능 · 다음 회차 시작점). '
          '22시 회차 오답 메모: «가족 소유의 기업을 지원할 수 있어 기뻐요»(I’m glad I can → <b>I’m happy to be able to</b>) · '
          '«제임스는 이 스프레드시트를 놀라울 만큼 잘 작성했다»(surprisingly good job → <b>amazing job</b>) · '
          '«차려입고 말고는 네 선택이에요»(<b>말고는</b> 타일) · «그런 사소한 일은 건너뛰었어»(it) · '
          '«우리 나가는 게 나아, 아니면 집에 있는 게 나아?»(<b>Would you rather we went out or stayed in?</b>) · '
          '«Let’s not go in this evening»(in) · «I would rather we go out at home»(go out). '
          '배운 요령: 타일형에서 답을 고를 때 <b>«…고 말고는»</b>처럼 보조 타일이 끼는 표현이 있으니 남은 타일 조합을 먼저 확인하고, '
          '영작은 Duolingo 정답 문장을 그대로 살려(<b>happy to · amazing job · serving as the fourteenth president</b>) 간결하게 쓰는 편이 안전해요. '
          '12-18 00:10 리더보드 확인 결과 <b>2위 10,438 XP</b>(21:46 10,288 → <b>+150</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 19,517(<b>-9,079</b> · 18,126 → +1,391) · 3위 <b>MTD</b> 5,912(<b>+4,526</b> · 변동 없음) · '
          '4위 <b>Lena Filyanova</b> 4,783 · 5위 <b>shizuka</b> 3,203 · 6위 조성호 1,663 · 7위 けっけ 1,560 · 8위 Yıldız 1,143 · 9위 Kei 532 · 10위 sumaiya mahdia 485'
          '(마감 12-20 19:00 · <b>2일</b> 남음 · 상위 10위 준결승). <b>823일 연속</b> · <b>보석 462</b>(결제 0) · 하트 <b>4/5</b>. '
          '점프 뒤 <code>/courses</code>에서 <b>일본어 카드</b>를 눌러 <b>일본어 코스 복귀 확인</b>(섹션 8 유닛 199 · 사이드바 「문자」). '
          '다음 후보 <b>섹션 8 유닛 107</b>(<code>/lesson/unit/932/test</code>) 재도전 → 유닛 108(<code>/933/test</code>) · 유닛 109(<code>/934/test</code>) 점프도 열려 있음. 리더보드 <code>downloads/duolingo/2026-12-17/리더보드_2200.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-17 21:20 추가 집중 회차</b>', detail + '        <p class="note">🆕 <b>12-17 21:20 추가 집중 회차</b>')

# 7) 리더보드 표 막대 폭 (10,438 / 19,517 = 53.5%)
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:57%"></i></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:54%"></i></div>''')

# 8) STATUS_VER
rep("var STATUS_VER = '20261217_2146';", "var STATUS_VER = '20261217_2200';")

io.open(P, 'w', encoding='utf-8').write(s)
print('before:', before, '-> after:', after)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('10,438:', s.count('10,438'), '| 19,517:', s.count('19,517'), '| -9,079:', s.count('-9,079'), '| +4,526:', s.count('+4,526'))
print('leftover 10,288:', s.count('10,288'), '| 18,126:', s.count('18,126'))
