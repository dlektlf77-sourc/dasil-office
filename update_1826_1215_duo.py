#!/usr/bin/env python3
# 다실 오피스 동기화 — 2026-12-15 18:00 듀오링고 회차 (18:26 리더보드 확인)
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

STAMP_SHORT = '12.15 18:26'
STAMP_LONG = '2026.12.15 18:26'

# 1) 헤더·버전·푸터
rep('SNAPSHOT · 12.15 15:50', 'SNAPSHOT · ' + STAMP_SHORT)
rep("var STATUS_VER = '20261215_1550';", "var STATUS_VER = '20261215_1826';")
s = s.replace('2026.12.15 15:50 기준', STAMP_LONG + ' 기준')

# 2) 히어로 칩·대표 카드
rep('<span class="chip p"><i></i>토너먼트 2위 · 5,539 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 5,754 XP</span>', 2)
rep('<div class="m">12-15 15:49 확인 <b>토너먼트 2위</b> · 5,539 XP<br>1위 Margo Bog 13,110(<b>-7,571</b>) · 3위 Lena Filyanova 1,265(<b>+4,274</b>) · 하트 4/5 · 보석 443 · 821일</div>',
    '<div class="m">12-15 18:26 확인 <b>토너먼트 2위</b> · 5,754 XP<br>1위 Margo Bog 13,110(<b>-7,356</b>) · 3위 Lena Filyanova 2,559(<b>+3,195</b>) · 하트 4/5 · 보석 443 · 821일</div>')

between('🦉 <b>오늘의 핵심</b> · 15:49 확인', '</p>',
        '🦉 <b>오늘의 핵심</b> · 18:26 확인 <b>토너먼트 2위 · 5,754 XP</b>(15:49 5,539 → <b>+215</b>, 18시 회차 영어 점프 <b>4회</b> 완주 + 퀘스트 보상 15)이고 1위와 <b>-7,356</b> · 3위와 <b>+3,195</b>예요. 1위(Margo 13,110)는 04:15 이후 <b>줄곧 그대로</b>이고 3위 Lena가 1,265→2,559로 올라왔어요 — 12-20 19:00 마감까지 5일, 이번 주 1위 탈환은 사실상 어려워 <b>2위·상위 10위 준결승 사수</b>가 목표예요. <b>821일 연속 · 보석 443</b>(결제 0) · 하트 <b>4/5</b>. 18시 회차는 <b>유닛 12~15 점프</b>를 완주하며 유닛 16까지 열었어요 — 다음은 <b>섹션 8 유닛 16 점프</b>예요.')

# 3) 상단 kv 칩
rep('<span>토너먼트 2위 · 5,539 XP</span>', '<span>토너먼트 2위 · 5,754 XP</span>')

# 4) 점검 요약
rep('<small>12.15 15:50 · 토너먼트 2위 5,539 XP · 821일 · 하트 4/5</small>',
    '<small>12.15 18:26 · 토너먼트 2위 5,754 XP · 821일 · 하트 4/5</small>')
rep('<h3><span class="n">4</span>듀오링고<small>15:49 확인</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>18:26 확인</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>5,539 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>5,754 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 13,110(<b>-7,571</b>) · 3위 Lena Filyanova 1,265(<b>+4,274</b>) · 4위 MTD 1,235 · 5위 けっけ 1,101</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 13,110(<b>-7,356</b>) · 3위 Lena Filyanova 2,559(<b>+3,195</b>) · 4위 MTD 2,037 · 5위 けっけ 1,101</p>')
rep('<p class="chk-li"><span class="mu">15:00 회차: 46분 타임아웃',
    '<p class="chk-li"><span class="mu">18:00 회차: 영어 점프 테스트 4회 완주(+200 XP — 섹션 8 유닛 12·13·14·15) · 퀘스트 보상 +15 · 보석 443 그대로(결제 0) · 하트 4/5 유지 · 2위 5,754 XP(+215) · 학습 뒤 일본어 코스 복귀 확인</span></p>\n            <p class="chk-li"><span class="mu">15:00 회차: 46분 타임아웃')

# 5) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 5,539 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 5,754 XP!</span>')
rep('<span class="desc">821일 연속 · 토너먼트 2위 5,539 XP · 1위와 -7,571</span>',
    '<span class="desc">821일 연속 · 토너먼트 2위 5,754 XP · 1위와 -7,356</span>')
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 5,539 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 5,754 XP</div>')

# 6) 듀오링고 탭
rep('<div class="head-note">2위 · 5,539 XP 🦉</div>', '<div class="head-note">2위 · 5,754 XP 🦉</div>')
rep('현재 <b>2위 5,539 XP</b>(1위 Margo Bog 13,110와 <b>-7,571</b>, 3위 Lena Filyanova 1,265와 <b>+4,274</b>)',
    '현재 <b>2위 5,754 XP</b>(1위 Margo Bog 13,110와 <b>-7,356</b>, 3위 Lena Filyanova 2,559와 <b>+3,195</b>)')
rep('<div class="xp">5,539<small>XP</small></div>', '<div class="xp">5,754<small>XP</small></div>')
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 443개 · 토너먼트 2위 5,539 XP · 12-15 15:50 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 443개 · 토너먼트 2위 5,754 XP · 12-15 18:26 기준</p>')

# 리더보드 행 (해당 자리만)
rep('''<div class="nm">다율</div>
              <div class="bar"><i style="width:42%"></i></div>
            </div>
            <div class="xp">5,539<small>XP</small></div>''',
    '''<div class="nm">다율</div>
              <div class="bar"><i style="width:44%"></i></div>
            </div>
            <div class="xp">5,754<small>XP</small></div>''')
rep('''<div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:10%"></i></div>
            </div>
            <div class="xp">1,265<small>XP</small></div>''',
    '''<div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:20%"></i></div>
            </div>
            <div class="xp">2,559<small>XP</small></div>''')
rep('''<div class="nm">MTD</div>
              <div class="bar"><i style="width:9%"></i></div>
            </div>
            <div class="xp">1,235<small>XP</small></div>''',
    '''<div class="nm">MTD</div>
              <div class="bar"><i style="width:16%"></i></div>
            </div>
            <div class="xp">2,037<small>XP</small></div>''')

# 7) 회차 노트
NEW_NOTE = ('<p class="note">🆕 <b>12-15 18:00 정기 회차</b>(18:01~18:26) — <b>영어 점프 테스트</b>를 <b>보석 0개</b>로 <b>4회</b> 완주했어요(+200 XP — '
            '<code>/lesson/unit/837/test</code>(<b>섹션 8 유닛 12</b>) · <code>/838/test</code>(<b>유닛 13</b>) · <code>/839/test</code>(<b>유닛 14</b>) · <code>/840/test</code>(<b>유닛 15</b>)). '
            '4회 모두 <b>고득점하셨습니다 · 각 +50 XP · 유닛 잠금 해제</b>로 끝났고, 이제 <b>유닛 16 점프</b>까지 열렸어요. '
            '스토어·퀘스트에 <b>무료 2배 XP 부스트는 없었고</b>(무료 계정), 오늘의 퀘스트 3종은 모두 완료 상태예요. '
            '18:26 리더보드 확인 결과 <b>2위 5,754 XP</b>(15:49 5,539 → <b>+215</b> — 점프 200 + 퀘스트 보상 15) · 1위 <b>Margo Bog минхоша and Lixx</b> 13,110(<b>-7,356</b>, 04:15 이후 변화 없음) · '
            '3위 <b>Lena Filyanova</b> 2,559(<b>+3,195</b>, 15:49 1,265 → <b>+1,294</b>로 추격 중) · 4위 MTD 2,037 · 5위 けっけ 1,101 · 6위 조성호 988 · 7위 shizuka 974 · 8위 Kei 443 · 9위 sumaiya mahdia 223 · 10위 Yıldız 198(마감 12-20 19:00, <b>5일</b>). '
            '<b>보석 443 그대로</b>(결제 0) · <b>821일 연속 스트릭</b> · 하트 <b>4/5</b>(점프 중 오답이 있어도 하트는 줄지 않았어요). '
            '학습 뒤 <code>/courses</code>에서 <b>일본어 코스로 복귀 확인</b>(제목 「… 일본어 과정을 배워보세요」· 섹션 8 유닛 199 화면). '
            '리더보드 <code>downloads/duolingo/2026-12-15/리더보드_1800.png</code>.</p>\n        ')
rep('<p class="note">🆕 <b>12-15 15:00 정기 회차</b>', NEW_NOTE + '<p class="note">🆕 <b>12-15 15:00 정기 회차</b>')

# 8) 셋톡 요약 카드
rep('<li><b>@꿍이</b> — <b>12-15 15:49 확인 토너먼트 2위 5,539 XP</b>(15:01~15:47 영어 점프 테스트 <b>6회</b> 완주 · 섹션 8 유닛 6~11 · 각 +50) · <b>821일 연속 스트릭</b> · 1위 13,110(<b>-7,571</b>) · 3위 Lena Filyanova 1,265(<b>+4,274</b>) · 보석 <b>443</b>(결제 0) · 하트 <b>4/5</b> · 마감 12-20 19:00(5일)</li>',
    '<li><b>@꿍이</b> — <b>12-15 18:26 확인 토너먼트 2위 5,754 XP</b>(18:01~18:26 영어 점프 테스트 <b>4회</b> 완주 · 섹션 8 유닛 12~15 · 각 +50) · <b>821일 연속 스트릭</b> · 1위 13,110(<b>-7,356</b>) · 3위 Lena Filyanova 2,559(<b>+3,195</b>) · 보석 <b>443</b>(결제 0) · 하트 <b>4/5</b> · 마감 12-20 19:00(5일)</li>')
rep('<small>2026-12-15 15:49 기준 · @꿍이 최신</small>', '<small>2026-12-15 18:26 기준 · @꿍이 최신</small>')

# 9) 우편함 로테이션
rep("['owl', '821일 연속 스트릭! 토너먼트는 2위 5,539 XP · 3위와 +4,274 · 보석 443 🦉', 42],",
    "['owl', '821일 연속 스트릭! 토너먼트는 2위 5,754 XP · 3위와 +3,195 · 보석 443 🦉', 44],")

io.open(P, 'w', encoding='utf-8').write(s)
print('changed:', s != orig)
print('missing:', len(miss))
for m in miss:
    print('  MISS', m)
