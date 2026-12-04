#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-05 07:30 듀오링고 회차 — 502 복구 후 실제 XP(6,030) 반영"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

orig = html
edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


rep('<div class="snap"><i></i>SNAPSHOT · 12.05 07:45</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.05 07:48</div>')
rep("var STATUS_VER = '20261205_0745';",
    "var STATUS_VER = '20261205_0748';")

rep('<span class="chip p"><i></i>리그 1위 · 6,015 XP (07:16)</span>',
    '<span class="chip p"><i></i>리그 1위 · 6,030 XP</span>')
rep('<span class="desc">811일 연속 · 리그 1위 6,015 XP (+247)</span>',
    '<span class="desc">811일 연속 · 리그 1위 6,030 XP (+262)</span>')

rep('<div class="xp">6,015<small>XP</small></div>',
    '<div class="xp">6,030<small>XP</small></div>')
rep('<div class="xp">5,768<small>-247</small></div>',
    '<div class="xp">5,768<small>-262</small></div>')
rep('<div class="xp">5,098<small>-917</small></div>',
    '<div class="xp">5,098<small>-932</small></div>')

old_note = [l for l in html.split("\n") if '막대 길이는 1위 XP 기준 비율' in l][0]
new_note = ('        <p class="note">막대 길이는 1위 XP 기준 비율 · 12-05 07:47 리더보드에서 2위 jaclin vats(5,768)와 '
            '<b>+262점</b> 차(3위 onur -932, 4위 Pon5 3,870)로 1위예요. 07:30 회차에서 <b>Practice 레슨(+15 XP)</b>을 완주해 '
            '6,015 → <b>6,030 XP</b>가 됐어요(격차 247 → 262). 회차 직후 07:44~07:46 <b>duolingo.com이 502</b>여서 잠깐 확인이 막혔는데, '
            '복구 뒤 07:47 리더보드로 확인했어요. 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>')
rep(old_note, new_note)

old_rt = [l for l in html.split("\n") if '07:30 회차는 <b>유닛 127 라디오를' in l][0]
new_rt = ('        <p class="note">07:30 회차는 <b>유닛 127 라디오를 ‘나중에 하기’로 넘기고 Practice(맞춤형 연습)를 완주</b>해 <b>+15 XP</b>를 얻었어요. '
          '16문제 중 1문제(좋아하는 전문 분야)만 틀리고 이후 <b>15문제 연속 정답</b>이었고, 하트는 <b>3/5 → 2/5</b>, 보석은 18,194개 그대로예요.<br>'
          '<b>유닛 복습은 잠겨 있어요</b> — 라디오와 Practice를 마쳐야 열리는데 라디오는 ‘나중에 하기’로 미뤄 둔 상태예요. '
          '하트가 2/5라 다음 회차는 <b>하트 연습(/practice) 1회</b>로 하트를 먼저 채운 뒤 진행하는 게 좋아요. 점프 테스트는 쓰지 않고 차근차근 진행해요.</p>')
rep(old_rt, new_rt)

rep('<p class="foot">무료 계정 · 하트 2/5 · 보석 18,194개 · 12-05 07:45 기준</p>',
    '<p class="foot">무료 계정 · 하트 2/5 · 보석 18,194개 · 12-05 07:48 기준</p>')

rep("'리그 1위 6,015 XP · +247 차 (07:16)',",
    "'리그 1위 6,030 XP · +262 차!',")
rep("['owl', '811일 연속 스트릭 갱신! 리그는 6,015 XP로 1위예요 🥇', 42],",
    "['owl', '811일 연속 스트릭 갱신! 리그는 6,030 XP로 1위예요 🥇', 42],")

for old, new, count in edits:
    if html.count(old) < 1:
        raise SystemExit("NOT FOUND: " + old[:80])
    html = html.replace(old, new, count)

if html == orig:
    raise SystemExit("NO CHANGE")

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("OK updated")
