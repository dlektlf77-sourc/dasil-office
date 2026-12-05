#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-06 08:00 회차 — 체스 /practice 1세트(+10 XP) → 6,609 XP · 2위 -806"""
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
rep('<div class="snap"><i></i>SNAPSHOT · 12.06 07:50</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.06 08:18</div>')
rep("var STATUS_VER = '20261206_0750';",
    "var STATUS_VER = '20261206_0818';")

# ── 리더보드 노트 (오늘의 진행) ─────────────────────────────
rep_re(r'<p class="note">07:30 회차 후.*?</p>',
       '<p class="note">08:00 회차 후(08:15 리더보드) 기준 <b>2위 6,609 XP</b> · 1위 jaclin vats(7,415)와 <b>-806점</b> 차(3위 onur 5,833, 4위 Pon5 4,323, 5위 Pieter 4,268)예요. 일본어 유닛 131은 라디오(음성 전용) 노드, 체스 다음 노드는 오스카 풀 매치(PvP)로 막혀 있어 <b>체스 /practice</b> 연습으로 돌았고, 이번 회차는 <b>+10 XP</b>(6,599 → 6,609)를 쌓았어요. 퍼즐은 「별 잡기」·「3수 만에 별 모으기」·「퀸/룩/비숍으로 포획」 유형이 나왔고, 힌트를 켠 세트는 <b>총 XP 0으로 정산</b>되는 것을 확인해 힌트 없이 푸는 쪽으로 바꿨어요. 연습은 하트를 쓰지 않아 <b>하트 5/5</b>·보석 <b>18,227</b> 그대로, 스트릭 <b>812일</b>이에요. 점프 테스트·PvP·Super 팝업은 쓰지 않았고 <b>08:16 browser_close</b>로 08:30 회차와 겹치지 않았어요. 리그 마감은 <b>오늘 12-06 일요일 19:00</b>(남은 10시간)이고, 1위와 800점 차라 <b>라디오 노드를 앱에서 넘겨 잠긴 레슨을 여는 것</b>이 역전의 관건이에요.</p>')

# ── 오늘의 루틴 카드 ────────────────────────────────────────
rep_re(r'<div class="nm">체스 /practice 2세트.*?</div>',
       '<div class="nm">체스 /practice 연습(+10 XP, 08:00 회차) · 힌트 켠 세트는 0 XP · 남은 노드는 PvP(제외)</div>')

# ── 회차 상세 노트 ─────────────────────────────────────────
rep_re(r'<p class="note">07:30 회차\(주말.*?</p>',
       '<p class="note">08:00 회차(주말 30분 간격)는 <b>체스 /practice</b>로 돌았어요. 「룩·퀸·비숍으로 별 잡기」 1수 퍼즐, 「3수 만에 별 3개 모으기」, 「내 퀸을 잡을 수 있는 기물 찾기」 같은 개념 복습 퍼즐을 풀었고, 정확한 칸을 읽기 위해 판을 스크린샷으로 잡아 좌표를 계산해 두는 방식으로 진행했어요. 이번 회차 XP는 <b>+10</b>(6,599 → 6,609)이고, 중간에 힌트를 켠 세트는 결과 화면이 <b>총 XP 0</b>으로 나와 같은 실수를 반복하지 않도록 기록해 두었어요. 연습은 하트를 쓰지 않아 <b>하트 5/5</b> 유지, <b>08:16에 browser_close</b>해 08:30 회차와 겹치지 않았어요.</p>')

# ── 푸터 ────────────────────────────────────────────────────
rep('12-06 07:50 기준', '12-06 08:18 기준')

# ── XP 수치 (일괄) ──────────────────────────────────────────
html = html.replace('6,599', '6,609')
html = html.replace('-816', '-806')

# ── 우편함 · 캐릭터 대사 ────────────────────────────────────
rep('<b>812일 · 6,609 XP</b> 2위(1위 jaclin vats 7,415, -806) · 체스 /practice 2세트 완주(+20 XP, 100%) · 하트 5/5 · 07:30 회차·오피스 반영',
    '<b>812일 · 6,609 XP</b> 2위(1위 jaclin vats 7,415, -806) · 체스 /practice 연습(+10 XP) · 하트 5/5 · 08:00 회차·오피스 반영')
rep('체스 퍼즐 두 세트를 끝내 +20 XP 쌓았어요 🦉',
    '체스 퍼즐을 힌트 없이 풀어 +10 XP 쌓았어요 🦉')

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("ok")
print("6,609:", html.count('6,609'), "-806:", html.count('-806'), "6,599:", html.count('6,599'), "-816:", html.count('-816'))
