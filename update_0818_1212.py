#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-12 08:00 듀오링고 회차 동기화
- 5위 4,248 XP (07:40 4,208 → +30)
- 1위 Keith G10 9,411(-5,163) / 2위 5,676(-1,428) / 3위 5,280(-1,032) / 4위 Надя 4,348(-100)
- 6위 thuhoa 3,602(+646) / 7위 Simon 3,598(+650) / 8 2,830 / 9 2,453 / 10 2,280 / 11 1,903 / 12 1,387 / 13 1,302 / 14 1,020 / 15 875
- 하트 3/5 · 보석 16,256 · 스트릭 818일 · 마감 12-13(일) 19:00
"""
import io

p = 'index.html'
s = io.open(p, encoding='utf-8').read()

NOTE_OLD_START = '<p class="note">07:40 순위 확인'
NOTE = (
    '<p class="note">08:00 순위 확인 <b>다이아몬드 리그 5위 4,248 XP</b>(07:40 4,208 → <b>+30</b>) · '
    '레전드는 지침대로 <b>딱 1회만</b> 시도했어요. 유닛 199에서 「레전드 레벨로 가기 → 시작 +40 XP → 단일 도전 100」까지 '
    '정상으로 열렸지만 <b>보석이 빠지지 않은 채 창이 닫히고 /learn으로</b> 돌아왔어요(보석 16,256 그대로 — 04:30부터 7번째 같은 증상). '
    '그래서 바로 일본어 일반 학습으로 바꿔 <b>유닛 1030(식당) 레슨 연습 3세션</b>을 돌렸어요: 1세션 +10 XP(작문형 「포장 메뉴」를 '
    '「포장 메뉴가 됩니다」로 늘려 써 1오답, 하트 4 → 3) → 2세션 +10 XP · 3세션 +10 XP는 <b>모두 오답 0 · 완벽한 레슨</b>. '
    '1위 Keith G10(9,411)와 <b>-5,163점</b> 차예요. 2위 Холерик 5,676(-1,428) · 3위 LACRO-POLE 5,280(-1,032) · '
    '4위 Надя 4,348(<b>-100</b>) · 6위 thuhoa 3,602(<b>+646</b>) · 7위 Simon &quot;Ghost&quot; Riley 3,598(<b>+650</b>) · '
    '8위 gerardo 2,830 · 9위 Annabel Twinkleberry 2,453 · 10위 Iyo sky 2,280 · 11위 マタマユ 1,903 · 12위 Harshal 1,387 · '
    '13위 Batuhan 1,302 · 14위 Khao Zeus 1,020 · 15위 Syffancipa 875. 리그 마감 12-13(일) 19:00까지 <b>1일</b>.</p>'
)

ROUTINE_OLD_START = '<p class="note">12-12 07:30 회차는'
ROUTINE = (
    '<p class="note">12-12 08:00 회차는 <b>레전드 결제창이 7번째로 무효</b>였어요(보석 100 결제 화면까지 정상으로 열림 → '
    '「단일 도전 100」에서 차감 없이 창 닫힘). 그래서 <b>식당 유닛 레슨 연습 3세션</b>으로 <b>+30 XP</b>(4,208 → 4,248)를 올렸어요. '
    '4위까지 <b>-100</b>으로 좁혀져 레전드 3회분(+120)이면 뒤집는 거리예요. 리그 마감은 <b>12-13 일요일 19:00</b>으로 <b>1일</b> 남았어요. '
    '다음 회차는 <b>08:30</b>이에요.</p>'
)

EDITS = [
    ('<div class="snap"><i></i>SNAPSHOT · 12.12 07:40</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.12 08:18</div>'),
    ('<span class="chip p"><i></i>리그 5위 · 4,208 XP</span>',
     '<span class="chip p"><i></i>리그 5위 · 4,248 XP</span>'),
    ('<span class="t">🦉 듀오링고 5위 · 4위까지 -140</span>',
     '<span class="t">🦉 듀오링고 5위 · 4위까지 -100</span>'),
    ('<span class="desc">818일 연속 · 리그 5위 4,208 XP (-5,203)</span>',
     '<span class="desc">818일 연속 · 리그 5위 4,248 XP (-5,163)</span>'),
    ('<div class="cap">연속 스트릭 · 12-12 07:40 확인</div>',
     '<div class="cap">연속 스트릭 · 12-12 08:18 확인</div>'),
    ('<span class="chip p"><i></i>하트 4/5</span>',
     '<span class="chip p"><i></i>하트 3/5</span>'),
    ('<div class="xp">4348<small>-140</small></div>',
     '<div class="xp">4348<small>-100</small></div>'),
    ('<div class="xp">4208<small>-5,203</small></div>',
     '<div class="xp">4248<small>-5,163</small></div>'),
    ('<div class="tm" style="font-size:12px">5위 · 1위 -5,203 · 4위 -140</div>',
     '<div class="tm" style="font-size:12px">5위 · 1위 -5,163 · 4위 -100</div>'),
    ('<p class="foot">무료 계정 · 하트 4/5 · 보석 16,256개 · 12-12 07:40 기준</p>',
     '<p class="foot">무료 계정 · 하트 3/5 · 보석 16,256개 · 12-12 08:18 기준</p>'),
    ('<small>2026-12-12 07:40 기준 · #124~#144</small>',
     '<small>2026-12-12 08:18 기준 · #124~#144</small>'),
    ('<li><b>@꿍이</b> — 07:40 기준 <b>5위 4,208 XP</b> · 1위와 -5,203점 · 4위까지 -140점 · 하트 4/5 · 보석 16,256 · 818일 · 리그 마감 12-13 19:00</li>',
     '<li><b>@꿍이</b> — 08:18 기준 <b>5위 4,248 XP</b> · 1위와 -5,163점 · 4위까지 -100점 · 하트 3/5 · 보석 16,256 · 818일 · 리그 마감 12-13 19:00</li>'),
    ("'리그 5위 4,208 XP · 1위와 -5,203 차! 4위까지 -140! (07:40 확인분)',",
     "'리그 5위 4,248 XP · 1위와 -5,163 차! 4위까지 -100! (08:18 확인분)',"),
    ("['owl', '818일 연속 스트릭! 리그는 4,208 XP로 5위, 4위까지 -140점이에요. 레전드가 계속 막혀서 연습으로 채웠어요 🦉', 42],",
     "['owl', '818일 연속 스트릭! 리그는 4,248 XP로 5위, 4위까지 -100점이에요. 레전드가 계속 막혀서 연습으로 채웠어요 🦉', 42],"),
    ("'1위와 -5,203점 차예요. 5위이고 4위까지 -140점이에요 🦉',",
     "'1위와 -5,163점 차예요. 5위이고 4위까지 -100점이에요 🦉',"),
    ("'🦉 듀오링고 5위 · 4위까지 -140',",
     "'🦉 듀오링고 5위 · 4위까지 -100',"),
    ("var STATUS_VER = '20261212_0740';",
     "var STATUS_VER = '20261212_0818';"),
]

# 6·7위 행 교체 (thuhoa가 6위로 올라오고 Simon이 7위)
ROW6_OLD = '''          <div class="lb-row">
            <div class="rk">6</div>
            <div class="who">
              <div class="nm">Simon &quot;Ghost&quot; Riley</div>
              <div class="bar"><i style="width:38%"></i></div>
            </div>
            <div class="xp">3598<small>+610</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">7</div>
            <div class="who">
              <div class="nm">thuhoa</div>
              <div class="bar"><i style="width:35%"></i></div>
            </div>
            <div class="xp">3258<small>+950</small></div>
          </div>'''
ROW6_NEW = '''          <div class="lb-row">
            <div class="rk">6</div>
            <div class="who">
              <div class="nm">thuhoa</div>
              <div class="bar"><i style="width:38%"></i></div>
            </div>
            <div class="xp">3602<small>+646</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">7</div>
            <div class="who">
              <div class="nm">Simon &quot;Ghost&quot; Riley</div>
              <div class="bar"><i style="width:38%"></i></div>
            </div>
            <div class="xp">3598<small>+650</small></div>
          </div>'''

# 2·3위 격차 정확 계산
EDITS.append(('<div class="xp">5676<small>-1,532</small></div>',
              '<div class="xp">5676<small>-1,428</small></div>'))
EDITS.append(('<div class="xp">5280<small>-1,136</small></div>',
              '<div class="xp">5280<small>-1,032</small></div>'))
EDITS.append((ROW6_OLD, ROW6_NEW))

# 1) 리더보드 노트 교체
i = s.find(NOTE_OLD_START)
if i == -1:
    raise SystemExit('[MISS] 07:40 노트 없음')
j = s.find('</p>', i) + 4
s = s[:i] + NOTE + s[j:]

# 2) 루틴 회차 설명 교체
i2 = s.find(ROUTINE_OLD_START)
if i2 == -1:
    raise SystemExit('[MISS] 07:30 회차 노트 없음')
j2 = s.find('</p>', i2) + 4
s = s[:i2] + ROUTINE + s[j2:]

# 3) 나머지 수치 일괄 교체
for old, new in EDITS:
    n = s.count(old)
    if n < 1:
        raise SystemExit('[MISS] %d회 발견: %s' % (n, old[:90]))
    s = s.replace(old, new)
    print('OK %d | %s' % (n, old[:70]))

io.open(p, 'w', encoding='utf-8').write(s)
print('written', len(s))
