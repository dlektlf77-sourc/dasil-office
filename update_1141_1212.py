#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-12 11:30 듀오링고 회차 동기화 (11:41 리더보드 확인)
- 4,453 XP → 4,493 XP (+40, 유닛 197 레전드 성공)
- 1위 Keith G10 9,432(-4,939) / 2위 Холерик 5,676(-1,183) / 3위 LACRO-POLE 5,280(-787)
- 5위 Надя 4,348(+145) / 6위 Simon 4,228(+265) / 7위 thuhoa 3,602(+891)
- 8 Khao Zeus 3,220 / 9 Annabel 3,099 / 10 gerardo 2,830 / 11 Iyo sky 2,630 / 12 マタマユ 1,903
- 하트 0/5 · 보석 16,056 · 스트릭 818일 · 리그 마감 12-13 19:00
"""
import io
import sys

TARGETS = sys.argv[1:] or ["index.html"]

NOTE = (
    '11:41 순위 확인 <b>다이아몬드 리그 4위 4,493 XP</b>(11:13 4,453 → <b>+40</b>)예요. '
    '<b>레전드가 다시 작동했어요</b> — 04:30~11:00에 11회 연속 무효였는데, 이번엔 유닛 197'
    '(티켓 발매기 사용하기)에서 「레전드 +40 XP」 → 보석 100 결제 → 스토리형 레전드 「券売機のピンチ」를 '
    '<b>오답 0으로 통과</b>해 +40을 받았어요(보석 16,156 → <b>16,056</b>). 원인은 유닛 인스턴스 문제였고, '
    '유닛 195·196에도 레전드가 남아 있어요(회당 보석 100). 이어서 유닛 197 연습을 시작했지만 작문 2문제를 '
    '틀려(「一番人気のあるハッシュタグは何ですか。」를 물음표로 씀) <b>하트가 0/5</b>가 되어 세션을 종료했어요'
    '(리필은 보석 450, 결제하지 않음). 5위 Надя와 <b>+145점</b>, 6위 Simon과 <b>+265점</b>으로 4위는 지켜지고 있고, '
    '3위 LACRO-POLE과는 <b>-787점</b>이에요. 1위 Keith G10(9,432)와는 <b>-4,939점</b> 차. '
    '2위 Холерик 5,676 · 7위 thuhoa 3,602 · 8위 Khao Zeus 3,220 · 9위 Annabel Twinkleberry 3,099 · '
    '10위 gerardo 2,830 · 11위 Iyo sky 2,630 · 12위 マタマユ 1,903 · 13위 Harshal 1,437 · 14위 Batuhan 1,302 · '
    '15위 Syffancipa 905이에요. 리그 마감 12-13(일) 19:00까지 <b>1일</b>.'
)

ROUTINE = (
    '12-12 <b>11:30 회차</b>는 <b>+40 XP</b>로 마쳤어요. 지침대로 레전드 결제를 다른 유닛(197)에서 <b>딱 1회</b> '
    '시도했는데 이번엔 <b>정상 결제</b>되어 스토리형 레전드를 오답 없이 통과했어요(보석 100 사용). '
    '이어서 무료 연습을 시작했지만 작문 2문제 오답으로 <b>하트가 0/5</b>가 되어 「남은 하트가 없습니다! / '
    '채우기 450」 팝업에서 「아니요, 괜찮아요」를 골라 <b>보석은 쓰지 않았어요</b>. 5위 <b>+145점</b> · '
    '6위 <b>+265점</b>이라 4위는 안전하지만, 하트가 0이라 다음 회차 전에 <b>리필(보석 450) 또는 무료 회복</b>이 '
    '필요해요. 3위까지 <b>-787점</b> — 레전드 허용 시 회당 +40으로 좁힐 수 있어요. '
    '스트릭은 <b>818일</b>째 그대로예요.'
)

EDITS = [
    ('<div class="snap"><i></i>SNAPSHOT · 12.12 11:13</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.12 11:41</div>', 1),
    ('<span>5개 방 · 12.12 11:13 기준</span>',
     '<span>5개 방 · 12.12 11:41 기준</span>', 1),
    ("var STATUS_VER = '20261212_1113';",
     "var STATUS_VER = '20261212_1141';", 1),

    ('<span class="chip p"><i></i>리그 4위 · 4,453 XP</span>',
     '<span class="chip p"><i></i>리그 4위 · 4,493 XP</span>', 1),
    ('<span class="desc">818일 연속 · 리그 4위 4,453 XP (-4,979)</span>',
     '<span class="desc">818일 연속 · 리그 4위 4,493 XP (-4,939)</span>', 1),

    ('<div class="cap">연속 스트릭 · 12-12 11:13 확인</div>',
     '<div class="cap">연속 스트릭 · 12-12 11:41 확인</div>', 1),
    ('<span class="chip p"><i></i>하트 2/5</span>',
     '<span class="chip p"><i></i>하트 0/5</span>', 1),
    ('<span class="chip g"><i></i>보석 16,156</span>',
     '<span class="chip g"><i></i>보석 16,056</span>', 1),
    ('<p class="foot">무료 계정 · 하트 2/5 · 보석 16,156개 · 12-12 11:13 기준</p>',
     '<p class="foot">무료 계정 · 하트 0/5 · 보석 16,056개 · 12-12 11:41 기준</p>', 1),

    ('<div class="xp">5676<small>-1,223</small></div>',
     '<div class="xp">5676<small>-1,183</small></div>', 1),
    ('<div class="xp">5280<small>-827</small></div>',
     '<div class="xp">5280<small>-787</small></div>', 1),
    ('<div class="xp">4453<small>-4,979</small></div>',
     '<div class="xp">4493<small>-4,939</small></div>', 1),
    ('<div class="xp">4348<small>+105</small></div>',
     '<div class="xp">4348<small>+145</small></div>', 1),
    ('<div class="xp">4228<small>+225</small></div>',
     '<div class="xp">4228<small>+265</small></div>', 1),
    ('<div class="xp">3602<small>+811</small></div>',
     '<div class="xp">3602<small>+891</small></div>', 1),

    ('<div class="tm" style="font-size:12px">4위 · 1위 -4,979 · 5위 +105</div>',
     '<div class="tm" style="font-size:12px">4위 · 1위 -4,939 · 5위 +145</div>', 1),

    ('<li><b>@꿍이</b> — 11:13 기준 <b>4위 4,453 XP</b> · 1위와 -4,979점 · 5위와 +105점 · 하트 2/5 · 보석 16,156 · 818일 · 리그 마감 12-13 19:00</li>',
     '<li><b>@꿍이</b> — 11:41 기준 <b>4위 4,493 XP</b> · 1위와 -4,939점 · 5위와 +145점 · 하트 0/5 · 보석 16,056 · 818일 · 리그 마감 12-13 19:00</li>', 1),

    ("'리그 4위 4,453 XP · 1위와 -4,979 차! 5위와 +105! (11:13 확인분)',",
     "'리그 4위 4,493 XP · 1위와 -4,939 차! 5위와 +145! (11:41 확인분)',", 1),
    ("'레전드 결제가 또 막혀서 레슨 3세션으로 +40 쌓았어요. 하트는 2/5, 보석 16,156 🦉',",
     "'레전드가 살아났어요! 유닛 197 스토리형 레전드로 +40. 하트는 0/5라 리필이 필요해요 🦉',", 1),
    ("['owl', '818일 연속 스트릭! 리그는 4,453 XP로 4위예요. 11:00엔 레슨 3세션으로 +40 쌓았어요 🦉', 42],",
     "['owl', '818일 연속 스트릭! 리그는 4,493 XP로 4위예요. 11:30엔 레전드로 +40 쌓았어요 🦉', 42],", 1),
    ("'1위와 -4,979점 차예요. 4위이고 5위와는 105점 차예요 🦉',",
     "'1위와 -4,939점 차예요. 4위이고 5위와는 145점 차예요 🦉',", 1),
]

for path in TARGETS:
    with io.open(path, encoding="utf-8") as f:
        html = f.read()

    note_start = html.index('<p class="note">11:13 순위 확인')
    note_end = html.index('</p>', note_start) + 4
    html = html[:note_start] + '<p class="note">' + NOTE + '</p>' + html[note_end:]

    rout_start = html.index('<p class="note">12-12 <b>11:00 회차</b>')
    rout_end = html.index('</p>', rout_start) + 4
    html = html[:rout_start] + '<p class="note">' + ROUTINE + '</p>' + html[rout_end:]

    for old, new, count in EDITS:
        found = html.count(old)
        if found != count:
            raise SystemExit("[MISS] %s: %d회 발견 (기대 %d): %s" % (path, found, count, old[:90]))
        html = html.replace(old, new, count)

    with io.open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("OK", path)
