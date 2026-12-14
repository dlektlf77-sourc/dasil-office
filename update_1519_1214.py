#!/usr/bin/env python3
# 다실 오피스 동기화 — 2026-12-14 15:00 정기 회차 반영 (15:19 리더보드 확인)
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
rep('SNAPSHOT · 12.14 12:13', 'SNAPSHOT · 12.14 15:19')

# 2) 상단 칩
rep('<span class="chip p"><i></i>토너먼트 2위 · 3,364 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 3,529 XP</span>')

# 3) 대표 통계 카드
rep('12-14 12:13 확인 <b>토너먼트 2위</b> · 3,364 XP<br>1위 Margo Bog 8,308(<b>-4,944</b>) · 3위 けっけ 741(<b>+2,623</b>) · 하트 4/5 · 보석 419 · 820일',
    '12-14 15:19 확인 <b>토너먼트 2위</b> · 3,529 XP<br>1위 Margo Bog 8,318(<b>-4,789</b>) · 3위 けっけ 741(<b>+2,788</b>) · 하트 1/5 · 보석 419 · 820일')

# 4) 오늘의 핵심
rep('🦉 <b>오늘의 핵심</b> · 12:13 확인 <b>토너먼트 2위 · 3,364 XP</b>(11:28 3,264 → <b>+100</b>, 영어 <b>섹션 6 유닛 2·3 점프 테스트 2회</b> 완주)이고 1위와 <b>-4,944</b> · 3위와 <b>+2,623</b>예요. <b>12-20 19:00 마감까지 6일</b>, 상위 10위 준결승은 사실상 확정이에요. <b>820일 연속 · 보석 419</b>(결제 0)이고 <b>하트는 4/5</b> — 점프 테스트는 <b>보석 0 · +50 XP</b>로 계속 돌릴 수 있어요.',
    '🦉 <b>오늘의 핵심</b> · 15:19 확인 <b>토너먼트 2위 · 3,529 XP</b>(12:13 3,364 → <b>+165</b>, 영어 <b>섹션 6 유닛 4·5 점프 테스트</b> 완주)이고 1위와 <b>-4,789</b> · 3위와 <b>+2,788</b>예요. <b>12-20 19:00 마감까지 6일</b>, 상위 10위 준결승은 사실상 확정이에요. <b>820일 연속 · 보석 419</b>(결제 0)이고 영작 오답으로 <b>하트가 1/5</b>까지 줄었어요 — 점프 테스트는 <b>보석 0 · +50 XP</b>로 계속 돌릴 수 있어요.')

# 5) kv 칩
rep('<span>토너먼트 2위 · 3,364 XP</span>', '<span>토너먼트 2위 · 3,529 XP</span>')
rep('<span>하트 4/5 · 12-20 마감</span>', '<span>하트 1/5 · 12-20 마감</span>')

# 6) 오늘의 점검 요약 헤더
rep('<small>12.14 12:13 · 토너먼트 2위 3,364 XP · 820일 · 하트 4/5</small>',
    '<small>12.14 15:19 · 토너먼트 2위 3,529 XP · 820일 · 하트 1/5</small>')

# 7) 점검 요약 듀오링고 칸
rep('<div class="chk-duo"><b>2위</b><span>3,364 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>3,529 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 8,308(<b>-4,944</b>) · 3위 けっけ 741(<b>+2,623</b>) · 4위 Lena 702 · 5위 조성호 598</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 8,318(<b>-4,789</b>) · 3위 けっけ 741(<b>+2,788</b>) · 4위 Lena 702 · 5위 조성호 598</p>')
rep('<p class="chk-li"><span class="mu">12:00 회차: 영어 섹션 6 유닛 2·3 점프 테스트 2회 완주(각 +50 XP) · 보석 결제 0 · 하트 4/5 · 오늘 퀘스트 3종 완료</span></p>',
    '<p class="chk-li"><span class="mu">15:00 회차: 영어 섹션 6 유닛 4·5 점프 테스트 2회 완주(각 +50 XP) · 보석 결제 0 · 영작 오답으로 하트 1/5까지 소모 · 820일</span></p>')

# 8) 우편함 말풍선
rep('<span class="t">🦉 토너먼트 2위 · 3,364 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 3,529 XP!</span>')

# 9) 방 지도 범례
rep('<span>5개 방 · 12.14 12:13 기준</span>', '<span>5개 방 · 12.14 15:19 기준</span>')

# 10) 방 목록 설명
rep('<span class="desc">820일 연속 · 토너먼트 2위 3,364 XP · 1위와 -4,944</span>',
    '<span class="desc">820일 연속 · 토너먼트 2위 3,529 XP · 1위와 -4,789</span>')

# 11) 푸터 시각
s = s.replace('2026.12.14 12:13 기준', '2026.12.14 15:19 기준')

# 12) 듀오링고 탭 헤더/노트/리더보드
rep('<span class="chip p"><i></i>하트 4/5</span>', '<span class="chip p"><i></i>하트 1/5</span>')
rep('<div class="head-note">2위 · 3,364 XP 🦉</div>', '<div class="head-note">2위 · 3,529 XP 🦉</div>')
rep('현재 <b>2위 3,364 XP</b>(1위 Margo Bog 8,308과 <b>-4,944</b>, 3위 けっけ 741과 <b>+2,623</b>)',
    '현재 <b>2위 3,529 XP</b>(1위 Margo Bog 8,318과 <b>-4,789</b>, 3위 けっけ 741과 <b>+2,788</b>)')
rep('<div class="bar"><i style="width:40%"></i></div>', '<div class="bar"><i style="width:42%"></i></div>')
rep('<div class="xp">8,308<small>XP</small></div>', '<div class="xp">8,318<small>XP</small></div>')
rep('<div class="xp">3,364<small>XP</small></div>', '<div class="xp">3,529<small>XP</small></div>')

# 13) 회차 노트 추가
new_note = ('<p class="note">🆕 <b>12-14 15:00 정기 회차</b>(15:00~15:19) — 다실 님 <b>"1위추격"</b> 지시에 따라 '
            '<b>영어 점프 테스트</b>를 <b>보석 0개</b>로 2회 완주했어요. <code>/lesson/unit/389/test</code>(<b>섹션 6 유닛 4</b>)는 중간에 '
            '<b>「계속하기」가 로딩으로 굳어</b> 새로고침 후 재도전했고 <b>+50</b>, 이어 <code>/390/test</code>(<b>유닛 5</b>)도 <b>+50</b>으로 '
            '유닛 4·5가 잠금 해제됐어요. 15:19 리더보드 확인 결과 <b>2위 3,529 XP</b>(12:13 3,364 → <b>+165</b>) · 1위 '
            '<b>Margo Bog минхоша and Lixx</b> 8,318(<b>-4,789</b>, 10 XP만 올림) · 3위 <b>けっけ</b> 741(<b>+2,788</b>) · 4위 Lena 702 · '
            '5위 조성호 598 · 6위 Kei 443 · 10위 naorion 63(<b>6일 남음</b>). <b>보석 419개 그대로</b>(결제 0) · <b>820일 연속 스트릭</b> · '
            '<b>하트는 영작 오답이 잦아 1/5까지 소모</b>(헤더 표시는 5로 어긋남 — 레슨 화면 기준). '
            '학습 후 <code>/enroll/ja/ko</code>로 <b>일본어 코스 복귀</b> 확인(제목 「… 일본어 과정을 배워보세요」· 사이드바 「문자」· 섹션 8 유닛 199). '
            '다음 후보: <b>섹션 6 유닛 6 점프</b>(<code>/lesson/unit/391/test</code>) · <b>섹션 7 점프</b> · 스토리(+20) · 체스 점프. '
            '이번 회차 영작 정답 확인분: «이 훌륭한 기회에 정말 감사합니다»=<b>I’m so grateful for this wonderful opportunity.</b> · '
            '«너 정말 대단해»=<b>You’re really amazing!</b> · «사탕을 우리한테 가져와 준 게 정말 좋았어»=<b>It was great that she brought us candy!</b> · '
            '«꽃을 가져와 주다니 정말 다정하시네요»=<b>It’s so kind of you to bring flowers.</b> · «후하게 주신 선물에 감사드립니다»=<b>Thank you for the generous gift.</b></p>\n        ')
anchor = '<p class="note">🆕 <b>12-14 12:00 정기 회차</b>'
if anchor in s:
    s = s.replace(anchor, new_note + anchor, 1)
else:
    miss.append('note anchor')

# 14) 미니 카드 / 무료 계정 푸터
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 3,364 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 3,529 XP</div>')
rep('무료 계정 · 하트 4/5 · 보석 419개 · 토너먼트 2위 3,364 XP · 12-14 12:13 기준',
    '무료 계정 · 하트 1/5 · 보석 419개 · 토너먼트 2위 3,529 XP · 12-14 15:19 기준')

# 15) 셋톡 탭 시각
rep('<div class="head-note">12.14 12:13 확인</div>', '<div class="head-note">12.14 15:19 확인</div>')

# 16) 셋톡 @꿍이 줄
rep('<li><b>@꿍이</b> — <b>12-14 12:13 확인 토너먼트 2위 3,364 XP</b>(12:01~12:38 영어 섹션 6 유닛 2·3 점프 테스트 2회 +100 · 보석 0) · 3위 けっけ 741과 <b>+2,623</b> · 하트 4/5 · 보석 419 · <b>820일</b></li>',
    '<li><b>@꿍이</b> — <b>12-14 15:19 확인 토너먼트 2위 3,529 XP</b>(15:00~15:19 영어 섹션 6 유닛 4·5 점프 테스트 2회 +100 · 보석 0) · 1위 8,318과 <b>-4,789</b> · 3위 けっけ 741과 <b>+2,788</b> · 하트 1/5 · 보석 419 · <b>820일</b></li>')

# 17) 우편함 올빼미 대사
rep("['owl', '820일 연속 스트릭! 토너먼트는 2위 3,364 XP · 3위와 +2,623 · 보석 419 🦉', 42]",
    "['owl', '820일 연속 스트릭! 토너먼트는 2위 3,529 XP · 3위와 +2,788 · 보석 419 🦉', 42]")

# 18) 상태 버전
rep("var STATUS_VER = '20261214_1213';", "var STATUS_VER = '20261214_1519';")

io.open(P, 'w', encoding='utf-8').write(s)
print('changed:', orig != s, 'len', len(orig), '->', len(s))
print('MISS:', miss)
print('남은 3,364:', s.count('3,364'), '| 3,529:', s.count('3,529'), '| 12:13:', s.count('12:13'), '| 15:19:', s.count('15:19'))
