#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-17 21시(20:50 시작) 듀오링고 회차 (21:09 리더보드 확인)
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


# 1) 히어로 칩 · kv 칩
rep('<span class="chip p"><i></i>토너먼트 2위 · 9,788 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 9,938 XP</span>')
rep('<span>토너먼트 2위 · 9,788 XP</span>', '<span>토너먼트 2위 · 9,938 XP</span>')
rep('<span>하트 4/5 · 12-20 마감</span>', '<span>하트 4/5 · 12-20 마감</span>')

# 2) 대표 카드
rep('<div class="m">12-17 20:30 확인 <b>토너먼트 2위</b> · 9,788 XP<br>1위 Margo Bog 17,751(<b>-7,963</b>) · 3위 MTD 5,912(<b>+3,876</b>) · 하트 4/5 · 보석 462 · 823일</div>',
    '<div class="m">12-17 21:09 확인 <b>토너먼트 2위</b> · 9,938 XP<br>1위 Margo Bog 17,751(<b>-7,813</b>) · 3위 MTD 5,912(<b>+4,026</b>) · 하트 4/5 · 보석 462 · 823일</div>')

# 3) 오늘의 핵심
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 21:09 확인 <b>토너먼트 2위 · 9,938 XP</b>'
            '(20:30 9,788 → <b>+150</b> = 21시 회차 <b>영어 점프 3회 완주 150 XP</b>) · '
            '1위와 <b>-7,813</b> · 3위와 <b>+4,026</b>이예요. 3위 MTD 5,912 · 4위 Lena Filyanova 4,783 · 5위 shizuka 3,203예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 2일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> 보석은 <b>462개 그대로</b>(결제 0)예요. '
            '<b>823일 연속</b> · 하트 <b>4/5</b> · 점프 뒤 <b>일본어 코스 복귀</b>도 확인했어요. 다음 회차는 <b>섹션 8 유닛 95</b>(<code>/lesson/unit/920/test</code>) 점프부터 이어가요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) 점검 요약 머리 · 듀오링고 섹션
rep('<small>12.17 20:30 · 토너먼트 2위 9,788 XP · 823일 · 하트 4/5</small>',
    '<small>12.17 21:09 · 토너먼트 2위 9,938 XP · 823일 · 하트 4/5</small>')
rep('<h3><span class="n">4</span>듀오링고<small>20:30 확인 · 9,788 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>21:09 확인 · 9,938 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>9,788 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>9,938 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 17,751(<b>-7,963</b>) · 3위 MTD 5,912(<b>+3,876</b>) · 4위 Lena Filyanova 4,783 · 5위 shizuka 3,203</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 17,751(<b>-7,813</b>) · 3위 MTD 5,912(<b>+4,026</b>) · 4위 Lena Filyanova 4,783 · 5위 shizuka 3,203</p>')

# 5) 21시 회차 줄 삽입 (20:00 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">20:00 회차: 영어 점프 테스트 <b>5회 완주</b>'
new_line = ('            <p class="chk-li"><span class="mu">21시 회차(20:50 시작): 영어 점프 테스트 <b>3회 완주</b>(+150 XP) — 섹션 8 <b>유닛 92</b>(<code>/lesson/unit/917/test</code>) · '
            '<b>유닛 93</b>(<code>/918/test</code>) · <b>유닛 94</b>(<code>/919/test</code>) 각 50 XP. 유닛 95(<code>/920/test</code>)는 진행 중 마무리 못 함. '
            '무료·보석 2배 XP 부스트 웹 상점 없음(보석 0소모 · 462 그대로) · 823일 · 점프 뒤 <b>일본어 코스 복귀 확인</b></span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('20:00 회차 줄 앵커')

# 6) 우편함 말풍선·방 설명 · 탭
rep('<span class="t">🦉 토너먼트 2위 · 9,788 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 9,938 XP!</span>')
rep('<span class="desc">823일 연속 · 토너먼트 2위 9,788 XP · 1위와 -7,963</span>',
    '<span class="desc">823일 연속 · 토너먼트 2위 9,938 XP · 1위와 -7,813</span>')
rep('<div class="head-note">2위 · 9,788 XP 🦉</div>', '<div class="head-note">2위 · 9,938 XP 🦉</div>')
rep('현재 <b>2위 9,788 XP</b>(1위 Margo Bog 17,751와 <b>-7,963</b>, 3위 MTD 5,912와 <b>+3,876</b>)',
    '현재 <b>2위 9,938 XP</b>(1위 Margo Bog 17,751와 <b>-7,813</b>, 3위 MTD 5,912와 <b>+4,026</b>)')
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 9,788 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 9,938 XP</div>')

# 7) 리더보드 표 (다율 행)
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:55%"></i></div>
            </div>
            <div class="xp">9,788<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:56%"></i></div>
            </div>
            <div class="xp">9,938<small>XP</small></div>''')

# 8) 21시 회차 상세 노트 (20:00 노트 앞에 삽입)
detail = ('        <p class="note">🆕 <b>12-17 21시 회차</b>(20:50 시작 · 21:09 리더보드 확인) — 사용자 요청("얼른해줘")으로 조기 시작. 상점·퀘스트에 <b>무료 2배 XP 부스트 없음</b> 확인(보석 0소모). '
          '영어 코스 <b>점프 테스트</b>를 <b>보석 0개</b>로 <b>3회 완주</b>: <b>섹션 8 유닛 92</b>(<code>/lesson/unit/917/test</code>) · <b>유닛 93</b>(<code>/918/test</code>) · <b>유닛 94</b>(<code>/919/test</code>) — 각 <b>+50 XP</b>, '
          '리더보드에 <b>+150 XP</b> 정상 반영(20:30 9,788 → <b>21:09 9,938</b>). 유닛 95(<code>/920/test</code>)는 회차 시간이 끝나 중도 마무리(다음 회차에서 재도전). '
          '오답 메모: «다들 나를 위한 파티 안 열어도 돼»(어순 — <b>안</b>이 열어도 앞) · «못 하게 막을 수»(어순) · «계속 연락하는 데 서툴러요»(<b>계속</b> 타일 누락) · «성대한 송별회»(<b>big</b>을 huge로) · '
          '«그 끔찍한 연설»(못 하게 어순) · «전화해서 시간 맞출 때»(<b>calls</b>) · «(이사가) 그리 가까워지고 있어서»(coming up). 두 칸 빈칸 문제는 타일 두 개(<b>writing letters</b>)를 넣어야 확인이 열린다. '
          '21:09 리더보드: <b>2위 9,938 XP</b> · 1위 <b>Margo Bog минхоша and Lixx</b> 17,751(<b>-7,813</b> · 변동 없음) · 3위 <b>MTD</b> 5,912(<b>+4,026</b>) · 4위 <b>Lena Filyanova</b> 4,783 · 5위 <b>shizuka</b> 3,203 · '
          '6위 けっけ 1,560 · 7위 조성호 1,483 · 8위 Yıldız 1,143 · 9위 Kei 532 · 10위 sumaiya mahdia 485(마감 12-20 19:00 · 상위 10위 준결승). <b>823일 연속</b> · <b>보석 462</b>(결제 0) · 하트 <b>4/5</b>. '
          '점프 뒤 <code>/courses</code>에서 <b>일본어 코스 복귀 확인</b>(섹션 8 유닛 199). 리더보드 <code>downloads/duolingo/2026-12-17/리더보드_2100.png</code> · <code>리더보드_2130.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-17 20:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-17 20:00 정기 회차</b>')

# 9) 823일 요약 줄의 '다음 회차'
rep('<b>823일</b> 연속 · 보석 <b>462</b>(결제 0) · 하트 <b>4/5</b> · 마감 <b>12-20 19:00</b>(2일 남음 · 상위 10위 준결승) · <b>다음 회차는 섹션 8 유닛 92 구간 점프</b>',
    '<b>823일</b> 연속 · 보석 <b>462</b>(결제 0) · 하트 <b>4/5</b> · 마감 <b>12-20 19:00</b>(2일 남음 · 상위 10위 준결승) · <b>다음 회차는 섹션 8 유닛 95 구간 점프</b>')

# 10) STATUS_VER
rep("var STATUS_VER = '20261217_2030';", "var STATUS_VER = '20261217_2109';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
print('STATUS_VER:', re.search(r"var STATUS_VER = '[^']*'", s).group(0))
print('9,938:', s.count('9,938'), '| 9,788 left:', s.count('9,788'))
print('-7,813:', s.count('-7,813'), '| -7,963 left:', s.count('-7,963'))
print('+4,026:', s.count('+4,026'), '| +3,876 left:', s.count('+3,876'))
