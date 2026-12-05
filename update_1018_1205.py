#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-05 10:00 듀오링고 회차 스냅샷 반영 (다실 오피스)"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

orig = html
edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.05 09:43</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.05 10:18</div>')
rep("var STATUS_VER = '20261205_0943';",
    "var STATUS_VER = '20261205_1018';")

# ── 홈 방 목록 · 히어로 칩 ─────────────────────────────────────
rep('<span class="desc">811일 연속 · 리그 1위 6,070 XP (+302)</span>',
    '<span class="desc">811일 연속 · 리그 1위 6,090 XP (+322)</span>')
rep('<span class="chip p"><i></i>리그 1위 · 6,070 XP</span>',
    '<span class="chip p"><i></i>리그 1위 · 6,090 XP</span>')

# ── 하트 ────────────────────────────────────────────────────
rep('<span class="chip p"><i></i>하트 2/5</span>',
    '<span class="chip p"><i></i>하트 3/5</span>')

# ── 리더보드 ────────────────────────────────────────────────
rep('''              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">6,070<small>XP</small></div>''',
    '''              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">6,090<small>XP</small></div>''')
rep('<div class="xp">5,768<small>-302</small></div>',
    '<div class="xp">5,768<small>-322</small></div>')
rep('<div class="bar"><i style="width:83%"></i></div>',
    '<div class="bar"><i style="width:84%"></i></div>')
rep('<div class="xp">5,098<small>-972</small></div>',
    '<div class="xp">5,098<small>-992</small></div>')

rep('<p class="note">09:30 회차 후 리더보드 기준 1위 <b>6,070 XP</b> · 2위 jaclin vats(5,768)와 <b>+302점</b> 차(3위 onur -972, 4위 Pon5 3,870)예요. 이번 회차에서 유닛 127 복습을 <b>오답 없이 완주</b>해 <b>+40 XP</b>를 더했어요. 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>',
    '<p class="note">10:00 회차 후 리더보드 기준 1위 <b>6,090 XP</b> · 2위 jaclin vats(5,768)와 <b>+322점</b> 차(3위 onur -992, 4위 Pon5 3,870)예요. 이번 회차는 <b>하트 연습으로 하트를 3/5로 회복</b>한 뒤 <b>유닛 128 Lesson 1과 어려운 연습을 15연속 정답</b>으로 통과해 <b>+20 XP</b>를 더했어요. 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>')

# ── 오늘의 루틴 ──────────────────────────────────────────────
rep('<div class="nm">섹션 8 · 유닛 127 완료 → 유닛 128 Lesson 1</div>',
    '<div class="nm">섹션 8 · 유닛 128 Lesson 1 완료 → 스토리</div>')

old_rt = [l for l in html.split("\n") if '09:30 회차에서 <b>유닛 127 유닛 복습' in l][0]
new_rt = ('        <p class="note">10:00 회차에서 <b>하트 연습(16문항·오답 없이)으로 하트를 2/5 → 3/5</b>로 회복하고, '
          '<b>유닛 128 「계절별 자연재해 위험 안내하기」 Lesson 1</b>과 이어진 <b>어려운 연습</b>을 <b>15연속 정답</b>으로 마쳤어요(+20 XP). '
          '다음 노드는 같은 유닛의 <b>스토리</b>이고, 그 뒤 Lesson 2·Practice·유닛 복습, 이어 유닛 129 「아름다운 자연 명소 묘사하기」가 열려 있어요. '
          '하트는 <b>3/5</b>, 보석은 18,194개예요. 오늘은 주말이라 <b>30분 간격 정시</b>로 돌고, 점프 테스트 없이 차근차근 진행해요.</p>')
rep(old_rt, new_rt)

# ── 푸터 ────────────────────────────────────────────────────
rep('<p class="foot">무료 계정 · 하트 2/5 · 보석 18,194개 · 12-05 09:43 기준</p>',
    '<p class="foot">무료 계정 · 하트 3/5 · 보석 18,194개 · 12-05 10:18 기준</p>')

# ── 셋톡 요약 · 올빼미 대사 ───────────────────────────────────
rep('듀오링고 <b>811일 · 6,070 XP</b> 1위 · 유닛 127 완료',
    '듀오링고 <b>811일 · 6,090 XP</b> 1위 · 유닛 128 Lesson 1 완료')
rep("'리그 1위 6,070 XP · +302 차!',",
    "'리그 1위 6,090 XP · +322 차!',")
rep("['owl', '811일 연속 스트릭! 리그는 6,070 XP로 1위, 2위와 +302점 차예요 🥇', 42],",
    "['owl', '811일 연속 스트릭! 리그는 6,090 XP로 1위, 2위와 +322점 차예요 🥇', 42],")

for old, new, count in edits:
    if html.count(old) < 1:
        raise SystemExit("NOT FOUND: " + old[:80])
    html = html.replace(old, new, count)

if html == orig:
    raise SystemExit("NO CHANGE")

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("OK updated")
