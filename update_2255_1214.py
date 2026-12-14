#!/usr/bin/env python3
# 다실 오피스 동기화 — 2026-12-14 22:40 회차 반영 (22:55 리더보드 확인)
import io

P = 'index.html'
s = io.open(P, encoding='utf-8').read()
orig = s
miss = []

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n < count:
        miss.append(old[:60])
        return False
    s = s.replace(old, new, count)
    return True

# 1) 헤더 SNAPSHOT
rep('SNAPSHOT · 12.14 15:19', 'SNAPSHOT · 12.14 22:55')

# 2) 상단 칩
rep('<span class="chip p"><i></i>토너먼트 2위 · 3,529 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 3,614 XP</span>')

# 3) 대표 통계 카드
rep('12-14 15:19 확인 <b>토너먼트 2위</b> · 3,529 XP<br>1위 Margo Bog 8,318(<b>-4,789</b>) · 3위 けっけ 741(<b>+2,788</b>) · 하트 1/5 · 보석 419 · 820일',
    '12-14 22:55 확인 <b>토너먼트 2위</b> · 3,614 XP<br>1위 Margo Bog 8,318(<b>-4,704</b>) · 3위 MTD 1,235(<b>+2,379</b>) · 하트 5/5 · 보석 429 · 820일')

# 4) 오늘의 핵심
rep('🦉 <b>오늘의 핵심</b> · 15:19 확인 <b>토너먼트 2위 · 3,529 XP</b>(12:13 3,364 → <b>+165</b>, 영어 <b>섹션 6 유닛 4·5 점프 테스트</b> 완주)이고 1위와 <b>-4,789</b> · 3위와 <b>+2,788</b>예요. <b>12-20 19:00 마감까지 6일</b>, 상위 10위 준결승은 사실상 확정이에요. <b>820일 연속 · 보석 419</b>(결제 0)이고 영작 오답으로 <b>하트가 1/5</b>까지 줄었어요 — 점프 테스트는 <b>보석 0 · +50 XP</b>로 계속 돌릴 수 있어요.',
    '🦉 <b>오늘의 핵심</b> · 22:55 확인 <b>토너먼트 2위 · 3,614 XP</b>(15:19 3,529 → <b>+85</b>, 무료 연습 + 영어 <b>섹션 6 유닛 6 점프 테스트</b> 완주)이고 1위와 <b>-4,704</b> · 3위와 <b>+2,379</b>예요. <b>12-20 19:00 마감까지 5일</b>, 상위 10위 준결승은 사실상 확정이에요. <b>820일 연속 · 보석 429</b>(결제 0, 오히려 +10 적립)이고 하트도 <b>5/5</b>로 회복됐어요 — 점프 테스트는 <b>보석 0 · +50 XP</b>로 계속 돌릴 수 있어요.')

# 5) kv 칩
rep('<span>토너먼트 2위 · 3,529 XP</span>', '<span>토너먼트 2위 · 3,614 XP</span>')
rep('<span>820일 연속 · 보석 419</span>', '<span>820일 연속 · 보석 429</span>')

# 6) 오늘의 점검 요약 헤더
rep('<small>12.14 15:19 · 토너먼트 2위 3,529 XP · 820일 · 하트 1/5</small>',
    '<small>12.14 22:55 · 토너먼트 2위 3,614 XP · 820일 · 하트 5/5</small>')

# 7) 점검 요약 듀오링고 칸
rep('<div class="chk-duo"><b>2위</b><span>3,529 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>3,614 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 8,318(<b>-4,789</b>) · 3위 けっけ 741(<b>+2,788</b>) · 4위 Lena 702 · 5위 조성호 598</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 8,318(<b>-4,704</b>) · 3위 MTD 1,235(<b>+2,379</b>) · 4위 shizuka 974 · 5위 けっけ 741</p>')
rep('<p class="chk-li"><span class="mu">15:00 회차: 영어 섹션 6 유닛 4·5 점프 테스트 2회 완주(각 +50 XP) · 보석 결제 0 · 영작 오답으로 하트 1/5까지 소모 · 820일</span></p>',
    '<p class="chk-li"><span class="mu">22:40 회차: 영어 섹션 6 유닛 6 점프 테스트 완주(+50 XP · 유닛 6 잠금 해제) · 무료 연습으로 하트 5/5 회복 · 보석 419→429(결제 0) · 820일</span></p>')

# 8) 우편함 말풍선
rep('<span class="t">🦉 토너먼트 2위 · 3,529 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 3,614 XP!</span>')

# 9) 방 목록 설명
rep('<span class="desc">820일 연속 · 토너먼트 2위 3,529 XP · 1위와 -4,789</span>',
    '<span class="desc">820일 연속 · 토너먼트 2위 3,614 XP · 1위와 -4,704</span>')

# 10) 푸터 시각
s = s.replace('2026.12.14 15:19 기준', '2026.12.14 22:55 기준')

# 11) 듀오링고 탭 헤더/노트/리더보드
rep('<span class="chip p"><i></i>하트 1/5</span>', '<span class="chip p"><i></i>하트 5/5</span>')
rep('<span class="chip g"><i></i>보석 419</span>', '<span class="chip g"><i></i>보석 429</span>')
rep('<div class="head-note">2위 · 3,529 XP 🦉</div>', '<div class="head-note">2위 · 3,614 XP 🦉</div>')
rep('현재 <b>2위 3,529 XP</b>(1위 Margo Bog 8,318과 <b>-4,789</b>, 3위 けっけ 741과 <b>+2,788</b>)',
    '현재 <b>2위 3,614 XP</b>(1위 Margo Bog 8,318과 <b>-4,704</b>, 3위 MTD 1,235와 <b>+2,379</b>)')
rep('<div class="bar"><i style="width:42%"></i></div>', '<div class="bar"><i style="width:43%"></i></div>')
rep('<div class="xp">3,529<small>XP</small></div>', '<div class="xp">3,614<small>XP</small></div>')

# 12) 회차 노트 추가
new_note = ('<p class="note">🆕 <b>12-14 22:40 회차</b>(22:41~23:00) — 다실 님 <b>"1위따라잡자"</b> 지시로 <b>영어 점프 테스트</b>를 '
            '<b>보석 0개</b>로 돌렸어요. 1차 <code>/lesson/unit/391/test</code>(<b>섹션 6 유닛 6</b>)는 영작 5개를 틀려 '
            '<b>하트 0으로 중도 종료(XP 0)</b>됐고, 곧바로 <code>/practice</code> 무료 연습으로 하트를 회복한 뒤(오디오 문항은 '
            '«지금 들을 수 없어요»로 넘김) <b>같은 유닛 6 테스트를 재도전해 완주</b>했어요 — <b>고득점하셨습니다 · +50 XP · '
            '유닛 6 잠금 해제</b>. 22:55 리더보드 확인 결과 <b>2위 3,614 XP</b>(15:19 3,529 → <b>+85</b>) · 1위 '
            '<b>Margo Bog минхоша and Lixx</b> 8,318(<b>-4,704</b>, 15:19 이후 변화 없음) · 3위 <b>MTD</b> 1,235(<b>+2,379</b>) · '
            '4위 shizuka 974 · 5위 けっけ 741 · 6위 Lena 702 · 10위  Jenny He 102(<b>5일 남음</b>). '
            '<b>보석 419 → 429</b>(결제 0, 완료 보상으로 +10) · <b>820일 연속 스트릭</b> · <b>하트 5/5</b>. '
            '학습 후 <code>/enroll/ja/ko</code>로 <b>일본어 코스 복귀</b> 확인. 다음 후보: <b>섹션 6 유닛 7 점프</b>'
            '(<code>/lesson/unit/392/test</code>) · <b>섹션 7 점프</b> · 스토리(+20) · 체스 점프. '
            '이번 회차 영작 정답 확인분: «우와, 그 말을 들으니 오늘 하루가 다 빛나네요!»=<b>Oh wow, it makes my day to hear that!</b> · '
            '«아, 꽃을 보면 그녀의 하루가 정말 빛날 거야»=<b>Oh, it\'ll make her day when she sees the flowers.</b> · '
            '«네 긍정적인 태도가 있어서 정말 다행이야!»=<b>Thank goodness for your positive attitude!</b> · '
            '«문제가 생길 때마다 넌 대처할 줄 알아»=<b>Whenever there\'s a problem, you know how to handle it.</b> · '
            '«훗날 태어날 내 손주들에게 오늘 이야기를 들려주겠다»=<b>I will tell my future grandchildren about this day.</b></p>\n        ')
anchor = '<p class="note">🆕 <b>12-14 15:00 정기 회차</b>'
if anchor in s:
    s = s.replace(anchor, new_note + anchor, 1)
else:
    miss.append('note anchor')

# 13) 미니 카드 / 무료 계정 푸터
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 3,529 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 3,614 XP</div>')
rep('무료 계정 · 하트 1/5 · 보석 419개 · 토너먼트 2위 3,529 XP · 12-14 15:19 기준',
    '무료 계정 · 하트 5/5 · 보석 429개 · 토너먼트 2위 3,614 XP · 12-14 22:55 기준')

# 14) 셋톡 탭 시각
rep('<div class="head-note">12.14 15:19 확인</div>', '<div class="head-note">12.14 22:55 확인</div>')

# 15) 셋톡 @꿍이 줄
rep('<li><b>@꿍이</b> — <b>12-14 15:19 확인 토너먼트 2위 3,529 XP</b>(15:00~15:19 영어 섹션 6 유닛 4·5 점프 테스트 2회 +100 · 보석 0) · 1위 8,318과 <b>-4,789</b> · 3위 けっけ 741과 <b>+2,788</b> · 하트 1/5 · 보석 419 · <b>820일</b></li>',
    '<li><b>@꿍이</b> — <b>12-14 22:55 확인 토너먼트 2위 3,614 XP</b>(22:41~23:00 영어 섹션 6 유닛 6 점프 테스트 재도전 완주 +50 · 무료 연습 +35 · 보석 0) · 1위 8,318과 <b>-4,704</b> · 3위 MTD 1,235와 <b>+2,379</b> · 하트 5/5 · 보석 429 · <b>820일</b></li>')

# 16) 우편함 올빼미 대사
rep("['owl', '820일 연속 스트릭! 토너먼트는 2위 3,529 XP · 3위와 +2,788 · 보석 419 🦉', 42]",
    "['owl', '820일 연속 스트릭! 토너먼트는 2위 3,614 XP · 3위와 +2,379 · 보석 429 🦉', 42]")

# 17) 상태 버전
rep("var STATUS_VER = '20261214_1519';", "var STATUS_VER = '20261214_2255';")

io.open(P, 'w', encoding='utf-8').write(s)
print('changed:', orig != s, 'len', len(orig), '->', len(s))
print('MISS:', miss)
print('3,529 left:', s.count('3,529'), '| 3,614:', s.count('3,614'), '| けっけ 741:', s.count('けっけ 741'), '| 보석 419:', s.count('보석 419'), '| 15:19:', s.count('15:19'), '| 22:55:', s.count('22:55'))
