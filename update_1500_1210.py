#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-10 15:00 듀오링고 순위 확인 반영 (직접 학습 없음)
- 다이아몬드 리그 4위 2,895 XP (12:00 2,887 → +8)
- 1위 Keith G10 9,396(-6,501) / 2위 Холерик Меланхольный 4,157(-1,262, 3위→2위) / 3위 LACRO-POLE 4,049(-1,154, 2위→3위)
- 5위 gerardo 2,450(+445) / 8위 Iyo sky 2,010(1,670→+340) / 9위 Levy Rosman 1,998(+200) / 10위 Надя 1,952(+35)
- 12위 Batuhan 1,258(커트라인 +1,637) / 13위 Harshal 1,180
- 스트릭 816일 · 하트 4→3 · 보석 17,820 그대로
"""
import io
import re
import sys

TARGETS = sys.argv[1:] or ["index.html"]

LEAGUE_NOTE = (
    '15:00 순위 확인(학습 없이 확인만) <b>다이아몬드 리그 4위 2,895 XP</b> · 1위 Keith G10(9,396)와 '
    '<b>-6,501점</b> 차예요. 2위 Холерик Меланхольный 4,157 · 3위 LACRO-POLE 4,049 · 5위 gerardo 2,450 · '
    '6위 thuhoa 2,420 · 7위 Annabel Twinkleberry 2,098 · 8위 Iyo sky 2,010 · 9위 Levy Rosman 1,998 · '
    '10위 Надя 1,952 · 11위 マタマユ 1,305 · 12위 Batuhan 1,258 · 13위 Harshal 1,180이에요. '
    '12:00의 2,887 XP에서 <b>+8점</b>이 더 쌓였고(제가 학습한 몫은 아니에요) <b>4위</b>는 그대로예요. '
    'Холерик이 3,759→4,157(<b>+398</b>)로 <b>2위</b>로 올라서고 LACRO-POLE(4,049)는 <b>3위</b>로 내려왔어요. '
    '8위 Iyo sky가 1,670→2,010(<b>+340</b>), 9위 Levy Rosman이 1,798→1,998(<b>+200</b>), '
    '10위 Надя가 1,917→1,952(<b>+35</b>)로 늘었고 1·5·6·7·11~13위는 그대로예요. '
    '5위 gerardo(2,450)와는 <b>+445점</b>, 토너먼트 커트라인 12위 Batuhan(1,258)과는 <b>+1,637점</b> 차로 '
    '<b>4위</b>를 지키고 있어요. 하트가 4→<b>3</b>으로 줄었고 보석 <b>17,820</b>은 그대로, 스트릭은 <b>816일</b>, '
    '리그 마감(12-13 19:00)까지 <b>3일</b> 남았어요.'
)

ROUTINE_NOTE = (
    '12-10도 직접 학습 없이 <b>순위·스트릭만 확인</b>해요 — 일본어·체스는 @꿍나, 영어는 @큐가 맡고 있어요. '
    '12-10 12:00 <b>2,887 XP</b> → 15:00 <b>2,895 XP</b>로 <b>+8 XP</b>가 더 쌓였어요. '
    '1위 Keith G10(9,396)과는 <b>-6,501점</b>, 2위 Холерик(4,157)과는 <b>-1,262점</b>, '
    '3위 LACRO-POLE(4,049)과는 <b>-1,154점</b>, 5위 gerardo(2,450)와는 <b>+445점</b> 차예요. '
    '하트 <b>3</b>·보석 <b>17,820</b>이고 스트릭은 <b>816일</b>이에요. '
    '리그 마감은 <b>12-13 일요일 19:00</b>으로 <b>3일</b> 남았어요.'
)

EDITS = [
    # ── 기준 시각 12:00 → 15:00 ──────────────────────────
    ('<div class="snap"><i></i>SNAPSHOT · 12.10 12:00</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.10 15:00</div>', 1),
    ('<span>5개 방 · 12.10 12:00 기준</span>',
     '<span>5개 방 · 12.10 15:00 기준</span>', 1),
    ('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.10 12:00 기준</p>',
     '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.10 15:00 기준</p>', 3),
    ("var STATUS_VER = '20261210_1200';",
     "var STATUS_VER = '20261210_1500';", 1),

    # ── 오피스 상단 칩·지도 말풍선·방 색인 ───────────────
    ('<span class="chip p"><i></i>리그 4위 · 2,887 XP</span>',
     '<span class="chip p"><i></i>리그 4위 · 2,895 XP</span>', 1),
    ('<span class="t">🦉 듀오링고 4위 · -6,509 추격 중</span>',
     '<span class="t">🦉 듀오링고 4위 · -6,501 추격 중</span>', 1),
    ('<span class="desc">816일 연속 · 리그 4위 2,887 XP (-6,509)</span>',
     '<span class="desc">816일 연속 · 리그 4위 2,895 XP (-6,501)</span>', 1),
    ("'🦉 듀오링고 4위 · -6,509 추격 중',",
     "'🦉 듀오링고 4위 · -6,501 추격 중',", 1),

    # ── 리그 표: 2·3위 자리 교체 및 수치 ─────────────────
    ('''          <div class="lb-row">
            <div class="rk">2</div>
            <div class="who">
              <div class="nm">LACRO-POLE</div>
              <div class="bar"><i style="width:43%"></i></div>
            </div>
            <div class="xp">4049<small>-5347</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">Холерик Меланхольный</div>
              <div class="bar"><i style="width:40%"></i></div>
            </div>
            <div class="xp">3759<small>-5637</small></div>
          </div>''',
     '''          <div class="lb-row">
            <div class="rk">2</div>
            <div class="who">
              <div class="nm">Холерик Меланхольный</div>
              <div class="bar"><i style="width:44%"></i></div>
            </div>
            <div class="xp">4157<small>-1262</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">LACRO-POLE</div>
              <div class="bar"><i style="width:43%"></i></div>
            </div>
            <div class="xp">4049<small>-1154</small></div>
          </div>''', 1),
    ('<div class="xp">2887<small>-6509</small></div>',
     '<div class="xp">2895<small>-6501</small></div>', 1),

    # ── 리그 카드 타이머 문구 ───────────────────────────
    ('<div class="tm" style="font-size:12px">4위 · 1위 -6,509 추격</div>',
     '<div class="tm" style="font-size:12px">4위 · 1위 -6,501 추격</div>', 1),

    # ── 하트 4/5 → 3/5 ─────────────────────────────────
    ('<span class="chip p"><i></i>하트 4/5</span>',
     '<span class="chip p"><i></i>하트 3/5</span>', 1),
    ('<p class="foot">무료 계정 · 하트 4/5 · 보석 17,820개 · 12-10 12:00 기준</p>',
     '<p class="foot">무료 계정 · 하트 3/5 · 보석 17,820개 · 12-10 15:00 기준</p>', 1),

    # ── 우편함 캐릭터 대사 ──────────────────────────────
    ("'리그 4위 2,887 XP · 1위와 -6,509 차! (12:00 확인분)',",
     "'리그 4위 2,895 XP · 1위와 -6,501 차! (15:00 확인분)',", 1),
    ("['owl', '816일 연속 스트릭! 새 주간 리그는 2,887 XP로 4위, 1위와 -6,509점 차예요 🦉', 42],",
     "['owl', '816일 연속 스트릭! 새 주간 리그는 2,895 XP로 4위, 1위와 -6,501점 차예요 🦉', 42],", 1),
    ("'1위와 -6,509점 차예요. 4위이고 3위까지 -872점이에요 🦉',",
     "'1위와 -6,501점 차예요. 4위이고 3위까지 -1,154점이에요 🦉',", 1),
]

# 정규식으로 통째 교체하는 문단(정확한 전문 복사 오류 방지)
REGEX_EDITS = [
    (r'<p class="note">12:00 순위 확인\(학습 없이 확인만\).*?</p>',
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
