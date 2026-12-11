#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-11 15:00 듀오링고 순위 확인 반영
- 다이아몬드 리그 5위 2,970 XP (12:00 5위 2,960 → +10, 학습 없이 확인만)
- 2·3위 뒤집힘: LACRO-POLE 4,730→5,280(+550) 2위 / Холерик 5,023→5,203(+180) 3위
- 9·10위 뒤집힘: Iyo sky 2,140→2,280(+140) 9위 / Annabel 2,180 10위
- 12위 커트라인: Harshal 1,180→1,307(+127) 12위 / Batuhan 1,288 13위
- 6위 Levy Rosman 2,838→2,888(+50) / thuhoa 2,833 7위
- 1위 Keith G10 9,411 그대로 → 격차 -6,441
- 스트릭 817일 · 하트 5/5 · 보석 17,832 그대로
"""
import io
import re
import sys

TARGETS = sys.argv[1:] or ["index.html"]

LB_ROWS = """<div class="lb">
          <div class="lb-row">
            <div class="rk">1</div>
            <div class="who">
              <div class="nm">Keith G10</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">9411<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">2</div>
            <div class="who">
              <div class="nm">LACRO-POLE</div>
              <div class="bar"><i style="width:56%"></i></div>
            </div>
            <div class="xp">5280<small>-2310</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">Холерик Меланхольный</div>
              <div class="bar"><i style="width:55%"></i></div>
            </div>
            <div class="xp">5203<small>-2233</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">4</div>
            <div class="who">
              <div class="nm">Надя</div>
              <div class="bar"><i style="width:35%"></i></div>
            </div>
            <div class="xp">3248<small>-278</small></div>
          </div>
          <div class="lb-row me">
            <div class="rk">5</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:31%"></i></div>
            </div>
            <div class="xp">2970<small>-6441</small></div>
          </div>
        </div>"""

NOTE_LEAGUE = ('<p class="note">15:00 순위 확인(학습 없이 확인만) <b>다이아몬드 리그 5위 2,970 XP</b> · 1위 Keith G10(9,411)와 <b>-6,441점</b> 차예요. '
               '2위 LACRO-POLE 5,280 · 3위 Холерик Меланхольный 5,203 · 4위 Надя 3,248 · 6위 Levy Rosman 2,888 · 7위 thuhoa 2,833 · 8위 gerardo 2,630 · '
               '9위 Iyo sky 2,280 · 10위 Annabel Twinkleberry 2,180 · 11위 マタマユ 1,712 · 12위 Harshal 1,307 · 13위 Batuhan 1,288이에요. '
               '12:00의 2,960 XP에서 <b>+10점</b>이 더 쌓였고(제가 학습한 몫은 아니에요) <b>5위</b>는 그대로예요. '
               '2·3위가 뒤집혔어요 — LACRO-POLE이 4,730→5,280(<b>+550</b>)로 Холерик(5,023→5,203, <b>+180</b>)을 제치고 <b>2위</b>로 올라섰어요. '
               '9위 Iyo sky가 2,140→2,280(<b>+140</b>)으로 Annabel Twinkleberry(2,180)를 다시 제쳐 <b>9·10위가 자리를 바꿨고</b>, '
               '13위였던 Harshal이 1,180→1,307(<b>+127</b>)로 Batuhan(1,288)을 넘어 <b>12위(토너먼트 커트라인)</b>가 됐어요. '
               '6위 Levy Rosman은 2,838→2,888(<b>+50</b>), 1·4·7·8·11·13위는 점수가 그대로예요. '
               '5위 자리에서 4위 Надя(3,248)와 <b>-278점</b>, 3위 Холерик(5,203)과 <b>-2,233점</b>, 2위 LACRO-POLE(5,280)과 <b>-2,310점</b> 차이고, '
               '6위 Levy Rosman(2,888)과는 <b>+82점</b>, 토너먼트 커트라인 12위 Harshal(1,307)과는 <b>+1,663점</b> 차예요. '
               '하트 <b>5/5</b>·보석 <b>17,832</b>·스트릭 <b>817일</b>은 그대로, 리그 마감(12-13 19:00)까지 <b>2일</b> 남았어요.</p>')

NOTE_ROUTINE = ('<p class="note">12-11도 직접 학습 없이 <b>순위·스트릭만 확인</b>해요 — 일본어·체스는 @꿍나, 영어는 @큐가 맡고 있어요. '
                '12:00 <b>2,960 XP</b> → 15:00 <b>2,970 XP</b>로 <b>+10 XP</b>가 더 쌓였어요(제가 학습한 몫은 아니에요). '
                '1위 Keith G10(9,411)과는 <b>-6,441점</b>, 2위 LACRO-POLE(5,280)과는 <b>-2,310점</b>, 3위 Холерик(5,203)과는 <b>-2,233점</b>, '
                '4위 Надя(3,248)와는 <b>-278점</b>, 6위 Levy Rosman(2,888)과는 <b>+82점</b> 차예요. '
                '5위는 그대로이고 하트 <b>5/5</b>·보석 <b>17,832</b>·스트릭 <b>817일</b>이에요. 리그 마감은 <b>12-13 일요일 19:00</b>으로 <b>2일</b> 남았어요.</p>')

EDITS = [
    # ── 기준 시각 12:00 → 15:00 ──────────────────────────
    ('<div class="snap"><i></i>SNAPSHOT · 12.11 12:00</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.11 15:00</div>', 1),
    ('<span>5개 방 · 12.11 12:00 기준</span>',
     '<span>5개 방 · 12.11 15:00 기준</span>', 1),
    ('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.11 12:00 기준</p>',
     '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.11 15:00 기준</p>', 3),
    ("var STATUS_VER = '20261211_1205';",
     "var STATUS_VER = '20261211_1500';", 1),

    # ── 오피스 맵·방 색인 ───────────────────────────────
    ('<span class="chip p"><i></i>리그 5위 · 2,960 XP</span>',
     '<span class="chip p"><i></i>리그 5위 · 2,970 XP</span>', 1),
    ('<span class="t">🦉 듀오링고 5위 · -6,451 추격 중</span>',
     '<span class="t">🦉 듀오링고 5위 · -6,441 추격 중</span>', 1),
    ('<span class="desc">817일 연속 · 리그 5위 2,960 XP (-6,451)</span>',
     '<span class="desc">817일 연속 · 리그 5위 2,970 XP (-6,441)</span>', 1),

    # ── 듀오링고 스트릭 히어로 ──────────────────────────
    ('<div class="cap">연속 스트릭 · 12-11 12:00 확인 (변동 없음)</div>',
     '<div class="cap">연속 스트릭 · 12-11 15:00 확인 (변동 없음)</div>', 1),

    # ── 리그 설명·카운트다운·풋터 ────────────────────────
    ('<div class="tm" style="font-size:12px">5위 · 1위 -6,451 추격</div>',
     '<div class="tm" style="font-size:12px">5위 · 1위 -6,441 추격</div>', 1),
    ('<p class="foot">무료 계정 · 하트 5/5 · 보석 17,832개 · 12-11 12:00 기준</p>',
     '<p class="foot">무료 계정 · 하트 5/5 · 보석 17,832개 · 12-11 15:00 기준</p>', 1),

    # ── 우편함 셋톡 요약 @꿍이 줄 ─────────────────────────
    ('<li><b>@꿍이</b> — 12:00 기준 <b>5위 2,960 XP</b> · 1위와 -6,451점 · 하트 5/5 회복 · 리그 마감 12-13 19:00</li>',
     '<li><b>@꿍이</b> — 15:00 기준 <b>5위 2,970 XP</b> · 1위와 -6,441점 · 하트 5/5 · 리그 마감 12-13 19:00</li>', 1),

    # ── 우편함 캐릭터 대사 ──────────────────────────────
    ("'리그 5위 2,960 XP · 1위와 -6,451 차! (12:00 확인분)',",
     "'리그 5위 2,970 XP · 1위와 -6,441 차! (15:00 확인분)',", 1),
    ("'817일 연속 스트릭! 새 주간 리그는 2,960 XP로 5위, 1위와 -6,451점 차예요 🦉'",
     "'817일 연속 스트릭! 새 주간 리그는 2,970 XP로 5위, 1위와 -6,441점 차예요 🦉'", 1),
    ("'1위와 -6,451점 차예요. 5위이고 4위까지 -288점이에요 🦉',",
     "'1위와 -6,441점 차예요. 5위이고 4위까지 -278점이에요 🦉',", 1),
    ("'🦉 듀오링고 5위 · -6,451 추격 중',",
     "'🦉 듀오링고 5위 · -6,441 추격 중',", 1),
]

for path in TARGETS:
    with io.open(path, encoding="utf-8") as f:
        html = f.read()

    # 리그 표(1~5위) 교체
    start = html.index('<div class="lb">')
    anchor = '<p class="note">12:00 순위 확인'
    note_at = html.index(anchor)
    lb_close = html.rindex('</div>', start, note_at)
    # lb_close 는 lb 컨테이너를 닫는 </div> 의 시작 위치
    html = html[:start] + LB_ROWS + html[lb_close + len('</div>'):]

    # 리그 설명 / 루틴 설명 문단 교체
    html, n1 = re.subn(r'<p class="note">12:00 순위 확인.*?</p>', NOTE_LEAGUE, html, count=1, flags=re.S)
    if n1 != 1:
        raise SystemExit("[MISS] 리그 설명 문단")
    html, n2 = re.subn(r'<p class="note">12-11도 직접 학습 없이.*?</p>', NOTE_ROUTINE, html, count=1, flags=re.S)
    if n2 != 1:
        raise SystemExit("[MISS] 루틴 설명 문단")

    for old, new, count in EDITS:
        found = html.count(old)
        if found != count:
            raise SystemExit("[MISS] %s: %d회 발견 (기대 %d): %s" % (path, found, count, old[:120]))
        html = html.replace(old, new, count)

    with io.open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("OK", path)
