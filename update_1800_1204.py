#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-04 18:00 듀오링고 회차 반영 (다실 오피스)"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

orig = html
edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 ─────────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.04 15:20</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.04 18:32</div>')

# ── 오피스 히어로 칩 ────────────────────────────────────────
rep('<span class="chip p"><i></i>리그 1위 · 5,655 XP</span>',
    '<span class="chip p"><i></i>리그 1위 · 5,698 XP</span>')

# ── 지도 카드 ───────────────────────────────────────────────
rep('<span class="desc">810일 연속 · 리그 1위 5,655 XP (+1,041)</span>',
    '<span class="desc">810일 연속 · 리그 1위 5,698 XP (+742)</span>')

# ── 푸터 (브리핑 카드의 09:00 표기는 그대로) ────────────────
html = html.replace('2026.12.04 15:20 기준', '2026.12.04 18:32 기준')
html = html.replace('2026-12-04 15:20 기준', '2026-12-04 18:32 기준')

# ── 리더보드 ────────────────────────────────────────────────
rep('<div class="xp">5,655<small>XP</small></div>',
    '<div class="xp">5,698<small>XP</small></div>')
rep('''              <div class="nm">onur</div>
              <div class="bar"><i style="width:82%"></i></div>
            </div>
            <div class="xp">4,614<small>-1,011</small></div>''',
    '''              <div class="nm">jaclin vats</div>
              <div class="bar"><i style="width:87%"></i></div>
            </div>
            <div class="xp">4,956<small>-742</small></div>''')
rep('''              <div class="nm">jaclin vats</div>
              <div class="bar"><i style="width:77%"></i></div>
            </div>
            <div class="xp">4,346<small>-1,309</small></div>''',
    '''              <div class="nm">onur</div>
              <div class="bar"><i style="width:86%"></i></div>
            </div>
            <div class="xp">4,924<small>-774</small></div>''')

# ── 리더보드 노트 ───────────────────────────────────────────
rep('<p class="note">막대 길이는 1위 XP 기준 비율 · 12-04 15:19 리더보드에서 2위 onur와 <b>+1,041점</b> 차(3위 jaclin vats -1,309, 4위 Benjamin 3,770)로 1위예요. 15시 회차는 유닛 125 ‘우주여행의 미래에 대해 토론하기’ Lesson 1 of 1을 점프 테스트 없이 <b>오답 0</b>으로 마쳐 +30 XP, 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>',
    '<p class="note">막대 길이는 1위 XP 기준 비율 · 12-04 18:32 리더보드에서 2위 jaclin vats와 <b>+742점</b> 차(3위 onur -774, 4위 Benjamin 3,770)로 1위예요. 2·3위가 4,900대까지 올라 격차가 1,041 → 742점으로 줄었어요. 18시 회차는 유닛 125 스토리 ‘プリン隠し勝負’를 점프 없이 <b>정확도 100%</b>로 마쳐 +28 XP, 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>')

# ── 오늘의 루틴 : 일본어 진도 ───────────────────────────────
rep('<div class="nm">섹션 8 · 유닛 125 스토리 차례</div>',
    '<div class="nm">섹션 8 · 유닛 125 Lesson 차례</div>')
rep('<p class="note">유닛 125 ‘우주여행의 미래에 대해 토론하기’ <b>Lesson 1 of 1 완료</b>(+30 XP · 오답 0, 15연속 정답 · 새 단어 的確·あらゆる·訓練·宇宙飛行士).<br>다음은 같은 유닛 <b>스토리</b> → Lesson → Practice → 유닛 복습 순서 · 오늘의 퀘스트 3종(50 XP·15분·연속 정답) 완료 유지.</p>',
    '<p class="note">유닛 125 ‘우주여행의 미래에 대해 토론하기’ <b>스토리 ‘プリン隠し勝負’ 완료</b>(+28 XP · 정확도 100% · 4지선다·빈칸 문제 모두 정답 · 새 단어 隠す·裏·訓練).<br>다음은 같은 유닛 <b>Lesson 1 of 1</b> → Practice → 유닛 복습 순서 · 오늘의 퀘스트 3종(50 XP·15분·연속 정답) 완료 유지.</p>')
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 18,147개 · 12-04 15:19 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 18,147개 · 12-04 18:32 기준</p>')

# ── 셋톡 요약 · 올빼미 대사 ─────────────────────────────────
rep('<li><b>15:00 듀오링고</b> — 유닛 125 Lesson 1 of 1을 오답 0으로 마쳐 <b>5,655 XP</b>(+30) · 1위 격차 +1,041 · 15:20 브라우저 종료</li>',
    '<li><b>18:00 듀오링고</b> — 유닛 125 스토리를 정확도 100%로 마쳐 <b>5,698 XP</b>(+28) · 1위 격차 +742 · 18:30 브라우저 종료</li>')
rep("'리그 1위 5,655 XP · +1,041 차!'",
    "'리그 1위 5,698 XP · +742 차!'")
rep("['owl', '810일 연속 스트릭 갱신! 리그는 5,655 XP로 1위예요 🥇', 42]",
    "['owl', '810일 연속 스트릭 갱신! 리그는 5,698 XP로 1위예요 🥇', 42]")

# ── 상태 버전 ───────────────────────────────────────────────
rep("var STATUS_VER = '20261204_1520';",
    "var STATUS_VER = '20261204_1832';")

for old, new, count in edits:
    n = html.count(old)
    if n < 1:
        print("MISS:", old[:90])
        continue
    html = html.replace(old, new, count)

checks = ['5,698', '+742', '742', '18,147', '유닛 125 Lesson 차례', '20261204_1832', '09:00 기준']
for c in checks:
    print(c, html.count(c))
print('남은 5,655:', html.count('5,655'), '| 남은 +1,041:', html.count('+1,041'),
      '| 남은 1,309:', html.count('1,309'), '| 남은 15:20:', html.count('15:20'))

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("written", len(orig), "->", len(html))
