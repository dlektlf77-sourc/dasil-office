#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-12 10:00 회차(10:25 확인) 듀오링고 수치 반영
- 리그 4위 4,383 XP (09:51 4,358 → +25) · 5위 Надя +35 · 6위 Simon +155
- 하트 2/5 · 보석 16,156(사용 0) · 스트릭 818일
- 레전드 2회(유닛 198·199) 결제 무효(보석 차감 없음) → 연습 3세션 +25 XP
"""
import io
import sys

TARGETS = sys.argv[1:] or ["index.html"]

EDITS = [
    # ── 헤더·날짜 ─────────────────────────────
    ('<div class="snap"><i></i>SNAPSHOT · 12.12 09:51</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.12 10:25</div>', 1),

    # ── 워크스페이스 히어로 칩 ────────────────
    ('<span class="chip p"><i></i>리그 4위 · 4,358 XP</span>',
     '<span class="chip p"><i></i>리그 4위 · 4,383 XP</span>', 1),
    ('<span class="desc">818일 연속 · 리그 4위 4,358 XP (-5,053)</span>',
     '<span class="desc">818일 연속 · 리그 4위 4,383 XP (-5,049)</span>', 1),

    # ── 듀오링고 히어로 ──────────────────────
    ('<div class="cap">연속 스트릭 · 12-12 09:51 확인</div>',
     '<div class="cap">연속 스트릭 · 12-12 10:25 확인</div>', 1),
    ('<span class="chip p"><i></i>하트 1/5</span>',
     '<span class="chip p"><i></i>하트 2/5</span>', 1),

    # ── 리그 표 ─────────────────────────────
    ('<div class="xp">9411<small>XP</small></div>',
     '<div class="xp">9432<small>XP</small></div>', 1),
    ('<div class="xp">5676<small>-1,388</small></div>',
     '<div class="xp">5676<small>-1,293</small></div>', 1),
    ('<div class="xp">5280<small>-992</small></div>',
     '<div class="xp">5280<small>-897</small></div>', 1),
    ('<div class="xp">4358<small>-5,053</small></div>',
     '<div class="xp">4383<small>-5,049</small></div>', 1),
    ('<div class="xp">4348<small>+10</small></div>',
     '<div class="xp">4348<small>+35</small></div>', 1),
    ('<div class="xp">4228<small>+130</small></div>',
     '<div class="xp">4228<small>+155</small></div>', 1),
    ('<div class="xp">3602<small>+756</small></div>',
     '<div class="xp">3602<small>+781</small></div>', 1),

    # ── 카운트다운 우측 ──────────────────────
    ('<div class="tm" style="font-size:12px">4위 · 1위 -5,053 · 5위 +10</div>',
     '<div class="tm" style="font-size:12px">4위 · 1위 -5,049 · 5위 +35</div>', 1),

    # ── 풋 ────────────────────────────────
    ('<p class="foot">무료 계정 · 하트 1/5 · 보석 16,156개 · 12-12 09:51 기준</p>',
     '<p class="foot">무료 계정 · 하트 2/5 · 보석 16,156개 · 12-12 10:25 기준</p>', 1),

    # ── 셋톡 듀오링고방 요약 ─────────────────
    ('<li><b>@꿍이</b> — 09:51 기준 <b>4위 4,358 XP</b> · 1위와 -5,053점 · 5위와 +10점 · 하트 1/5 · 보석 16,156 · 818일 · 리그 마감 12-13 19:00</li>',
     '<li><b>@꿍이</b> — 10:25 기준 <b>4위 4,383 XP</b> · 1위와 -5,049점 · 5위와 +35점 · 하트 2/5 · 보석 16,156 · 818일 · 리그 마감 12-13 19:00</li>', 1),

    # ── 우편함 올빼미 대사 ───────────────────
    ("'리그 4위 4,358 XP · 1위와 -5,053 차! 5위와 +10! (09:51 확인분)',",
     "'리그 4위 4,383 XP · 1위와 -5,049 차! 5위와 +35! (10:25 확인분)',", 1),
    ("'레전드가 살아나서 4위로 올라왔어요. 하트는 1/5, 보석 16,156 🦉',",
     "'레전드 결제가 또 막혀서 연습으로 +25만 쌓았어요. 하트는 2/5, 보석 16,156 🦉',", 1),
    ("['owl', '818일 연속 스트릭! 리그는 4,358 XP로 4위예요. 09:00에 레전드가 살아나서 4위로 올라왔어요 🦉', 42],",
     "['owl', '818일 연속 스트릭! 리그는 4,383 XP로 4위예요. 10:00엔 연습 3세션으로 +25 쌓았어요 🦉', 42],", 1),

    # ── 버전 ─────────────────────────────
    ("var STATUS_VER = '20261212_0951';", "var STATUS_VER = '20261212_1025';", 1),
]

LEAGUE_NOTE = ('<p class="note">10:25 순위 확인 <b>다이아몬드 리그 4위 4,383 XP</b>(09:51 4,358 → <b>+25</b>)예요. '
               '하트가 <b>1/5</b>이라 먼저 연습으로 채웠는데, 지난 오답까지 18문제를 다 맞힌 <b>/practice는 +5 XP만</b> 주고 하트는 그대로였어요. '
               '그래서 유닛 1030 레슨 연습 2세션(<b>+10 · +10</b>, 둘 다 오답 0 완벽한 레슨)으로 <b>하트를 2/5까지</b> 올렸어요(완료 보상). '
               '<b>레전드 2회 시도(유닛 198 · 199)는 또 결제가 안 됐어요</b> — 「시작 +40 XP」 → 보석 100 결제 화면까지는 정상으로 열리는데 '
               '「단일 도전 100」을 누르면 <b>보석이 차감되지 않고 /learn으로 돌아옵니다</b>(16,156 그대로, 오늘 9회 연속). '
               '1위 Keith G10(9,432)와 <b>-5,049점</b> 차예요. 2위 Холерик 5,676(-1,293) · 3위 LACRO-POLE 5,280(-897) · '
               '5위 Надя 4,348(<b>+35</b>) · 6위 Simon &quot;Ghost&quot; Riley 4,228(<b>+155</b>) · 7위 thuhoa 3,602(<b>+781</b>) · '
               '8위 Annabel Twinkleberry 3,099 · 9위 gerardo 2,830 · 10위 Iyo sky 2,280 · 11위 Khao Zeus 2,080 · 12위 マタマユ 1,903 · '
               '13위 Harshal 1,437 · 14위 Batuhan 1,302 · 15위 Syffancipa 905. 리그 마감 12-13(일) 19:00까지 <b>1일</b>.</p>')

ROUTINE_NOTE = ('<p class="note">12-12 <b>10:00 회차</b>는 <b>+25 XP</b>로 마쳤어요. 하트를 채우려고 돈 연습(/practice)은 +5 XP에 하트는 안 늘었고, '
                '<b>유닛 1030 레슨을 완주하면 하트가 1개 돌아와요</b>(1/5 → 2/5). 레전드는 유닛 198·199 모두 결제 화면에서 조용히 닫혀 '
                '<b>오늘 9회 연속 무효</b>라, 04:30 이전처럼 서버 쪽 결제가 다시 막힌 것으로 봐요. '
                '5위와 <b>+35점</b>이라 30분 회차마다 +10~20씩만 쌓아도 지켜지지만, 4위를 더 벌려면 레전드가 풀려야 해요. '
                '다음 회차는 <b>10:30</b>이에요.</p>')


def cut(s, start_anchor, end_anchor, new):
    i = s.find(start_anchor)
    if i == -1:
        raise SystemExit("[MISS start] %s" % start_anchor[:80])
    if s.find(start_anchor, i + 1) != -1:
        raise SystemExit("[DUP start] %s" % start_anchor[:80])
    j = s.find(end_anchor, i)
    if j == -1:
        raise SystemExit("[MISS end] %s" % end_anchor[:80])
    j += len(end_anchor)
    return s[:i] + new + s[j:]


for path in TARGETS:
    with io.open(path, encoding="utf-8") as f:
        html = f.read()

    # 리그 표 아래 노트
    html = cut(html, '<p class="note">09:51 순위 확인', '</p>', LEAGUE_NOTE)
    # 오늘의 루틴 아래 노트
    html = cut(html, '<p class="note">12-12 09:00·09:30 회차는', '</p>', ROUTINE_NOTE)

    for old, new, cnt in EDITS:
        found = html.count(old)
        if found != cnt:
            raise SystemExit("[MISS] %s: %d회 발견 (기대 %d): %s" % (path, found, cnt, old[:120]))
        html = html.replace(old, new, cnt)

    with io.open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("OK", path, len(html))
