#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-14 03:25 듀오링고 03:00 정기 회차 반영
- 다실 님 "더올려" 지시 + 03:00 정기 회차 통합
- 영어 점프 테스트 11회(보석 0) → 1,420 → 1,970 XP (+550)
- 다이아몬드 토너먼트 2위 (1위 Margo Bog 3,407 XP · 3위 Lena 702)
- 보석 419 그대로 · 하트 5/5 · 820일 스트릭 · 영어 스코어 32
"""
import re
import sys

PATH = "index.html"
with open(PATH, encoding="utf-8") as f:
    s = f.read()

def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        print("MISS(%d/%d): %s" % (c, n, old[:70]))
        sys.exit(1)
    s = s.replace(old, new)

# ── 1. 스냅샷 시각
rep('<div class="snap"><i></i>SNAPSHOT · 12.14 02:50</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.14 03:25</div>')

# ── 2. 상단 칩
rep('<span class="chip p"><i></i>토너먼트 1위 · 1,420 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 1,970 XP</span>')

# ── 3. 브리핑 통계
rep('<div class="v">1<small>위</small></div>',
    '<div class="v">2<small>위</small></div>')
rep('<div class="m">12-14 새벽 <b>토너먼트 1위</b> · 1,420 XP<br>2위 Lena 702(<b>+718</b>) · 3위 조성호 598(+822) · 하트 5/5 · 보석 419 · 820일</div>',
    '<div class="m">12-14 03:00 회차 <b>토너먼트 2위</b> · 1,970 XP<br>1위 Margo Bog 3,407(<b>-1,437</b>) · 3위 Lena 702(+1,268) · 하트 5/5 · 보석 419 · 820일</div>')

# ── 4. kv / 점검 요약 헤더
rep('<span>토너먼트 1위 · 1,420 XP</span>',
    '<span>토너먼트 2위 · 1,970 XP</span>')
rep('<small>12.14 02:50 · 토너먼트 1위 1,420 XP · 820일 · 보석 0 사용</small>',
    '<small>12.14 03:25 · 토너먼트 2위 1,970 XP · 820일 · 보석 0 사용</small>')

# ── 5. 점검 요약 · 듀오링고 섹션
rep('<div class="chk-duo"><b>1위</b><span>1,420 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>1,970 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 1위</b> · 2위 Lena 702(<b>+718</b>) · 3위 조성호 598(<b>+822</b>)</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 3,407(<b>-1,437</b>) · 3위 Lena 702(<b>+1,268</b>)</p>')
rep('<p class="chk-li"><span class="mu">영어 점프 테스트 6회 또 추가 +300 XP(1,120 → 1,420 · 보석 0) · 12-14 02:50 확인</span></p>',
    '<p class="chk-li"><span class="mu">영어 점프 테스트 11회 추가 +550 XP(1,420 → 1,970 · 보석 0) · 12-14 03:25 확인</span></p>')

# ── 6. 캐릭터 말풍선 · 방 라벨
rep('<span class="t">🦉 토너먼트 1위 · 1,420 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 1,970 XP!</span>')
rep('<span class="desc">820일 연속 · 토너먼트 1위 1,420 XP · 2위 +718</span>',
    '<span class="desc">820일 연속 · 토너먼트 2위 1,970 XP · 1위와 -1,437</span>')

# ── 7. 듀오링고 탭 헤더/설명
rep('<div class="head-note">1위 · 1,420 XP 🦉</div>',
    '<div class="head-note">2위 · 1,970 XP 🦉</div>')
rep('현재 <b>1위 1,420 XP</b>(2위 Lena 702와 <b>+718</b>, 3위 조성호 598과 <b>+822</b>)',
    '현재 <b>2위 1,970 XP</b>(1위 Margo Bog 3,407과 <b>-1,437</b>, 3위 Lena 702와 <b>+1,268</b>)')

# ── 8. 리더보드 표 (1~10위)
ROWS = [
    ("1", "Margo Bog минхоша and Lixx", 3407, ""),
    ("2", "다율", 1970, "me"),
    ("3", "Lena Filyanova", 702, ""),
    ("4", "조성호", 598, ""),
    ("5", "Kei", 390, ""),
    ("6", "shizuka", 360, ""),
    ("7", "けっけ", 354, ""),
    ("8", "Sneha Dey", 100, ""),
    ("9", "naorion", 63, ""),
    ("10", "sumaiya mahdia · 준결승 마지노선", 52, ""),
]
top = 3407
parts = ['<div class="lb">']
for rank, name, xp, cls in ROWS:
    row_cls = "lb-row me" if cls == "me" else "lb-row"
    pct = max(1, round(xp / top * 100))
    parts.append('          <div class="%s">' % row_cls)
    parts.append('            <div class="rk">%s</div>' % rank)
    parts.append('            <div class="who">')
    parts.append('              <div class="nm">%s</div>' % name)
    parts.append('              <div class="bar"><i style="width:%d%%"></i></div>' % pct)
    parts.append('            </div>')
    parts.append('            <div class="xp">%s<small>XP</small></div>' % format(xp, ","))
    parts.append('          </div>')
parts.append('        </div>')
NEW_LB = "\n".join(parts)

s2, n = re.subn(r'(?s)<div class="lb">.*?\n        </div>', NEW_LB, s, count=1)
if n != 1:
    print("MISS lb block")
    sys.exit(1)
s = s2

# ── 9. 회차 메모 (최신을 맨 위에)
NOTE = (
    '🆕 <b>12-14 03:00 정기 회차 (+ 앞선 "더올려" 지시)</b> — <b>영어 점프 테스트</b>를 <b>보석 0개</b>로 <b>11회</b> 돌려 '
    '<b>1,420 → 1,970 XP</b>(<b>+550 XP</b>)예요. 섹션 3 <b>유닛 11</b>(<code>/lesson/unit/51/test</code>) → '
    '섹션 3 <b>유닛 12·13·14·15·16</b>(<code>/52</code>~<code>/56/test</code>) → <b>섹션 4 테스트</b>(<code>/lesson/section/4/test</code>) → '
    '섹션 4 <b>유닛 2·3·4·5</b>(<code>/72</code>~<code>/75/test</code>), 각 <b>+50 XP</b>이고 대부분 <b>오답 0 · 「완벽한 레슨」</b>이에요. '
    '그 사이 새 경쟁자 <b>Margo Bog минхоша and Lixx</b>가 나타나 <b>1위 3,407 XP</b>까지 올라, 지금은 <b>2위 1,970 XP</b>(<b>-1,437</b>)예요. '
    '3위 Lena 702(직전 +718)와는 <b>+1,268</b>로 크게 벌어졌고, <b>준결승(상위 10위)</b>은 10위 52 XP라 <b>사실상 확정</b>이에요. '
    '<b>보석 419개 그대로</b>(한 개도 사용 안 함) · <b>하트 5/5</b> · <b>820일 연속 스트릭</b> · 영어 스코어 <b>32</b>. '
    '학습 후 <code>/courses</code>에서 <b>일본어 코스로 복귀</b>했어요. 다음 후보: 섹션 4 <b>유닛 6 점프</b>(<code>/76/test</code>) · '
    '<b>섹션 5 점프</b>(<code>/lesson/section/5/test</code>) · 스토리(+20) · 체스 점프. 1위까지는 <b>+1,437 XP = 점프 29회</b> 남았어요.'
)
marker = '        <p class="note">🆕 <b>12-14 02:20~02:50 회차</b>'
if marker not in s:
    print("MISS notes marker")
    sys.exit(1)
s = s.replace(marker, '        <p class="note">%s</p>\n%s' % (NOTE, marker), 1)

# ── 10. 푸터 · 셋톡 요약 · 캐릭터 대사 · 타임라인
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 419개 · 토너먼트 1위 1,420 XP · 12-14 02:50 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 419개 · 토너먼트 2위 1,970 XP · 12-14 03:25 기준</p>')
rep('<li><b>@꿍이</b> — <b>12-14 새벽 토너먼트 1위 1,420 XP</b>(영어 점프 테스트 6회 또 추가 +300 · 보석 0) · 2위와 <b>+718</b> · 하트 5/5 · 보석 419 · <b>820일</b></li>',
    '<li><b>@꿍이</b> — <b>12-14 03:00 회차 토너먼트 2위 1,970 XP</b>(영어 점프 테스트 11회 +550 · 보석 0) · 1위와 <b>-1,437</b> · 하트 5/5 · 보석 419 · <b>820일</b></li>')
rep("'토너먼트 1위 1,420 XP! 영어 점프 6회 또 +300 🦉',",
    "'토너먼트 2위 1,970 XP! 영어 점프 11회 +550 🦉',")
rep("'2위와 +718 격차 · 보석은 0개 썼어요',",
    "'1위 Margo와 -1,437 · 보석은 0개 썼어요',")
rep("['owl', '820일 연속 스트릭! 토너먼트는 1위 1,420 XP · 2위 +718 · 보석 419 🦉', 42],",
    "['owl', '820일 연속 스트릭! 토너먼트는 2위 1,970 XP · 1위와 -1,437 · 보석 419 🦉', 42],")
rep("var STATUS_VER = '20261214_0250';", "var STATUS_VER = '20261214_0325';")

with open(PATH, "w", encoding="utf-8") as f:
    f.write(s)

left = s.count("1,420")
print("완료 — 남은 '1,420' 문자열:", left)
