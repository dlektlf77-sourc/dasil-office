#!/usr/bin/env python3
# 다실 오피스 동기화 — 2026-12-15 15:00 듀오링고 회차 마감 확인 (15:49 리더보드 확인)
import io

P = 'index.html'
s = io.open(P, encoding='utf-8').read()
orig = s
miss = []

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n < count:
        miss.append(old[:70])
        return False
    s = s.replace(old, new, count)
    return True

def between(a, b, new):
    global s
    i = s.find(a)
    j = s.find(b, i + 1) if i >= 0 else -1
    if i < 0 or j < 0:
        miss.append('between:' + a[:50])
        return False
    s = s[:i] + new + s[j:]
    return True

STAMP_SHORT = '12.15 15:50'
STAMP_LONG = '2026.12.15 15:50'

# ── 1) 헤더·버전 ───────────────────────────────────────────
rep('SNAPSHOT · 12.15 12:35', 'SNAPSHOT · ' + STAMP_SHORT)
rep("var STATUS_VER = '20261215_1235';", "var STATUS_VER = '20261215_1550';")
s = s.replace('2026.12.15 12:35 기준', STAMP_LONG + ' 기준')
rep('<span>5개 방 · 12.15 12:35 기준</span>', '<span>5개 방 · ' + STAMP_SHORT + ' 기준</span>')

# ── 2) 히어로 칩·카드 ─────────────────────────────────────
rep('<span class="chip p"><i></i>토너먼트 2위 · 5,221 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 5,539 XP</span>', 2)
rep('<div class="m">12-15 12:34 확인 <b>토너먼트 2위</b> · 5,221 XP<br>1위 Margo Bog 13,100(<b>-7,879</b>) · 3위 Lena Filyanova 1,265(<b>+3,956</b>) · 하트 3/5 · 보석 443 · 821일</div>',
    '<div class="m">12-15 15:49 확인 <b>토너먼트 2위</b> · 5,539 XP<br>1위 Margo Bog 13,110(<b>-7,571</b>) · 3위 Lena Filyanova 1,265(<b>+4,274</b>) · 하트 4/5 · 보석 443 · 821일</div>')

between('🦉 <b>오늘의 핵심</b> · 12:34 확인', '</p>',
        '🦉 <b>오늘의 핵심</b> · 15:49 확인 <b>토너먼트 2위 · 5,539 XP</b>(12:34 5,221 → <b>+318</b>, 15시 회차 영어 점프 <b>6회</b> 완주)이고 1위와 <b>-7,571</b> · 3위와 <b>+4,274</b>예요. 1위(Margo 13,110)는 04:15 이후 <b>거의 그대로</b>(+10)예요 — 12-20 19:00 마감까지 5일, 이번 주 1위 탈환은 사실상 어려워 <b>2위·상위 10위 준결승 사수</b>가 목표예요. <b>821일 연속 · 보석 443</b>(결제 0) · 하트 <b>4/5</b>. 15시 회차는 <b>유닛 12 점프 도중 46분 타임아웃</b> — 다음은 <b>섹션 8 유닛 12 점프</b>예요.')

# ── 3) 상단 kv 칩 ────────────────────────────────────────
rep('<span>토너먼트 2위 · 5,221 XP</span>', '<span>토너먼트 2위 · 5,539 XP</span>')
rep('<span>하트 3/5 · 12-20 마감</span>', '<span>하트 4/5 · 12-20 마감</span>')

# ── 4) 점검 요약 헤더·듀오 칸 ────────────────────────────
rep('<small>12.15 12:35 · 토너먼트 2위 5,221 XP · 821일 · 하트 3/5</small>',
    '<small>12.15 15:50 · 토너먼트 2위 5,539 XP · 821일 · 하트 4/5</small>')
rep('<h3><span class="n">4</span>듀오링고<small>09:00 기준 · 변동 없음</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>15:49 확인</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>5,221 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>5,539 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 13,100(<b>-8,557</b>) · 3위 Lena Filyanova 1,265(<b>+3,278</b>) · 4위 MTD 1,235 · 5위 shizuka 974</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 13,110(<b>-7,571</b>) · 3위 Lena Filyanova 1,265(<b>+4,274</b>) · 4위 MTD 1,235 · 5위 けっけ 1,101</p>')
rep('<p class="chk-li"><b>821일</b> 연속 · 보석 <b>443</b> · 하트 <b>3/5</b>',
    '<p class="chk-li"><b>821일</b> 연속 · 보석 <b>443</b> · 하트 <b>4/5</b>')
rep('<p class="chk-li"><span class="mu">12:00 회차: 영어 점프 테스트 7회 완주',
    '<p class="chk-li"><span class="mu">15:00 회차: 46분 타임아웃 — 영어 점프 테스트 6회 완주(+300 XP — 섹션 8 유닛 6·7·8·9·10·11) · 무료 연습으로 하트 3/5→4/5(+18) · 보석 443 그대로(결제 0) · 2위 5,539 XP(+318) · 유닛 12 점프 도중 중단</span></p>\n            <p class="chk-li"><span class="mu">12:00 회차: 영어 점프 테스트 7회 완주')

# ── 5) 우편함 말풍선·방 설명 ────────────────────────────
rep('<span class="t">🦉 토너먼트 2위 · 5,221 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 5,539 XP!</span>')
rep('<span class="desc">821일 연속 · 토너먼트 2위 5,221 XP · 1위와 -7,879</span>',
    '<span class="desc">821일 연속 · 토너먼트 2위 5,539 XP · 1위와 -7,571</span>')
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 5,221 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 5,539 XP</div>')

# ── 6) 듀오링고 탭 ───────────────────────────────────────
rep('<span class="chip p"><i></i>하트 3/5</span>', '<span class="chip p"><i></i>하트 4/5</span>')
rep('<span class="chip g"><i></i>보석 434</span>', '<span class="chip g"><i></i>보석 443</span>')
rep('<div class="head-note">2위 · 5,221 XP 🦉</div>', '<div class="head-note">2위 · 5,539 XP 🦉</div>')
rep('현재 <b>2위 5,221 XP</b>(1위 Margo Bog 13,100와 <b>-7,879</b>, 3위 Lena Filyanova 1,265와 <b>+3,956</b>)',
    '현재 <b>2위 5,539 XP</b>(1위 Margo Bog 13,110와 <b>-7,571</b>, 3위 Lena Filyanova 1,265와 <b>+4,274</b>)')
rep('<div class="xp">5,221<small>XP</small></div>', '<div class="xp">5,539<small>XP</small></div>')
rep('<p class="foot">무료 계정 · 하트 3/5 · 보석 443개 · 토너먼트 2위 5,221 XP · 12-15 12:35 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 443개 · 토너먼트 2위 5,539 XP · 12-15 15:50 기준</p>')

# 리더보드 행 (실제 순위 그대로)
start = s.find('<div class="lb">')
end = s.find('</div>\n        </div>', start)
if start > 0 and end > start:
    rows = [
        ('1', 'Margo Bog минхоша and Lixx', 100, '13,110', False),
        ('2', '다율', 42, '5,539', True),
        ('3', 'Lena Filyanova', 10, '1,265', False),
        ('4', 'MTD', 9, '1,235', False),
        ('5', 'けっけ', 8, '1,101', False),
        ('6', '조성호', 7, '988', False),
        ('7', 'shizuka', 7, '974', False),
        ('8', 'Kei', 3, '443', False),
        ('9', 'sumaiya mahdia', 2, '223', False),
        ('10', 'Yıldız · 준결승 마지노선', 1, '198', False),
    ]
    parts = ['<div class="lb">\n']
    for rk, nm, pct, xp, me in rows:
        parts.append('          <div class="lb-row%s">\n'
                     '            <div class="rk">%s</div>\n'
                     '            <div class="who">\n'
                     '              <div class="nm">%s</div>\n'
                     '              <div class="bar"><i style="width:%d%%"></i></div>\n'
                     '            </div>\n'
                     '            <div class="xp">%s<small>XP</small></div>\n'
                     '          </div>\n' % (' me' if me else '', rk, nm, pct, xp))
    parts.append('        ')
    s = s[:start] + ''.join(parts) + s[end:]
else:
    miss.append('lb block')

# ── 7) 회차 노트 추가 ───────────────────────────────────
NEW_NOTE = ('<p class="note">🆕 <b>12-15 15:00 정기 회차</b>(15:01~15:47 · 46분 타임아웃) — 이어서 <b>영어 점프 테스트</b>를 <b>보석 0개</b>로 <b>6회</b> 완주했어요(+300 XP — '
            '<b>섹션 8 유닛 6·7·8·9·10·11</b> 점프). 시작 전 <code>/practice</code> 무료 연습으로 하트 <b>3/5→4/5</b>(+18 XP). '
            '15:41 리더보드 <b>2위 5,489 XP</b> → 유닛 11 점프 완주 뒤 15:49 최종 <b>2위 5,539 XP</b>(+318). '
            '<b>유닛 12 점프</b>(반품 환불 문제)를 풀던 중 46분 상한에 걸려 중단됐고, 그 세션의 XP는 없어요 — 다음 회차는 <b>섹션 8 유닛 12 점프</b>부터예요. '
            '최종 확인: 1위 <b>Margo Bog минхоша and Lixx</b> 13,110(<b>-7,571</b>, 12:34 13,100 → <b>+10</b>으로 사실상 정지) · 3위 <b>Lena Filyanova</b> 1,265(<b>+4,274</b>) · '
            '4위 MTD 1,235 · 5위 けっけ 1,101 · 6위 조성호 988 · 7위 shizuka 974 · 8위 Kei 443 · 9위 sumaiya mahdia 223 · 10위 Yıldız 198(마감 12-20 19:00, <b>5일</b>). '
            '<b>보석 443 그대로</b>(결제 0) · <b>821일 연속 스트릭</b> · 하트 <b>4/5</b> · 오늘의 퀘스트 3종 모두 완료. '
            '학습 뒤 <b>일본어 코스로 복귀 확인</b>(/learn 상단 일본어 · 섹션 8 유닛 199 화면). '
            '리더보드 <code>downloads/duolingo/2026-12-15/리더보드_1500.png</code>.</p>\n        ')
rep('<p class="note">🆕 <b>12-15 12:00 정기 회차</b>', NEW_NOTE + '<p class="note">🆕 <b>12-15 12:00 정기 회차</b>')

# ── 8) 셋톡/팀 카드 ─────────────────────────────────────
rep('<li><b>@꿍이</b> — <b>12-15 12:34 확인 토너먼트 2위 5,221 XP</b>',
    '<li><b>@꿍이</b> — <b>12-15 15:49 확인 토너먼트 2위 5,539 XP</b>')
rep('(12:02~12:32 영어 점프 테스트 <b>7회</b> 완주 · 섹션 7 유닛 14·15 + 섹션 8 · 각 +50) · <b>821일 연속 스트릭</b> · 1위 13,100(<b>-7,879</b>) · 3위 Lena Filyanova 1,265(<b>+3,956</b>) · 보석 <b>443</b>(결제 0) · 하트 <b>3/5</b>',
    '(15:01~15:47 영어 점프 테스트 <b>6회</b> 완주 · 섹션 8 유닛 6~11 · 각 +50) · <b>821일 연속 스트릭</b> · 1위 13,110(<b>-7,571</b>) · 3위 Lena Filyanova 1,265(<b>+4,274</b>) · 보석 <b>443</b>(결제 0) · 하트 <b>4/5</b>')
rep('<small>2026-12-15 09:00 기준 · @꿍이 최신</small>', '<small>2026-12-15 15:49 기준 · @꿍이 최신</small>')

# ── 9) 우편함 로테이션 문구 ─────────────────────────────
rep("['owl', '821일 연속 스트릭! 토너먼트는 2위 5,221 XP · 3위와 +3,956 · 보석 443 🦉', 42],",
    "['owl', '821일 연속 스트릭! 토너먼트는 2위 5,539 XP · 3위와 +4,274 · 보석 443 🦉', 42],")

io.open(P, 'w', encoding='utf-8').write(s)
print('changed:', s != orig)
print('missing:', len(miss))
for m in miss:
    print('  MISS', m)
