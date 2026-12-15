#!/usr/bin/env python3
# 다실 오피스 동기화 — 2026-12-15 12:00 듀오링고 회차 (12:34 리더보드 확인)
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

STAMP_SHORT = '12.15 12:35'
STAMP_LONG = '2026.12.15 12:35'

# ── 1) 헤더·버전 ───────────────────────────────────────────
rep('SNAPSHOT · 12.15 09:58', 'SNAPSHOT · ' + STAMP_SHORT)
rep("var STATUS_VER = '20261215_0958';", "var STATUS_VER = '20261215_1235';")
s = s.replace('2026.12.15 09:58 기준', STAMP_LONG + ' 기준')
rep('<span>5개 방 · 12.15 09:58 기준</span>', '<span>5개 방 · ' + STAMP_SHORT + ' 기준</span>')

# ── 2) 히어로 칩·카드 ─────────────────────────────────────
rep('<span class="chip p"><i></i>토너먼트 2위 · 4,807 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 5,221 XP</span>', 2)
rep('<div class="m">12-15 09:58 확인 <b>토너먼트 2위</b> · 4,807 XP<br>1위 Margo Bog 13,100(<b>-8,293</b>) · 3위 Lena Filyanova 1,265(<b>+3,542</b>) · 하트 4/5 · 보석 434 · 821일</div>',
    '<div class="m">12-15 12:34 확인 <b>토너먼트 2위</b> · 5,221 XP<br>1위 Margo Bog 13,100(<b>-7,879</b>) · 3위 Lena Filyanova 1,265(<b>+3,956</b>) · 하트 3/5 · 보석 443 · 821일</div>')

between('🦉 <b>오늘의 핵심</b> · 09:58 확인', '</p>',
        '🦉 <b>오늘의 핵심</b> · 12:34 확인 <b>토너먼트 2위 · 5,221 XP</b>(09:58 4,807 → <b>+414</b>, 12시 회차 영어 점프 <b>7회</b> 완주)이고 1위와 <b>-7,879</b> · 3위와 <b>+3,956</b>이에요. 1위(Margo 13,100)는 04:15 이후 <b>8시간 넘게 그대로</b>예요 — 12-20 19:00 마감까지 5일, 이번 주 1위 탈환은 사실상 어려워 <b>2위·상위 10위 준결승 사수</b>가 목표예요. <b>821일 연속 · 보석 443</b>(결제 0) · 하트 <b>3/5</b>. 점프 테스트는 <b>보석 0 · +50 XP</b>로 계속 돌릴 수 있고, 다음은 <b>섹션 8 유닛 6 점프</b>(<code>/lesson/unit/831/test</code> 예상)예요.')

# ── 3) 상단 kv 칩 ────────────────────────────────────────
rep('<span>토너먼트 2위 · 4,807 XP</span>', '<span>토너먼트 2위 · 5,221 XP</span>')
rep('<span>하트 4/5 · 12-20 마감</span>', '<span>하트 3/5 · 12-20 마감</span>')

# ── 4) 점검 요약 헤더·듀오 칸 ────────────────────────────
rep('<small>12.15 09:58 · 토너먼트 2위 4,807 XP · 821일 · 하트 4/5</small>',
    '<small>12.15 12:35 · 토너먼트 2위 5,221 XP · 821일 · 하트 3/5</small>')
rep('<div class="chk-duo"><b>2위</b><span>4,807 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>5,221 XP</span></div>')
rep('<p class="chk-li"><span class="mu">09:00 회차: 영어 점프 테스트 4회 완주',
    '<p class="chk-li"><span class="mu">12:00 회차: 영어 점프 테스트 7회 완주(+350 XP — 섹션 7 유닛 14·15 · 섹션 8 점프 · 섹션 8 유닛 2·3·4·5) · 보석 443 그대로(결제 0) · 하트 3/5 · 2위 5,221 XP(+414) · 다음은 섹션 8 유닛 6</span></p>\n            <p class="chk-li"><span class="mu">09:00 회차: 영어 점프 테스트 4회 완주')

# ── 5) 우편함 말풍선·방 설명 ────────────────────────────
rep('<span class="t">🦉 토너먼트 2위 · 4,807 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 5,221 XP!</span>')
rep('<span class="desc">821일 연속 · 토너먼트 2위 4,807 XP · 1위와 -8,293</span>',
    '<span class="desc">821일 연속 · 토너먼트 2위 5,221 XP · 1위와 -7,879</span>')
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 4,807 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 5,221 XP</div>')
rep('<span class="chip p"><i></i>하트 4/5</span>', '<span class="chip p"><i></i>하트 3/5</span>')

# ── 6) 듀오링고 탭 ───────────────────────────────────────
rep('<div class="head-note">2위 · 4,807 XP 🦉</div>', '<div class="head-note">2위 · 5,221 XP 🦉</div>')
rep('현재 <b>2위 4,807 XP</b>(1위 Margo Bog 13,100와 <b>-8,293</b>, 3위 Lena Filyanova 1,265와 <b>+3,542</b>)',
    '현재 <b>2위 5,221 XP</b>(1위 Margo Bog 13,100와 <b>-7,879</b>, 3위 Lena Filyanova 1,265와 <b>+3,956</b>)')
rep('<div class="xp">4,807<small>XP</small></div>', '<div class="xp">5,221<small>XP</small></div>')
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 434개 · 토너먼트 2위 4,807 XP · 12-15 09:58 기준</p>',
    '<p class="foot">무료 계정 · 하트 3/5 · 보석 443개 · 토너먼트 2위 5,221 XP · 12-15 12:35 기준</p>')

# 리더보드 행 (3~10위 실제 순위로 교체)
start = s.find('<div class="lb">')
end = s.find('</div>\n        </div>', start)
if start > 0 and end > start:
    rows = [
        ('1', 'Margo Bog минхоша and Lixx', 100, '13,100', False),
        ('2', '다율', 40, '5,221', True),
        ('3', 'Lena Filyanova', 10, '1,265', False),
        ('4', 'MTD', 9, '1,235', False),
        ('5', 'けっけ', 8, '1,101', False),
        ('6', 'shizuka', 7, '974', False),
        ('7', '조성호', 7, '948', False),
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
NEW_NOTE = ('<p class="note">🆕 <b>12-15 12:00 정기 회차</b>(12:02~12:32) — <b>영어 점프 테스트</b>를 <b>보석 0개</b>로 <b>7회</b> 완주했어요(+350 XP). '
            '<code>/lesson/unit/659/test</code>(<b>섹션 7 유닛 14</b>) · <code>/lesson/unit/660/test</code>(<b>유닛 15</b>) · '
            '<code>/lesson/section/8/test</code>(<b>섹션 8 점프</b> — 섹션 8 통째로 잠금 해제) · <code>/lesson/unit/827/test</code>(<b>섹션 8 유닛 2</b>) · '
            '<code>/lesson/unit/828/test</code>(<b>유닛 3</b>) · <code>/lesson/unit/829/test</code>(<b>유닛 4</b>) · <code>/lesson/unit/830/test</code>(<b>유닛 5</b>). '
            '12:34 리더보드 확인 결과 <b>2위 5,221 XP</b>(09:58 4,807 → <b>+414</b> — 09:58 이후 64 XP + 이번 350 XP) · '
            '1위 <b>Margo Bog минхоша and Lixx</b> 13,100(<b>-7,879</b>, 04:15 이후 변화 없음) · 3위 <b>Lena Filyanova</b> 1,265(<b>+3,956</b>) · '
            '4위 MTD 1,235 · 5위 けっけ 1,101 · 6위 shizuka 974 · 7위 조성호 948 · 10위 Yıldız 198(<b>5일 남음</b>). '
            '<b>보석 443 그대로</b>(결제 0) · <b>821일 연속 스트릭</b> · 하트 <b>3/5</b> · 오늘의 퀘스트 3종 모두 완료. '
            '<b>웹 장애</b>: 유닛 15·유닛 5 테스트 마지막 「계속하기」가 로딩으로 굳었지만 <b>XP는 서버에 반영</b>(리더보드 숫자로 확인). '
            '이번 회차 영작·조립 확인분(감점 요인): «그렇게 말할 <b>의사는</b> 없어!»(어순) · «<b>마음에 드실</b> 뿐만 아니라 아이들도 좋아할 거예요»(«무척» 넣으면 오답) · '
            '«청소도 할 뿐만 아니라 <b>향도</b> 좋아요»(«your toilet» 대신 «the toilet») · «Not only is it unique, but its <b>quality is</b> also excellent» · '
            '«Now, that&#39;s a <b>great</b> price!»(«really good price» 오답) · «<b>Both</b> you and your kids will love it»(«really like it» 오답) · '
            '«No one with <b>dirty</b> toenails has <b>ever</b> succeeded in life». '
            '리더보드 <code>downloads/duolingo/2026-12-15/리더보드_1200.png</code>.</p>\n        ')
rep('<p class="note">🆕 <b>12-15 09:00 정기 회차</b>', NEW_NOTE + '<p class="note">🆕 <b>12-15 09:00 정기 회차</b>')

# ── 8) 셋톡/팀 카드 ─────────────────────────────────────
rep('<li><b>@꿍이</b> — <b>12-15 09:58 확인 토너먼트 2위 4,807 XP</b>',
    '<li><b>@꿍이</b> — <b>12-15 12:34 확인 토너먼트 2위 5,221 XP</b>')
rep('(09:00~09:47 영어 점프 테스트 <b>4회</b> 완주 · 섹션 7 유닛 8·10·11·13 · 각 +50) · <b>821일 연속 스트릭</b> · 1위 13,100(<b>-8,293</b>) · 3위 Lena Filyanova 1,265(<b>+3,542</b>) · 보석 <b>434</b>(결제 0) · 하트 <b>4/5</b>',
    '(12:02~12:32 영어 점프 테스트 <b>7회</b> 완주 · 섹션 7 유닛 14·15 + 섹션 8 · 각 +50) · <b>821일 연속 스트릭</b> · 1위 13,100(<b>-7,879</b>) · 3위 Lena Filyanova 1,265(<b>+3,956</b>) · 보석 <b>443</b>(결제 0) · 하트 <b>3/5</b>')

# ── 9) 우편함 로테이션 문구 ─────────────────────────────
rep("['owl', '821일 연속 스트릭! 토너먼트는 2위 4,807 XP · 3위와 +3,542 · 보석 434 🦉', 42],",
    "['owl', '821일 연속 스트릭! 토너먼트는 2위 5,221 XP · 3위와 +3,956 · 보석 443 🦉', 42],")

io.open(P, 'w', encoding='utf-8').write(s)
print('changed:', s != orig)
print('missing:', len(miss))
for m in miss:
    print('  MISS', m)
