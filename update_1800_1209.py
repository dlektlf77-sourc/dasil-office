#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-09 18:00 듀오링고 순위 확인 반영
- 다이아몬드 리그 4위 2,830 XP (1위 Keith G10 4,931과 -2,101)
- 2위 LACRO-POLE 4,049 (-1,219) · 3위 Холерик Меланхольный 3,269 (-439) · 5위 thuhoa 2,099 (+731)
- 학습 없이 확인만 · 하트 5/5 · 보석 17,810 · 스트릭 815일
"""
import io
import sys

TARGETS = sys.argv[1:]

OLD_NOTE = ('<p class="note">15:00 순위 확인(학습 없이 확인만) <b>다이아몬드 리그 4위 2,820 XP</b> · '
            '1위 Keith G10(4,931)와 <b>-2,111점</b> 차예요. 2위 LACRO-POLE 4,019 · 3위 Холерик Меланхольный 3,105 · '
            '5위 thuhoa 2,099 · 6위 Levy Rosman 1,548 · 7위 Надя 1,537 · 8위 gerardo 1,300 · 9위 Batuhan 1,248 · '
            '10위 Iyo sky 1,210 · 11위 マタマユ 1,180 · 12위 Harshal 955이에요. 12:00의 2,760 XP에서 <b>+60점</b>이 '
            '쌓였지만 2위 LACRO-POLE이 2,867→4,019(<b>+1,152</b>), 3위 Холерик이 2,589→3,105(<b>+516</b>)로 앞서 나가며 '
            '3위에서 <b>4위</b>로 내려왔어요 — 3위와 <b>-285점</b>, 5위와 <b>+721점</b> 차예요. '
            '하트는 3/5에서 <b>5/5</b>로 회복됐고(보석 18,160→17,810, <b>-350</b>), 스트릭 <b>815일</b>은 그대로예요.</p>')

NEW_NOTE = ('<p class="note">18:00 순위 확인(학습 없이 확인만) <b>다이아몬드 리그 4위 2,830 XP</b> · '
            '1위 Keith G10(4,931)와 <b>-2,101점</b> 차예요. 2위 LACRO-POLE 4,049 · 3위 Холерик Меланхольный 3,269 · '
            '5위 thuhoa 2,099 · 6위 Levy Rosman 1,548 · 7위 Надя 1,537 · 8위 gerardo 1,300 · 9위 Batuhan 1,248 · '
            '10위 Iyo sky 1,210 · 11위 マタマユ 1,199 · 12위 Harshal 955이에요. 15:00의 2,820 XP에서 <b>+10점</b>이 '
            '더 쌓였지만(제가 학습한 몫은 아니에요) 2위 LACRO-POLE이 4,019→4,049(<b>+30</b>), 3위 Холерик이 '
            '3,105→3,269(<b>+164</b>)로 올라 3위와의 격차가 -285 → <b>-439점</b>으로 벌어졌어요. 5위 thuhoa와는 '
            '<b>+731점</b>, 토너먼트 커트라인 12위 Harshal(955)과는 <b>+1,875점</b> 차로 <b>4위</b>를 지키고 있어요. '
            '하트 <b>5/5</b>·보석 <b>17,810</b>·스트릭 <b>815일</b>은 그대로예요.</p>')

OLD_RT = ('<p class="note">12-09는 직접 학습 없이 <b>순위·스트릭만 확인</b>하는 날이에요 — 일본어·체스는 @꿍나, 영어는 @큐가 맡고 있어요. '
          '12:00 <b>2,760 XP</b> → 15:00 <b>2,820 XP</b>로 <b>+60 XP</b>가 쌓였어요. '
          '2위 LACRO-POLE(4,019)과는 <b>-1,199점</b>, 3위 Холерик(3,105)과는 <b>-285점</b>, 5위 thuhoa(2,099)와는 <b>+721점</b> 차예요. '
          '하트는 3/5 → <b>5/5</b>로 회복(보석 18,160 → <b>17,810</b>)됐고 스트릭 <b>815일</b>은 그대로예요.</p>')

NEW_RT = ('<p class="note">12-09는 직접 학습 없이 <b>순위·스트릭만 확인</b>하는 날이에요 — 일본어·체스는 @꿍나, 영어는 @큐가 맡고 있어요. '
          '15:00 <b>2,820 XP</b> → 18:00 <b>2,830 XP</b>로 <b>+10 XP</b>가 더 쌓였어요. '
          '1위 Keith G10(4,931)과는 <b>-2,101점</b>, 2위 LACRO-POLE(4,049)과는 <b>-1,219점</b>, 3위 Холерик(3,269)과는 <b>-439점</b>, '
          '5위 thuhoa(2,099)와는 <b>+731점</b> 차예요. 하트 <b>5/5</b>·보석 <b>17,810</b>·스트릭 <b>815일</b>은 그대로이고, '
          '리그 마감은 <b>12-13 일요일 19:00</b>으로 <b>4일</b> 남았어요.</p>')

OLD_LB = '''          <div class="lb-row">
            <div class="rk">2</div>
            <div class="who">
              <div class="nm">LACRO-POLE</div>
              <div class="bar"><i style="width:82%"></i></div>
            </div>
            <div class="xp">4019<small>-912</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">Холерик Меланхольный</div>
              <div class="bar"><i style="width:63%"></i></div>
            </div>
            <div class="xp">3105<small>-1826</small></div>
          </div>
          <div class="lb-row me">
            <div class="rk">4</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:57%"></i></div>
            </div>
            <div class="xp">2820<small>-2111</small></div>
          </div>'''

NEW_LB = '''          <div class="lb-row">
            <div class="rk">2</div>
            <div class="who">
              <div class="nm">LACRO-POLE</div>
              <div class="bar"><i style="width:82%"></i></div>
            </div>
            <div class="xp">4049<small>-882</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">Холерик Меланхольный</div>
              <div class="bar"><i style="width:66%"></i></div>
            </div>
            <div class="xp">3269<small>-1626</small></div>
          </div>
          <div class="lb-row me">
            <div class="rk">4</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:57%"></i></div>
            </div>
            <div class="xp">2830<small>-2101</small></div>
          </div>'''

EDITS = [
    # 기준 시각
    ('<div class="snap"><i></i>SNAPSHOT · 12.09 15:00</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.09 18:00</div>', 1),
    ('<span>5개 방 · 12.09 15:00 기준</span>',
     '<span>5개 방 · 12.09 18:00 기준</span>', 1),
    ('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.09 15:00 기준</p>',
     '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.09 18:00 기준</p>', 3),
    ('<p class="foot">무료 계정 · 하트 5/5 · 보석 17,810개 · 12-09 15:00 기준</p>',
     '<p class="foot">무료 계정 · 하트 5/5 · 보석 17,810개 · 12-09 18:00 기준</p>', 1),
    # 지도·방 목록·말풍선
    ('<span class="chip p"><i></i>리그 4위 · 2,820 XP</span>',
     '<span class="chip p"><i></i>리그 4위 · 2,830 XP</span>', 1),
    ('<span class="desc">815일 연속 · 리그 4위 2,820 XP (-2,111)</span>',
     '<span class="desc">815일 연속 · 리그 4위 2,830 XP (-2,101)</span>', 1),
    ('🦉 듀오링고 4위 · -2,111 추격 중',
     '🦉 듀오링고 4위 · -2,101 추격 중', 2),
    # 리더보드 표
    (OLD_LB, NEW_LB, 1),
    # 순위 메모
    (OLD_NOTE, NEW_NOTE, 1),
    ('<div class="tm" style="font-size:12px">4위 · 1위 -2,111 추격</div>',
     '<div class="tm" style="font-size:12px">4위 · 1위 -2,101 추격</div>', 1),
    # 오늘의 루틴 메모
    (OLD_RT, NEW_RT, 1),
    # 대화·말풍선 스크립트
    ("'리그 4위 2,820 XP · 1위와 -2,111 차!'",
     "'리그 4위 2,830 XP · 1위와 -2,101 차!'", 1),
    ("['owl', '815일 연속 스트릭! 새 주간 리그는 2,820 XP로 4위, 1위와 -2,111점 차예요 🦉', 42],",
     "['owl', '815일 연속 스트릭! 새 주간 리그는 2,830 XP로 4위, 1위와 -2,101점 차예요 🦉', 42],", 1),
    ("'1위와 -2,111점 차예요. 4위이고 3위까지 -285점이에요 🦉',",
     "'1위와 -2,101점 차예요. 4위이고 3위까지 -439점이에요 🦉',", 1),
    ("var STATUS_VER = '20261209_1500';",
     "var STATUS_VER = '20261209_1800';", 1),
]

for path in TARGETS:
    with io.open(path, encoding="utf-8") as f:
        html = f.read()
    for old, new, count in EDITS:
        found = html.count(old)
        if found != count:
            raise SystemExit("[MISS] %s: %d회 발견 (기대 %d): %s" % (path, found, count, old[:90]))
        html = html.replace(old, new, count)
    with io.open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("OK", path)
