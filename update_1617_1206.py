#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-06 16:00 회차 (체스 /practice 3세트 100% 완주 +30 XP → 6,779 XP · 2위 -1,442) 스냅샷 반영"""
import io
import sys

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.06 15:54</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.06 16:17</div>')
rep("var STATUS_VER = '20261206_1554';",
    "var STATUS_VER = '20261206_1617';")

# ── 방 목록 시각 ─────────────────────────────────────────────
rep('<span>5개 방 · 12.06 15:54 기준</span>',
    '<span>5개 방 · 12.06 16:17 기준</span>')

# ── 히어로 칩 · 요약 줄 ─────────────────────────────────────
rep('<span class="chip p"><i></i>리그 2위 · 6,749 XP</span>',
    '<span class="chip p"><i></i>리그 2위 · 6,779 XP</span>')
rep('<span class="desc">812일 연속 · 리그 2위 6,749 XP (-1,472)</span>',
    '<span class="desc">812일 연속 · 리그 2위 6,779 XP (-1,442)</span>')

# ── 리그 카드 ───────────────────────────────────────────────
rep('<div class="xp">6,749<small>-1,472</small></div>',
    '<div class="xp">6,779<small>-1,442</small></div>')
rep('<div class="tm" style="font-size:12px">2위 · 1위 -1,472 추격</div>',
    '<div class="tm" style="font-size:12px">2위 · 1위 -1,442 추격</div>')

# ── 리더보드 노트 ────────────────────────────────────────────
old_note_start = '<p class="note">15:30 회차 후(15:54 리더보드) 기준'
i = html.find(old_note_start)
if i < 0:
    print("MISS leaderboard note start")
    sys.exit(1)
j = html.find('</p>', i) + 4
old_note = html[i:j]
new_note = ('<p class="note">16:00 회차 후(16:17 리더보드) 기준 <b>2위 6,779 XP</b> · 1위 jaclin vats(8,221)와 <b>-1,442점</b> 차'
            '(3위 onur 5,833 · 우리보다 +946, 4위 Pon5 4,323, 5위 Pieter 4,268, 6위 kent 4,056, 7위 NAKAYA 3,947, 8위 Benjamin 3,770)예요. '
            '16:00 회차는 <b>체스 /practice 세 세트</b>를 <b>모두 정답률 100%</b>로 끝까지 완주해 세트당 <b>+10 XP</b>, 합계 <b>+30 XP</b>(6,749 → 6,779)를 쌓았어요 — '
            '1세트 10문항(공격받는 기물 잡기·퀸 포획·3수로 별 3개 잡기·킹으로 별 잡기), 2세트 9문항(기물을 잡고 체크·체크메이트·퀸으로 체크), '
            '3세트 10문항(내 룩·퀸을 잡을 수 있는 기물 찾기·인접 기물 잡기)를 힌트 없이 풀었어요. '
            '네 번째 세트는 8문항까지 풀던 중 「내 기물을 모두 잡아」 응용 국면에서 오답이 나와 <b>세트를 끝내지 않고 16:17에 마감</b>했어요(추가 XP 없음). '
            '연습은 하트를 쓰지 않아 <b>하트 5/5</b>·보석 <b>18,227</b> 그대로, 스트릭 <b>812일</b>이에요. '
            '점프 테스트·PvP(오스카 대결)·Super 팝업은 쓰지 않았고 <b>16:17 browser_close</b>로 16:30 회차와 겹치지 않게 정리했어요. '
            '리그 마감 <b>오늘 12-06 일요일 19:00</b>(약 2시간 40분)까지 1위 jaclin vats는 15:21 이후 <b>8,221 그대로</b>이고, 격차는 -1,472 → <b>-1,442</b>로 30점 줄었어요.</p>')
rep(old_note, new_note)

# ── 오늘의 루틴 (코스 라벨 일본어 → 체스) ────────────────────
rep('<div class="rt"><div class="em">🇯🇵</div><div class="h">일본어</div><div class="sp"></div><div class="nm">체스 /practice 15:30 회차 8문항 정답 · 세트 미완료로 0 XP · 힌트 켠 세트는 0 XP · 남은 노드는 PvP(제외)</div></div>',
    '<div class="rt"><div class="em">♟️</div><div class="h">체스</div><div class="sp"></div><div class="nm">체스 /practice 세 세트 100% 완주(+30 XP, 16:00 회차) · 힌트 켠 세트는 0 XP · 남은 노드는 PvP(제외)</div></div>')

k = html.find('<p class="note">15:30 회차(주말 30분 간격)는')
if k < 0:
    print("MISS routine note")
    sys.exit(1)
l = html.find('</p>', k) + 4
old_routine = html[k:l]
new_routine = ('<p class="note">16:00 회차(주말 30분 간격)는 <b>체스 /practice 세 세트를 정답률 100%</b>로 완주해 <b>+30 XP</b>를 쌓았어요. '
               '1세트 10문항은 「어느 룩이 잡을 수 있지?」·「어느 비숍이 잡을 수 있을까?」·「1수 만에 잡아라」·「3수 만에 별들을 잡아보자」·「네 킹이 배가 고파 보이는군」 유형으로 퀸·비숍·나이트·룩·킹을 움직여 정답을 골랐고, '
               '2세트 9문항은 「기물을 잡고 체크해봐」·「내 킹을 공격해, 체크를 해」·「내 룩을 잡아서 체크메이트해」·「메이트해」 유형으로 체크와 메이트를 완성했어요. '
               '3세트 10문항은 「내 퀸·룩을 포획할 수 있는 기물을 찾아봐」·「어떤 기물이 잡을 수 있어?」 유형으로 비숍·나이트·룩·킹·폰의 포획 수를 골랐어요. '
               '판은 캡처로 칸 좌표를 계산해 기물을 고르고 <b>정답 칸 가운데</b>를 눌러 <b>힌트 없이</b> 풀었어요. '
               '네 번째 세트는 8문항까지 풀었지만 「내 기물을 모두 잡아」 응용 국면에서 오답이 나와 <b>16:17 세트 미완료로 마감</b>했어요. '
               '연습은 하트를 쓰지 않아 <b>하트 5/5</b> 유지, <b>16:17에 browser_close</b>해 16:30 회차와 겹치지 않았어요.</p>')
rep(old_routine, new_routine)

# ── 푸터 시각 ───────────────────────────────────────────────
rep('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.06 15:54 기준</p>',
    '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.06 16:17 기준</p>', 3)
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 18,227개 · 12-06 15:54 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 18,227개 · 12-06 16:17 기준</p>')

# ── 셋톡 요약 (꿍이 줄) ─────────────────────────────────────
rep('<li><b>@꿍이</b> — 듀오링고 <b>812일 · 6,749 XP</b> 2위(1위 jaclin vats 8,221, -1,472) · 체스 /practice 8문항 정답(세트 미완료 0 XP) · 하트 5/5 · 15:30 회차·오피스 반영</li>',
    '<li><b>@꿍이</b> — 듀오링고 <b>812일 · 6,779 XP</b> 2위(1위 jaclin vats 8,221, -1,442) · 체스 /practice 3세트 100% 완주(+30 XP) · 하트 5/5 · 16:00 회차·오피스 반영</li>')

# ── 말풍선·시드 메시지 ──────────────────────────────────────
rep("'리그 2위 6,749 XP · 1위와 -1,472 차!',",
    "'리그 2위 6,779 XP · 1위와 -1,442 차!',")
rep("['owl', '812일 연속 스트릭! 리그는 6,749 XP로 2위, 1위와 -1,472점 차예요 🥈', 42],",
    "['owl', '812일 연속 스트릭! 리그는 6,779 XP로 2위, 1위와 -1,442점 차예요 🥈', 42],")

# ── 적용 ────────────────────────────────────────────────────
fail = 0
for old, new, count in edits:
    n = html.count(old)
    if n != count:
        print("MISS(%d/%d): %s" % (n, count, old[:70]))
        fail += 1
        continue
    html = html.replace(old, new)
if fail:
    sys.exit(1)

# 남은 옛 수치 정리
html = html.replace("6,749", "6,779").replace("1,472", "1,442")

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("OK applied", len(edits), "edits")
for probe in ["20261206_1617", "SNAPSHOT · 12.06 16:17", "16:17 기준", "♟️", "6,779", "1,442"]:
    print(probe, html.count(probe))
print("stale 15:54:", html.count("15:54"), "stale 20261206_1554:", html.count("20261206_1554"),
      "stale 6,749:", html.count("6,749"), "stale 일본어 rt:", html.count('class="em">🇯🇵</div><div class="h">일본어'))
