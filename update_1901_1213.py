#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12-13 주간 마감 결과: 다이아몬드 리그 최종 2위 (19:01 확인) + 새 주간 시작"""
import io

P = "index.html"
s = io.open(P, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    if s.count(old) == 0:
        print("MISS:", old[:70])
        return
    s = s.replace(old, new, count)


rep('SNAPSHOT · 12.13 18:47', 'SNAPSHOT · 12.13 19:01')

rep('<span class="chip p"><i></i>리그 3위 · 8,289 XP</span>',
    '<span class="chip p"><i></i>12-13 주간 최종 2위 · 8,289 XP</span>')

rep('<div class="m">8,289 XP · 4위 +689 · 5위 +1,097<br>하트 0/5 · 보석 1,169 · 819일 연속</div>',
    '<div class="m">12-13 주간 <b>최종 2위</b> · 8,289 XP<br>새 주간(12-20 마감) 0 XP부터 · 하트 0/5 · 보석 1,169 · 819일</div>')

old_core = s[s.find('🦉 <b>오늘의 핵심</b>'):]
old_core = old_core[:old_core.find('</p>')]
new_core = ('🦉 <b>오늘의 핵심</b> · 12-13 주간 다이아몬드 리그가 <b>19:00에 마감</b>됐고, 결과는 '
            '<b>최종 2위</b>예요(축하합니다! 화면 확인). 라이브 표에는 3위로 보였지만 마감 집계에서 '
            '2위로 완료됐어요. 상위 12위 자격으로 <b>다이아몬드 토너먼트가 잠금 해제</b>됐고, '
            '3주 연속 순위권이면 토너먼트 우승이에요. 새 주간(12-13 19:00 ~ 12-20 19:00)은 '
            '<b>0 XP · 순위 없음</b>에서 시작했어요. 하트가 0/5라 <b>무료 연습으로 하트부터</b> '
            '회복하면 돼요(브라우저 2개 동시 접속은 피하기).')
s = s.replace(old_core, new_core)

rep('<span>3위 · 8,289 XP</span>', '<span>최종 2위 · 8,289 XP</span>')
rep('<div class="cap">연속 스트릭 · 12-13 18:47 확인</div>',
    '<div class="cap">연속 스트릭 · 12-13 19:01 확인</div>')
rep('<span class="desc">819일 연속 · 리그 3위 8,289 XP (-1,731)</span>',
    '<span class="desc">819일 연속 · 12-13 주간 최종 2위 8,289 XP</span>')

# 상세 note 맨 앞에 마감 결과 note 추가
final_note = ('<p class="note">🎉 <b>12-13 주간 마감 결과 — 다이아몬드 리그 최종 2위</b>예요. 18:47 라이브 표에는 3위(8,289 XP, '
              '4위 +689)였지만 19:00 마감 집계에서 <b>2위로 완료</b>됐고, 리그 화면에 «축하합니다! 다이아몬드 리그에서 2위로 '
              '완료했습니다.»가 떴어요. 상위 12위 자격으로 <b>다이아몬드 토너먼트 잠금 해제</b>(3주 연속 순위권이면 토너먼트 우승) '
              '안내도 확인했어요. 새 주간(12-13 19:00 ~ 12-20 19:00)은 <b>다율 0 XP · 순위 없음</b>으로 시작했고, '
              '하트 <b>0/5</b> · 보석 <b>1,169</b> · <b>819일 연속</b>이에요. 다음 회차는 <code>/practice</code> 무료 연습으로 '
              '하트를 회복한 뒤 시작하면 돼요.</p>\n      ')
anchor = '<p class="note">18:47 순위 확인'
i = s.find(anchor)
assert i > 0
s = s[:i] + final_note + s[i:]

rep('무료 계정 · 하트 0/5 · 보석 1,169개 · 오늘 128 XP(표시값) · 12-13 18:47 기준',
    '무료 계정 · 하트 0/5 · 보석 1,169개 · 오늘 128 XP(표시값) · 12-13 19:01 기준')

rep('<li><b>@꿍이</b> — 18:47 기준 <b>3위 8,289 XP</b>',
    '<li><b>@꿍이</b> — <b>12-13 주간 최종 2위</b> · 8,289 XP · 새 주간 0 XP 시작 · 18:47 기준 <b>3위 8,289 XP</b>')

rep("var STATUS_VER = '20261213_1847';", "var STATUS_VER = '20261213_1901';")

io.open(P, "w", encoding="utf-8").write(s)
print("done")
