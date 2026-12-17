#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-17 17:35 리더보드 확인
# 토너먼트 2위 9,069 XP (17시 회차 영어 점프 4회 +200 XP 정상 반영 확인), 3위 MTD 5,912(+3,157)
import io, re

P = 'index.html'
s = io.open(P, encoding='utf-8').read()
miss = []

def cut(start_marker, label):
    """start_marker 로 시작하는 블록을 </p> 까지 잘라 placeholder 로 바꾸고 본문 반환"""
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

# ── 1) 손대지 않고 보존할 과거 블록 (16:00 회차) ──────────────────────
keep16row  = cut('<p class="chk-li"><span class="mu">16:00 회차', 'KEEP16ROW')
keep16note = cut('<p class="note">🆕 <b>12-17 16:00 정기 회차</b>', 'KEEP16NOTE')

# ── 2) 새로 쓸 블록은 먼저 떼어내고 나중에 삽입 ─────────────────────
cut('<p class="chk-li"><span class="mu">17:00 회차', 'ROW17')
cut('<p class="note">🆕 <b>12-17 17:00 정기 회차</b>', 'NOTE17')
cut('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>', 'CORE')

# ── 3) 전역 치환 (현재 상태값) ──────────────────────────────────────
before = s.count('8,854')
s = s.replace('8,854 XP', '9,069 XP').replace('8,854', '9,069')
s = s.replace('-8,888', '-8,673').replace('+3,776', '+3,157').replace('8,888 차', '8,673 차')
s = s.replace('12-17 16:29 확인', '12-17 17:35 확인')
s = s.replace('12.17 16:29', '12.17 17:35')
s = s.replace('16:29 확인', '17:35 확인')
s = s.replace('12-17 16:29', '12-17 17:35')
s = s.replace('16:29 기준', '17:35 기준')
print('global 8,854 replaced:', before)

# ── 4) 리더보드 카드: 막대 폭·4위·8위·10/11위 ────────────────────────
s = s.replace('<div class="bar"><i style="width:50%"></i></div>', '<div class="bar"><i style="width:51%"></i></div>')
s = s.replace('<div class="bar"><i style="width:29%"></i></div>', '<div class="bar"><i style="width:33%"></i></div>')
s = s.replace('<div class="xp">4,733<small>XP</small></div>', '<div class="xp">4,783<small>XP</small></div>')

old8 = ('<div class="nm">Yıldız</div>\n'
        '              <div class="bar"><i style="width:4%"></i></div>\n'
        '            </div>\n'
        '            <div class="xp">705<small>XP</small></div>')
new8 = ('<div class="nm">Yıldız</div>\n'
        '              <div class="bar"><i style="width:6%"></i></div>\n'
        '            </div>\n'
        '            <div class="xp">1,143<small>XP</small></div>')
if old8 in s:
    s = s.replace(old8, new8, 1)
else:
    miss.append(('lb8',))

old10 = ('<div class="rk">10</div>\n'
         '            <div class="who">\n'
         '              <div class="nm">sumaiya mahdia · 준결승 마지노선</div>\n'
         '              <div class="bar"><i style="width:3%"></i></div>\n'
         '            </div>\n'
         '            <div class="xp">445<small>XP</small></div>')
new10 = ('<div class="rk">10</div>\n'
         '            <div class="who">\n'
         '              <div class="nm">Jenny He · 준결승 마지노선</div>\n'
         '              <div class="bar"><i style="width:3%"></i></div>\n'
         '            </div>\n'
         '            <div class="xp">482<small>XP</small></div>\n'
         '          </div>\n'
         '          <div class="lb-row">\n'
         '            <div class="rk">11</div>\n'
         '            <div class="who">\n'
         '              <div class="nm">sumaiya mahdia</div>\n'
         '              <div class="bar"><i style="width:3%"></i></div>\n'
         '            </div>\n'
         '            <div class="xp">445<small>XP</small></div>')
if old10 in s:
    s = s.replace(old10, new10, 1)
else:
    miss.append(('lb10',))

# ── 5) 듀오링고 탭 히어로 하트 4/5 -> 5/5 ───────────────────────────
s = s.replace('<span class="chip p"><i></i>하트 4/5</span>', '<span class="chip p"><i></i>하트 5/5</span>', 1)

# ── 6) STATUS_VER ─────────────────────────────────────────────────
s = s.replace("var STATUS_VER = '20261217_1721';", "var STATUS_VER = '20261217_1735';", 1)

# ── 7) 새 블록 삽입 ───────────────────────────────────────────────
put('CORE',
 '<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 17:35 확인 <b>토너먼트 2위 · 9,069 XP</b>'
 '(10:00 7,626 → 하루 <b>+1,443</b> · 16:29 8,854 → <b>+215</b> = 17시 회차 <b>영어 점프 4회 완주 200 XP</b>가 리더보드에 <b>정상 반영</b>) · '
 '1위와 <b>-8,673</b> · 3위와 <b>+3,157</b>예요. 3위 MTD가 5,078 → <b>5,912</b>(+834), 4위 Lena Filyanova 4,783까지 붙었지만 '
 '2위 자리는 안전해요. 목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 3일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
 '보석은 <b>462개 그대로</b>(결제 0)예요. <b>823일 연속</b> · 하트 <b>5/5</b> · 점프 뒤 <b>일본어 코스 복귀</b>도 확인했어요. '
 '다음 18시 회차는 <b>섹션 8 유닛 78</b>(<code>/lesson/unit/903/test</code>)부터 이어가요.</p>')

put('ROW17',
 '<p class="chk-li"><span class="mu">17:00 회차: 영어 점프 테스트 <b>4회 완주</b> — 섹션 8 <b>유닛 74·75·76·77</b> 구간 점프'
 '(<code>/899</code>·<code>/900</code>·<code>/901</code>·<code>/902/test</code>)로 각 50 XP 표시 → 리더보드에 <b>+200 XP 정상 반영 확인</b>'
 '(16:29 8,854 → <b>17:35 9,069</b>). 이어서 <b>유닛 78</b>(<code>/903/test</code>) 문항 도중 <b>크레딧 소진</b>으로 회차 중단'
 '(XP 미지급 · 유닛 78 잠금 유지) · 보석 462 그대로 · 하트 5/5 · 823일 · 점프 후 <b>일본어 코스 복귀 확인</b></span></p>')

put('NOTE17',
 '<p class="note">🆕 <b>12-17 17:00 정기 회차</b>(17:02~17:21 학습 · 17:35 리더보드 확인) — 상점·퀘스트에 무료 2배 XP 부스트 없음 확인(보석 0소모). '
 '영어 코스 <b>점프 테스트 4회 완주</b>: 섹션 8 <b>유닛 74</b>(<code>/lesson/unit/899/test</code>) · <b>유닛 75</b>(<code>/900/test</code>) · '
 '<b>유닛 76</b>(<code>/901/test</code>) · <b>유닛 77</b>(<code>/902/test</code>) — 회차마다 50 XP 표시. 이어서 <b>유닛 78</b>(<code>/903/test</code>)을 '
 '진행하던 중 <b>사용 크레딧이 소진</b>되어 회차가 중단됐어요(XP 미지급 · 유닛 78 잠금 유지 · 하트 차감 없음). '
 '점프 뒤 <code>/courses</code>에서 <b>일본어 카드</b>를 눌러 <b>일본어 코스 복귀 확인</b>(섹션 8 유닛 199 · 사이드바 「문자」). '
 '17:35 리더보드 확인 결과 <b>2위 9,069 XP</b>(16:29 8,854 → <b>+215</b> — 점프 4회 200 + 보너스 15, <b>4회 모두 정상 반영</b>) · '
 '1위 <b>Margo Bog минхоша and Lixx</b> 17,742(<b>-8,673</b> · 12-16 18:32 이후 변동 없음) · <b>3위 MTD 5,912</b>(<b>+3,157</b> · 5,078에서 <b>+834</b>) · '
 '<b>4위 Lena Filyanova 4,783</b>(4,733 → +50) · 5위 <b>shizuka</b> 2,840 · 6위 <b>けっけ</b> 1,560 · 7위 조성호 1,361 · 8위 Yıldız <b>1,143</b> · '
 '9위 Kei 532 · <b>10위 Jenny He 482</b> · 11위 sumaiya mahdia 445 · 12위 Janice 157 · 13위 cuevas 154 · 14위 Sneha Dey 150 · 15위 naorion 138'
 '(마감 12-20 19:00 · <b>3일</b> 남음 · 상위 10위 준결승). <b>823일 연속 스트릭</b> · <b>보석 462</b>(결제 0) · 하트 <b>5/5</b>. '
 '다음 18시 회차는 <b>섹션 8 유닛 78</b>(<code>/lesson/unit/903/test</code>)부터 이어가요. '
 '리더보드 <code>downloads/duolingo/2026-12-17/리더보드_1700.png</code>.</p>')

# ── 8) 보존 블록 되돌리기 ──────────────────────────────────────────
put('KEEP16NOTE', keep16note or '')
put('KEEP16ROW',  keep16row or '')

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss), miss)
print(re.search(r"var STATUS_VER = '[^']*'", s).group(0))
print('9,069 count:', s.count('9,069'), '| 8,854 count:', s.count('8,854'))
print('17:35 count:', s.count('17:35'), '| 16:29 count:', s.count('16:29'))
print('@@ left:', s.count('@@'))
