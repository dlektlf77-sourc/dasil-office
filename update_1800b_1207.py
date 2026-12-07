#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-07 18:00 보정: 12:00 이후 XP 증가(+84) 사실 반영 — '마지막 학습 12:00' 단정 제거"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


rep('마지막 학습은 12:00 회차(일본어 점프 4개 · +200 XP)이고, 다음 점프 링크는 <b>유닛 152·153</b>이에요.</p>',
    '제가 잡은 학습은 12:00 회차(일본어 점프 4개 · +200 XP)까지이고, 그 뒤 15:00 689 XP → 17:17 773 XP로 '
    '<b>+84 XP</b>가 더 쌓여 있어요(다른 회차 학습분으로 보여요). 같은 사이 하트가 <b>5/5</b>로 채워지고 '
    '보석이 18,382 → <b>18,032</b>로 <b>-350</b> 줄었어요(하트 충전으로 보여요). 다음 점프 링크는 '
    '<b>유닛 152·153</b>이에요.</p>')

rep('<li><b>@꿍이</b> — 듀오링고 <b>813일 · 새 주간 773 XP</b> 9위(1위 Keith G10 4,888, -4,115 · 8위 Annabel Twinkleberry 787, -14) · 18:00 순위 확인만(학습 없음) · 하트 5/5 · 12:00 회차가 마지막 학습</li>',
    '<li><b>@꿍이</b> — 듀오링고 <b>813일 · 새 주간 773 XP</b> 9위(1위 Keith G10 4,888, -4,115 · 8위 Annabel Twinkleberry 787, -14) · 18:00 순위 확인만(학습 없음) · 하트 5/5 · 12:00 이후 +84 XP는 다른 회차 학습분</li>')

rep("'1위와 -4,115점 차예요. 18시에 순위만 확인했어요 — 12시 회차 점프 4개로 +200 XP 쌓은 게 마지막 학습이에요 🦉',",
    "'1위와 -4,115점 차예요. 18시에 순위만 확인했는데 15시보다 XP가 +84 늘어 있네요 🦉',")

for old, new, count in edits:
    found = html.count(old)
    if found != count:
        raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:60]))
    html = html.replace(old, new, count)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)

print("OK: %d edits applied" % len(edits))
