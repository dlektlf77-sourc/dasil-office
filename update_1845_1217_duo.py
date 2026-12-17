#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-17 18:45 리더보드 확인
# 토너먼트 2위 9,324 XP (18시 회차 영어 점프 5회 +250 XP·무료 연습 +5 XP 반영), 1위 17,751(-8,427), 3위 5,912(+3,412)
import io, re

P = 'index.html'
s = io.open(P, encoding='utf-8').read()
miss = []

def cut(start_marker, label):
    global s
    i = s.find(start_marker)
    if i == -1:
        miss.append(('cut:' + label,)); return None
    j = s.find('</p>', i)
    if j == -1:
        miss.append(('cutend:' + label,)); return None
    body = s[i:j+4]
    s = s[:i] + '@@%s@@' % label + s[j+4:]
    return body

def put(label, new):
    global s
    if '@@%s@@' % label not in s:
        miss.append(('put:' + label,)); return
    s = s.replace('@@%s@@' % label, new, 1)

# ── 1) 오늘의 핵심 블록은 새로 쓸 것 ────────────────────────────────
cut('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>', 'CORE')

# ── 2) 전역 치환 (현재 상태값) ──────────────────────────────────────
print('9,069 count before:', s.count('9,069'))
s = s.replace('9,069', '9,324')
s = s.replace('17,742', '17,751')
s = s.replace('-8,673', '-8,427')
s = s.replace('+3,157', '+3,412')
s = s.replace('8,673 차', '8,427 차')
s = s.replace('17:35 확인', '18:45 확인')
s = s.replace('12.17 17:35', '12.17 18:45')
s = s.replace('12-17 17:35', '12-17 18:45')
s = s.replace('2026-12-17 17:35 기준', '2026-12-17 18:45 기준')

# 과거 기록(17:00 회차)의 실제 값은 되돌린다
s = s.replace('17:35 리더보드 확인 결과 <b>2위 9,324 XP</b>(16:29 8,854 → <b>+215</b>',
              '17:35 리더보드 확인 결과 <b>2위 9,069 XP</b>(16:29 8,854 → <b>+215</b>')
s = s.replace('(16:29 8,854 → <b>17:35 9,324</b>)', '(16:29 8,854 → <b>17:35 9,069</b>)')

# ── 3) 리더보드 카드 막대 폭 ───────────────────────────────────────
s = s.replace('<div class="bar"><i style="width:51%"></i></div>',
              '<div class="bar"><i style="width:53%"></i></div>')

# ── 4) STATUS_VER ────────────────────────────────────────────────
s = re.sub(r"var STATUS_VER = '[^']*';", "var STATUS_VER = '20261217_1845';", s, count=1)

# ── 5) 새 블록 삽입 (오늘의 핵심) ─────────────────────────────────
put('CORE',
 '<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 18:45 확인 <b>토너먼트 2위 · 9,324 XP</b>'
 '(10:00 7,626 → 하루 <b>+1,698</b> · 17:35 9,069 → <b>+255</b> = 18시 회차 <b>영어 점프 5회 완주 250 XP + 무료 연습 5 XP</b> 정상 반영) · '
 '1위와 <b>-8,427</b> · 3위와 <b>+3,412</b>예요. 3위 MTD 5,912 그대로 · 4위 Lena Filyanova 4,783 · 5위 shizuka 2,840이에요. '
 '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 3일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
 '보석은 <b>462개 그대로</b>(결제 0)예요. <b>823일 연속</b> · 하트 <b>5/5</b> · 점프 뒤 <b>일본어 코스 복귀</b>도 확인했어요. '
 '다음 19시 회차는 <b>섹션 8 유닛 83</b>(<code>/lesson/unit/908/test</code>)부터 이어가요.</p>')

# ── 6) 18:00 회차 행 삽입 (17:00 회차 행 앞) ──────────────────────
anchor_row = '<p class="chk-li"><span class="mu">17:00 회차'
new_row = ('<p class="chk-li"><span class="mu">18:00 회차: 영어 점프 테스트 <b>5회 완주</b> — 섹션 8 <b>유닛 78·79·80·81·82</b> 잠금 해제'
 '(<code>/903</code>·<code>/904</code>·<code>/905</code>·<code>/906</code>·<code>/907/test</code>)로 각 50 XP → 리더보드에 <b>+250 XP 반영</b>'
 '(17:35 9,069 → <b>18:45 9,324</b> · 무료 연습 +5 포함 +255). 첫 시도(유닛 78)는 오답 5개로 하트 0 → 중단(XP 0 · 잠금 유지) 후 '
 '<code>/practice</code> 17문항 만점으로 <b>하트 5/5 회복(+5 XP)</b>, 재도전 유닛 78 오답 2 · 유닛 79·80 <b>완벽한 레슨</b> · '
 '81 오답 1 · 82 오답 2 · 보석 462 그대로 · 하트 5/5 · 823일 · 점프 후 <b>일본어 코스 복귀 확인</b></span></p>\n            ')
if anchor_row in s:
    s = s.replace(anchor_row, new_row + anchor_row, 1)
else:
    miss.append(('row18',))

# ── 7) 18:00 회차 노트 삽입 (17:00 노트 앞) ──────────────────────
anchor_note = '<p class="note">🆕 <b>12-17 17:00 정기 회차</b>'
new_note = ('<p class="note">🆕 <b>12-17 18:00 정기 회차</b>(18:02~18:45 학습 · 18:45 리더보드 확인) — 상점·퀘스트에 무료 2배 XP 부스트 없음 확인(보석 0소모). '
 '영어 코스 <b>점프 테스트 5회 완주</b>: 섹션 8 <b>유닛 78</b>(<code>/lesson/unit/903/test</code>) · <b>유닛 79</b>(<code>/904/test</code>) · '
 '<b>유닛 80</b>(<code>/905/test</code>) · <b>유닛 81</b>(<code>/906/test</code>) · <b>유닛 82</b>(<code>/907/test</code>) — 회차마다 50 XP 표시. '
 '첫 유닛 78 도전은 오답 5개로 하트가 0이 되어 중단(XP 0 · 잠금 유지)됐고, <code>/practice</code> 무료 연습을 17문항 만점으로 마쳐 '
 '<b>하트 5/5 회복 + 5 XP</b>를 얻은 뒤 유닛 78에 재도전해 통과했어요(오답 2). 유닛 79·80은 <b>완벽한 레슨</b>, 유닛 81 오답 1, 유닛 82 오답 2. '
 '점프 뒤 <code>/courses</code>에서 <b>일본어 카드</b>를 눌러 <b>일본어 코스 복귀 확인</b>(섹션 8 유닛 199 · 사이드바 「문자」). '
 '18:45 리더보드 확인 결과 <b>2위 9,324 XP</b>(17:35 9,069 → <b>+255</b> = 점프 5회 250 + 무료 연습 5, <b>정상 반영</b>) · '
 '1위 <b>Margo Bog минхоша and Lixx</b> 17,751(<b>-8,427</b> · 17,742 → +9) · <b>3위 MTD 5,912</b>(<b>+3,412</b> · 변동 없음) · '
 '<b>4위 Lena Filyanova 4,783</b> · 5위 <b>shizuka</b> 2,840 · 6위 <b>けっけ</b> 1,560 · 7위 조성호 1,361 · 8위 Yıldız 1,143 · '
 '9위 Kei 532 · <b>10위 Jenny He 482</b> · 11위 sumaiya mahdia 445 · 12위 Janice 157 · 13위 cuevas 154 · 14위 Sneha Dey 150 · 15위 naorion 138'
 '(마감 12-20 19:00 · <b>3일</b> 남음 · 상위 10위 준결승). <b>823일 연속 스트릭</b> · <b>보석 462</b>(결제 0) · 하트 <b>5/5</b>. '
 '다음 19시 회차는 <b>섹션 8 유닛 83</b>(<code>/lesson/unit/908/test</code>)부터 이어가요. '
 '리더보드 <code>downloads/duolingo/2026-12-17/리더보드_1800.png</code>.</p>\n        ')
if anchor_note in s:
    s = s.replace(anchor_note, new_note + anchor_note, 1)
else:
    miss.append(('note18',))

# ── 8) 체크리스트 아래 '다음 18시 회차는 유닛 78' 문구 갱신 ────────
s = s.replace('<b>다음 18시 회차는 섹션 8 유닛 78 구간 점프</b>', '<b>다음 19시 회차는 섹션 8 유닛 83 구간 점프</b>')

# ── 9) 셋톡 최근 요약 머리에 새 항목 추가 ─────────────────────────
anchor_li = '<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span>'
i = s.find(anchor_li)
if i != -1:
    j = s.find('<ul>', i)
    k = s.find('<li>', j)
    if k != -1:
        newli = ('<li><b>@꿍이</b> — <b>12-17 18:45 확인 토너먼트 2위 9,324 XP</b>(18시 회차 영어 점프 5회 완주 +250 XP · 무료 연습 +5 XP 리더보드 반영 확인 · 17시 9,069 → +255) · '
                 '1위 17,751(<b>-8,427</b>) · 3위 MTD 5,912(<b>+3,412</b>) · 4위 Lena 4,783 · 보석 <b>462</b>(2배 XP 부스트 웹 상점에 없음) · 하트 <b>5/5</b> · '
                 '<b>823일</b> · 18시 회차는 유닛 78·79·80·81·82 점프(유닛 78 첫 도전은 하트 0으로 중단 → 연습 후 재도전 통과) · 일본어 코스 복귀 확인 · '
                 '다음 19시 회차는 유닛 83(/lesson/unit/908/test) 구간 점프</li>\n            ')
        s = s[:k] + newli + s[k:]
    else:
        miss.append(('li18',))
else:
    miss.append(('seth1',))

# ── 10) STATUS_VER 확인 ───────────────────────────────────────────
io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss), miss)
print(re.search(r"var STATUS_VER = '[^']*'", s).group(0))
print('9,324 count:', s.count('9,324'), '| 9,069 count:', s.count('9,069'))
print('18:45 count:', s.count('18:45'), '| 17:35 count:', s.count('17:35'))
print('@@ left:', s.count('@@'))
