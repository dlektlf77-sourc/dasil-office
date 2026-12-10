#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-10 18:00 듀오링고 순위 확인 반영 (직접 학습 없음)
- 다이아몬드 리그 4위 2,905 XP (15:00 2,895 → +10)
- 1위 Keith G10 9,396(-6,491) / 2위 Холерик Меланхольный 4,323(-1,418, +166) / 3위 LACRO-POLE 4,049(-1,144)
- 5위 thuhoa 2,788(+117, 6위→5위) / 6위 gerardo 2,450(+455, 5위→6위) / 7위 Надя 2,300(+605, +348) /
  8위 Levy Rosman 2,198(+707, +200) / 9위 Annabel Twinkleberry 2,120(+785, +22) / 10위 Iyo sky 2,010
- 12위 Batuhan 1,258(커트라인 +1,647) / 13위 Harshal 1,180(강등 구간 +1,725)
- 스트릭 816일 · 하트 3 → 4 · 보석 17,820 → 17,825
"""
import io
import re
import sys

TARGETS = sys.argv[1:] or ["index.html"]

LEAGUE_NOTE = (
    '18:00 순위 확인(학습 없이 확인만) <b>다이아몬드 리그 4위 2,905 XP</b> · 1위 Keith G10(9,396)와 '
    '<b>-6,491점</b> 차예요. 2위 Холерик Меланхольный 4,323 · 3위 LACRO-POLE 4,049 · 5위 thuhoa 2,788 · '
    '6위 gerardo 2,450 · 7위 Надя 2,300 · 8위 Levy Rosman 2,198 · 9위 Annabel Twinkleberry 2,120 · '
    '10위 Iyo sky 2,010 · 11위 マタマユ 1,383 · 12위 Batuhan 1,258 · 13위 Harshal 1,180이에요. '
    '15:00의 2,895 XP에서 <b>+10점</b>이 더 쌓였고(제가 학습한 몫은 아니에요) <b>4위</b>는 그대로예요. '
    '5·6위가 뒤집혀서 thuhoa가 2,420→2,788(<b>+368</b>)로 <b>5위</b>, gerardo(2,450)는 <b>6위</b>가 됐어요. '
    '10위였던 Надя가 1,952→2,300(<b>+348</b>)으로 <b>7위</b>, Levy Rosman이 1,998→2,198(<b>+200</b>)으로 <b>8위</b>, '
    'Annabel Twinkleberry가 2,098→2,120(<b>+22</b>)으로 <b>9위</b>로 올라섰어요. '
    'Холерик이 4,157→4,323(<b>+166</b>)으로 2위를 굳혔고 1·3·10위는 그대로예요. '
    '5위 thuhoa(2,788)와는 <b>+117점</b>, 토너먼트 커트라인 12위 Batuhan(1,258)과는 <b>+1,647점</b> 차로 '
    '<b>4위</b>를 지키고 있어요. 하트가 3→<b>4</b>로 회복됐고 보석은 17,820→<b>17,825</b>(+5), 스트릭은 <b>816일</b>, '
    '리그 마감(12-13 19:00)까지 <b>3일</b> 남았어요.'
)

ROUTINE_NOTE = (
    '12-10도 직접 학습 없이 <b>순위·스트릭만 확인</b>해요 — 일본어·체스는 @꿍나, 영어는 @큐가 맡고 있어요. '
    '12-10 15:00 <b>2,895 XP</b> → 18:00 <b>2,905 XP</b>로 <b>+10 XP</b>가 더 쌓였어요. '
    '1위 Keith G10(9,396)과는 <b>-6,491점</b>, 2위 Холерик(4,323)과는 <b>-1,418점</b>, '
    '3위 LACRO-POLE(4,049)과는 <b>-1,144점</b>, 5위 thuhoa(2,788)와는 <b>+117점</b> 차예요. '
    '하트 <b>4</b>·보석 <b>17,825</b>이고 스트릭은 <b>816일</b>이에요. '
    '리그 마감은 <b>12-13 일요일 19:00</b>으로 <b>3일</b> 남았어요.'
)

EDITS = [
    # ── 기준 시각 15:00 → 18:00 ──────────────────────────
    ('<div class="snap"><i></i>SNAPSHOT · 12.10 15:00</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.10 18:00</div>', 1),
    ('<span>5개 방 · 12.10 15:00 기준</span>',
     '<span>5개 방 · 12.10 18:00 기준</span>', 1),
    ('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.10 15:00 기준</p>',
     '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.10 18:00 기준</p>', 3),
    ("var STATUS_VER = '20261210_1500';",
     "var STATUS_VER = '20261210_1800';", 1),

    # ── 오피스 상단 칩·지도 말풍선·방 색인 ───────────────
    ('<span class="chip p"><i></i>리그 4위 · 2,895 XP</span>',
     '<span class="chip p"><i></i>리그 4위 · 2,905 XP</span>', 1),
    ('<span class="t">🦉 듀오링고 4위 · -6,501 추격 중</span>',
     '<span class="t">🦉 듀오링고 4위 · -6,491 추격 중</span>', 1),
    ('<span class="desc">816일 연속 · 리그 4위 2,895 XP (-6,501)</span>',
     '<span class="desc">816일 연속 · 리그 4위 2,905 XP (-6,491)</span>', 1),
    ("'🦉 듀오링고 4위 · -6,501 추격 중',",
     "'🦉 듀오링고 4위 · -6,491 추격 중',", 1),

    # ── 리그 표: 2위 수치·막대, 내 점수 ──────────────────
    ('<div class="xp">4157<small>-1262</small></div>',
     '<div class="xp">4323<small>-1418</small></div>', 1),
    ('<div class="nm">Холерик Меланхольный</div>\n              <div class="bar"><i style="width:44%"></i></div>',
     '<div class="nm">Холерик Меланхольный</div>\n              <div class="bar"><i style="width:46%"></i></div>', 1),
    ('<div class="xp">4049<small>-1154</small></div>',
     '<div class="xp">4049<small>-1144</small></div>', 1),
    ('<div class="xp">2895<small>-6501</small></div>',
     '<div class="xp">2905<small>-6491</small></div>', 1),

    # ── 리그 카드 타이머 문구 ───────────────────────────
    ('<div class="tm" style="font-size:12px">4위 · 1위 -6,501 추격</div>',
     '<div class="tm" style="font-size:12px">4위 · 1위 -6,491 추격</div>', 1),

    # ── 하트 3/5 → 4/5, 보석 17,820 → 17,825 ────────────
    ('<span class="chip p"><i></i>하트 3/5</span>',
     '<span class="chip p"><i></i>하트 4/5</span>', 1),
    ('<span class="chip g"><i></i>보석 17,820</span>',
     '<span class="chip g"><i></i>보석 17,825</span>', 1),
    ('<p class="foot">무료 계정 · 하트 3/5 · 보석 17,820개 · 12-10 15:00 기준</p>',
     '<p class="foot">무료 계정 · 하트 4/5 · 보석 17,825개 · 12-10 18:00 기준</p>', 1),

    # ── 우편함 캐릭터 대사 ──────────────────────────────
    ("'리그 4위 2,895 XP · 1위와 -6,501 차! (15:00 확인분)',",
     "'리그 4위 2,905 XP · 1위와 -6,491 차! (18:00 확인분)',", 1),
    ("['owl', '816일 연속 스트릭! 새 주간 리그는 2,895 XP로 4위, 1위와 -6,501점 차예요 🦉', 42],",
     "['owl', '816일 연속 스트릭! 새 주간 리그는 2,905 XP로 4위, 1위와 -6,491점 차예요 🦉', 42],", 1),
    ("'1위와 -6,501점 차예요. 4위이고 3위까지 -1,154점이에요 🦉',",
     "'1위와 -6,491점 차예요. 4위이고 3위까지 -1,144점이에요 🦉',", 1),
]

# 정규식으로 통째 교체하는 문단(정확한 전문 복사 오류 방지)
REGEX_EDITS = [
    (r'<p class="note">15:00 순위 확인\(학습 없이 확인만\).*?</p>',
     '<p class="note">' + LEAGUE_NOTE + '</p>', 1),
    (r'<p class="note">12-10도 직접 학습 없이.*?</p>',
     '<p class="note">' + ROUTINE_NOTE + '</p>', 1),
]

for path in TARGETS:
    with io.open(path, encoding="utf-8") as f:
        html = f.read()
    for old, new, count in EDITS:
        found = html.count(old)
        if found != count:
            raise SystemExit("[MISS] %s: %d회 발견 (기대 %d): %s" % (path, found, count, old[:120]))
        html = html.replace(old, new, count)
    for pat, new, count in REGEX_EDITS:
        matches = re.findall(pat, html, flags=re.S)
        if len(matches) != count:
            raise SystemExit("[MISS-re] %s: %d회 발견 (기대 %d): %s" % (path, len(matches), count, pat))
        html = re.sub(pat, lambda m: new, html, count=count, flags=re.S)
    with io.open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("OK", path)
