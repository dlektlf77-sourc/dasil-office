#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-06 07:30 회차 — 체스 /practice 2세트 완주(+20 XP) → 6,599 XP · 2위 -816"""
import io
import re

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()


def rep(old, new, count=1):
    global html
    found = html.count(old)
    if found != count:
        raise SystemExit("MISMATCH (%d found, %d expected): %s" % (found, count, old[:90]))
    html = html.replace(old, new)


def rep_re(pat, new):
    global html
    m = re.search(pat, html, re.S)
    if not m:
        raise SystemExit("REGEX MISS: %s" % pat[:80])
    html = html[:m.start()] + new + html[m.end():]


# ── 스냅샷 · 버전 ────────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.06 07:17</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.06 07:50</div>')
rep("var STATUS_VER = '20261206_0717';",
    "var STATUS_VER = '20261206_0750';")

# ── 리더보드 노트 (오늘의 진행) ─────────────────────────────
rep_re(r'<p class="note">07:00 회차 후.*?</p>',
       '<p class="note">07:30 회차 후(07:48 리더보드) 기준 <b>2위 6,599 XP</b> · 1위 jaclin vats(7,415)와 <b>-816점</b> 차(3위 onur 5,833, 4위 Pon5 4,323, 5위 Pieter 4,268)예요. 유닛 131은 라디오(음성 전용) 노드, 체스 다음 노드는 오스카 풀 매치(PvP)로 막혀 있어 <b>체스 /practice</b>로 돌았고, <b>1세트 10문항</b>에 이어 <b>2세트 10문항을 연속 정답·정확도 100%</b>로 완주해 세트당 +10 XP씩 <b>합계 +20 XP</b>를 쌓았어요. 2세트는 「별 잡기 3수」 퍼즐에서 룩·비숍·퀸을 이어 움직여 별을 모두 모았어요. 연습은 하트를 쓰지 않아 <b>하트 5/5</b>·보석 <b>18,227</b> 그대로, 스트릭 <b>812일</b>이에요. 점프 테스트·PvP·Super 팝업은 쓰지 않았고 <b>07:48 browser_close</b>로 08:00 회차와 겹치지 않았어요. 리그 마감은 <b>오늘 12-06 일요일 19:00</b>(남은 11시간)이에요.</p>')

# ── 오늘의 루틴 카드 ────────────────────────────────────────
rep_re(r'<div class="nm">체스 /practice 1세트.*?</div>',
       '<div class="nm">체스 /practice 2세트(10문항씩) 완주 +20 XP(07:30 회차) · 남은 노드는 오스카 풀매치(PvP, 제외)</div>')

# ── 회차 상세 노트 ─────────────────────────────────────────
rep_re(r'<p class="note">07:00 회차\(주말.*?</p>',
       '<p class="note">07:30 회차(주말 30분 간격)는 <b>체스 /practice 두 세트</b>로 돌았어요. 1세트는 <b>기물 잡기 퍼즐 10문항</b>(룩으로 별 잡기, 퀸·비숍·나이트 1수 포획, 3수 별 모으기)을 <b>정확도 90%</b>로, 2세트는 <b>10문항 모두 정답(정확도 100%)</b>으로 완주해 <b>세트당 +10 XP, 합계 +20 XP</b>를 쌓았어요. 마지막 3수 퍼즐에서는 퀸 → 비숍 → 룩 순서로 별을 모두 모았어요. 판은 스크린샷 좌표로 읽고 힌트(기물 표시)를 활용했어요. 점프 테스트·PvP·Super 팝업은 쓰지 않았고 <b>07:48에 browser_close</b>해 08:00 회차와 겹치지 않았어요.</p>')

# ── 푸터 ────────────────────────────────────────────────────
rep('12-06 07:17 기준', '12-06 07:50 기준')

# ── XP 수치 (일괄) ──────────────────────────────────────────
html = html.replace('6,579', '6,599')
html = html.replace('-836', '-816')

# ── 우편함 · 캐릭터 대사 ────────────────────────────────────
rep('<b>812일 · 6,599 XP</b> 2위(1위 jaclin vats 7,415, -816) · 체스 /practice 1세트 10문항 완주(+10 XP, 89%) · 하트 5/5 · 07:00 회차·오피스 반영',
    '<b>812일 · 6,599 XP</b> 2위(1위 jaclin vats 7,415, -816) · 체스 /practice 2세트 완주(+20 XP, 100%) · 하트 5/5 · 07:30 회차·오피스 반영')
rep('체스 퍼즐 한 세트를 89%로 끝내 +10 XP 쌓았어요 🦉',
    '체스 퍼즐 두 세트를 끝내 +20 XP 쌓았어요 🦉')

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("ok")
print("6,599:", html.count('6,599'), "-816:", html.count('-816'), "6,579:", html.count('6,579'), "-836:", html.count('-836'))
