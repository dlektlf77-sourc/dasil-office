#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12-13 19:00 동기화 후속: 리그 표·카운트다운·말풍선·룸 인덱스 잔여 표기 정리"""
import io

P = "index.html"
s = io.open(P, encoding="utf-8").read()
MISS = []


def rep(old, new, count=1):
    global s
    if s.count(old) == 0:
        MISS.append(old[:70])
        print("MISS:", old[:70])
        return
    s = s.replace(old, new, count)


rep('<span>리그 마감 19:00</span>', '<span>새 주간 12-20 마감</span>')

rep('<span class="desc">플러시 키링 품절 · TWIMI 4/12 구매가능</span>',
    '<span class="desc">플러시 키링 품절 · TWIMI 4/14 구매가능</span>')

rep('''          <div class="eyebrow">다이아몬드 리그 · 새 주간</div>
          <div class="head-note">3위 🦉</div>
        </div>
        <div class="lb">''',
    '''          <div class="eyebrow">다이아몬드 리그 · 12-13 마감</div>
          <div class="head-note">최종 2위 🦉</div>
        </div>
        <p class="note" style="margin:0 0 8px">18:47 라이브 표는 <b>3위</b>였고, 19:00 마감 집계에서 <b>최종 2위</b>로 완료됐어요 · 새 주간(12-20 19:00 마감)은 <b>0 XP</b>에서 시작했어요.</p>
        <div class="lb">''')

rep('<div class="tm" style="font-size:12px">3위 · 1위 -1,731 · 4위 +689</div>',
    '<div class="tm" style="font-size:12px">최종 2위 · 새 주간 0 XP</div>')

rep("['kkungi', '다실님, 12-13 아침 브리핑 준비됐어요 🐰 오늘은 리그 마감(19:00)이 있는 날이에요', 0],",
    "['kkungi', '다실님, 12-13 저녁 브리핑 올렸어요 🌇 리그는 최종 2위로 마감했어요!', 0],")
rep("['ruby', '체험단 누적 127건 · 후보는 352건이에요! 오늘 발표는 0건이에요 🌸', 7],",
    "['ruby', '오늘 카카오 24건 신청 완료 · 발표는 0건이에요. 23:59 마감 대기가 4갈래 있어요 🌸', 7],")
rep("['owl', '819일 연속 스트릭! 리그는 8,289 XP로 3위예요. 4위와 689점 차로 앞서 있어요 🦉', 42],",
    "['owl', '819일 연속 스트릭! 12-13 주간은 8,289 XP로 최종 2위예요. 새 주간은 0 XP부터 🦉', 42],")

rep("'1위와 -1,986점 차예요. 3위이고 4위와는 434점 차예요 🦉',",
    "'12-13 주간은 최종 2위로 마감했어요. 새 주간은 0 XP부터 시작이에요 🦉',")

rep("        '🦉 듀오링고 3위 · 4위 +489',", "        '🦉 12-13 주간 최종 2위!',")

rep("var STATUS_VER = '20261213_1901';", "var STATUS_VER = '20261213_1900';")

io.open(P, "w", encoding="utf-8").write(s)
print("done · miss:", len(MISS))
