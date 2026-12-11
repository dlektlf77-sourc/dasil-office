#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-11 18:00 듀오링고 순위 확인 반영
- 다이아몬드 리그 7위 3,025 XP (15:00 5위 2,970 → +55, 학습 없이 확인만)
- 1위 Keith G10 9,411 그대로 → 격차 -6,386
- 2·3위 재역전: Холерик Меланхольный 5,459(+256) 2위 / LACRO-POLE 5,280 3위
- 4위 Надя 3,992(+744), 5위 Simon "Ghost" Riley 3,068 새 진입, 6위 thuhoa 3,034(+201)
- 15:00 6위 Levy Rosman(2,888)은 상위 15명 목록에서 사라짐
- 스트릭 817일 · 하트 5/5 · 보석 17,837(+5)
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
              <div class="nm">Холерик Меланхольный</div>
              <div class="bar"><i style="width:58%"></i></div>
            </div>
            <div class="xp">5459<small>-2434</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">LACRO-POLE</div>
              <div class="bar"><i style="width:56%"></i></div>
            </div>
            <div class="xp">5280<small>-2255</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">4</div>
            <div class="who">
              <div class="nm">Надя</div>
              <div class="bar"><i style="width:42%"></i></div>
            </div>
            <div class="xp">3992<small>-967</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">5</div>
            <div class="who">
              <div class="nm">Simon &quot;Ghost&quot; Riley</div>
              <div class="bar"><i style="width:33%"></i></div>
            </div>
            <div class="xp">3068<small>-43</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">6</div>
            <div class="who">
              <div class="nm">thuhoa</div>
              <div class="bar"><i style="width:32%"></i></div>
            </div>
            <div class="xp">3034<small>-9</small></div>
          </div>
          <div class="lb-row me">
            <div class="rk">7</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:32%"></i></div>
            </div>
            <div class="xp">3025<small>-6386</small></div>
          </div>
        </div>"""

NOTE_LEAGUE = ('<p class="note">18:00 순위 확인(학습 없이 확인만) <b>다이아몬드 리그 7위 3,025 XP</b> · 1위 Keith G10(9,411)와 <b>-6,386점</b> 차예요. '
               '2위 Холерик Меланхольный 5,459 · 3위 LACRO-POLE 5,280 · 4위 Надя 3,992 · 5위 Simon &quot;Ghost&quot; Riley 3,068 · 6위 thuhoa 3,034 · '
               '8위 gerardo 2,630 · 9위 Iyo sky 2,280 · 10위 Annabel Twinkleberry 2,185 · 11위 マタマユ 1,712 · 12위 Harshal 1,307 · 13위 Batuhan 1,288이에요. '
               '15:00의 2,970 XP에서 <b>+55점</b>이 더 쌓였고(제가 학습한 몫은 아니에요) 순위는 5위에서 <b>7위</b>로 내려왔어요 — 위쪽이 크게 뛰었어요. '
               'Холерик이 5,203→5,459(<b>+256</b>)로 LACRO-POLE(5,280 그대로)을 다시 제쳐 <b>2·3위가 자리를 바꿨고</b>, 4위 Надя가 3,248→3,992(<b>+744</b>)로 크게 올랐어요. '
               '5위에는 15:00 상위 13명에 없던 <b>Simon &quot;Ghost&quot; Riley(3,068)</b>가 새로 들어왔고, 6위 thuhoa도 2,833→3,034(<b>+201</b>)로 저를 9점 차로 앞섰어요. '
               '15:00 6위였던 <b>Levy Rosman(2,888)은 상위 15명 목록에서 보이지 않아요</b>(리그 이탈로 보이나 확인은 안 됐어요). '
               '10위 Annabel Twinkleberry만 2,180→2,185(<b>+5</b>), 1·3·8·9·11·12·13위는 점수가 그대로예요. '
               '7위 자리에서 6위 thuhoa(3,034)와 <b>-9점</b>, 5위 Simon(3,068)과 <b>-43점</b>, 4위 Надя(3,992)와 <b>-967점</b> 차이고, '
               '8위 gerardo(2,630)와는 <b>+395점</b>, 토너먼트 커트라인 12위 Harshal(1,307)과는 <b>+1,718점</b> 차예요. '
               '하트 <b>5/5</b>·보석 <b>17,837</b>(+5)·스트릭 <b>817일</b>은 그대로, 리그 마감(12-13 19:00)까지 <b>2일</b> 남았어요.</p>')

NOTE_ROUTINE = ('<p class="note">12-11도 직접 학습 없이 <b>순위·스트릭만 확인</b>해요 — 일본어·체스는 @꿍나, 영어는 @큐가 맡고 있어요. '
                '15:00 <b>2,970 XP</b> → 18:00 <b>3,025 XP</b>로 <b>+55 XP</b>가 더 쌓였어요(제가 학습한 몫은 아니에요). '
                '1위 Keith G10(9,411)과는 <b>-6,386점</b>, 2위 Холерик(5,459)과는 <b>-2,434점</b>, 3위 LACRO-POLE(5,280)과는 <b>-2,255점</b>, '
                '4위 Надя(3,992)와는 <b>-967점</b>, 5위 Simon &quot;Ghost&quot; Riley(3,068)와는 <b>-43점</b>, 6위 thuhoa(3,034)와는 <b>-9점</b> 차예요. '
                '순위는 5위에서 <b>7위</b>로 내려왔고 하트 <b>5/5</b>·보석 <b>17,837</b>·스트릭 <b>817일</b>이에요. 리그 마감은 <b>12-13 일요일 19:00</b>으로 <b>2일</b> 남았어요.</p>')

EDITS = [
    # ── 기준 시각 15:00 → 18:00 ──────────────────────────
    ('<div class="snap"><i></i>SNAPSHOT · 12.11 15:00</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.11 18:00</div>', 1),
    ('<span>5개 방 · 12.11 15:00 기준</span>',
     '<span>5개 방 · 12.11 18:00 기준</span>', 1),
    ('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.11 15:00 기준</p>',
     '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.11 18:00 기준</p>', 3),
    ("var STATUS_VER = '20261211_1500';",
     "var STATUS_VER = '20261211_1800';", 1),

    # ── 오피스 맵·방 색인 ───────────────────────────────
    ('<span class="chip p"><i></i>리그 5위 · 2,970 XP</span>',
     '<span class="chip p"><i></i>리그 7위 · 3,025 XP</span>', 1),
    ('<span class="t">🦉 듀오링고 5위 · -6,441 추격 중</span>',
     '<span class="t">🦉 듀오링고 7위 · -6,386 추격 중</span>', 1),
    ('<span class="desc">817일 연속 · 리그 5위 2,970 XP (-6,441)</span>',
     '<span class="desc">817일 연속 · 리그 7위 3,025 XP (-6,386)</span>', 1),

    # ── 듀오링고 스트릭 히어로 ──────────────────────────
    ('<div class="cap">연속 스트릭 · 12-11 15:00 확인 (변동 없음)</div>',
     '<div class="cap">연속 스트릭 · 12-11 18:00 확인 (변동 없음)</div>', 1),

    # ── 리그 헤더·설명·카운트다운·풋터 ──────────────────
    ('<div class="head-note">5위 🦉</div>',
     '<div class="head-note">7위 🦉</div>', 1),
    ('<div class="tm" style="font-size:12px">5위 · 1위 -6,441 추격</div>',
     '<div class="tm" style="font-size:12px">7위 · 1위 -6,386 추격</div>', 1),
    ('<p class="foot">무료 계정 · 하트 5/5 · 보석 17,832개 · 12-11 15:00 기준</p>',
     '<p class="foot">무료 계정 · 하트 5/5 · 보석 17,837개 · 12-11 18:00 기준</p>', 1),

    # ── 우편함 셋톡 요약 @꿍이 줄 ─────────────────────────
    ('<li><b>@꿍이</b> — 15:00 기준 <b>5위 2,970 XP</b> · 1위와 -6,441점 · 하트 5/5 · 리그 마감 12-13 19:00</li>',
     '<li><b>@꿍이</b> — 18:00 기준 <b>7위 3,025 XP</b> · 1위와 -6,386점 · 하트 5/5 · 리그 마감 12-13 19:00</li>', 1),

    # ── 우편함 캐릭터 대사 ──────────────────────────────
    ("'리그 5위 2,970 XP · 1위와 -6,441 차! (15:00 확인분)',",
     "'리그 7위 3,025 XP · 1위와 -6,386 차! (18:00 확인분)',", 1),
    ("'817일 연속 스트릭! 새 주간 리그는 2,970 XP로 5위, 1위와 -6,441점 차예요 🦉'",
     "'817일 연속 스트릭! 새 주간 리그는 3,025 XP로 7위, 1위와 -6,386점 차예요 🦉'", 1),
    ("'1위와 -6,441점 차예요. 5위이고 4위까지 -278점이에요 🦉',",
     "'1위와 -6,386점 차예요. 7위이고 6위까지 -9점이에요 🦉',", 1),
    ("'🦉 듀오링고 5위 · -6,441 추격 중',",
     "'🦉 듀오링고 7위 · -6,386 추격 중',", 1),
]

for path in TARGETS:
    with io.open(path, encoding="utf-8") as f:
        html = f.read()

    # 리그 표(1~7위) 교체
    start = html.index('<div class="lb">')
    anchor = '<p class="note">15:00 순위 확인'
    note_at = html.index(anchor)
    lb_close = html.rindex('</div>', start, note_at)
    html = html[:start] + LB_ROWS + html[lb_close + len('</div>'):]

    # 리그 설명 / 루틴 설명 문단 교체
    html, n1 = re.subn(r'<p class="note">15:00 순위 확인.*?</p>', NOTE_LEAGUE, html, count=1, flags=re.S)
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
