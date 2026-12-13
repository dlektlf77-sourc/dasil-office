#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-14 02:05 듀오링고 새벽 회차 반영
- 820일 연속 스트릭 갱신 (12-14 00:00 이후 첫 학습)
- 다이아몬드 토너먼트 3위 505 XP → 1위 820 XP (+315 XP)
- 영어 점프 테스트 6회 (유닛 23·24·25·26·27·28, 각 +50 XP) · 오답 0 전부 「완벽한 레슨」
- 보석 419(한 개도 사용 안 함: 414 → 419, 완료 보상 +5) · 하트 5/5 · 2배 XP 부스트 없음 확인
"""
import io
import sys

TARGETS = sys.argv[1:] or ["index.html"]

NEW_ROWS = '''        <div class="lb">
          <div class="lb-row me">
            <div class="rk">1</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">820<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">2</div>
            <div class="who">
              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:86%"></i></div>
            </div>
            <div class="xp">702<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">조성호</div>
              <div class="bar"><i style="width:73%"></i></div>
            </div>
            <div class="xp">598<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">4</div>
            <div class="who">
              <div class="nm">Kei</div>
              <div class="bar"><i style="width:48%"></i></div>
            </div>
            <div class="xp">390<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">5</div>
            <div class="who">
              <div class="nm">shizuka</div>
              <div class="bar"><i style="width:44%"></i></div>
            </div>
            <div class="xp">360<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">6</div>
            <div class="who">
              <div class="nm">けっけ</div>
              <div class="bar"><i style="width:43%"></i></div>
            </div>
            <div class="xp">354<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">7</div>
            <div class="who">
              <div class="nm">Sneha Dey</div>
              <div class="bar"><i style="width:12%"></i></div>
            </div>
            <div class="xp">100<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">8</div>
            <div class="who">
              <div class="nm">naorion</div>
              <div class="bar"><i style="width:8%"></i></div>
            </div>
            <div class="xp">63<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">9</div>
            <div class="who">
              <div class="nm">sumaiya mahdia</div>
              <div class="bar"><i style="width:6%"></i></div>
            </div>
            <div class="xp">52<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">10</div>
            <div class="who">
              <div class="nm">Jenny He · 준결승 마지노선</div>
              <div class="bar"><i style="width:6%"></i></div>
            </div>
            <div class="xp">50<small>XP</small></div>
          </div>
        </div>
        '''

NOTE_NEW = (
    '🆕 <b>12-14 01:30~02:05 새벽 회차</b> — 다실 님 "등급이떨어졌어" 확인 요청으로 먼저 순위를 봤더니 <b>토너먼트 3위 505 XP</b>'
    '(1위 Lena 702 · 2위 조성호 598)였어요. 지시대로 <b>영어 점프 테스트</b>만 연속으로 돌려 '
    '<b>유닛 23</b>(<code>/lesson/unit/33/test</code>) · <b>유닛 24</b>(<code>/34/test</code>) · <b>유닛 25</b>(<code>/35/test</code>) · '
    '<b>유닛 26</b>(<code>/36/test</code>) · <b>유닛 27</b>(<code>/37/test</code>) · <b>유닛 28</b>(<code>/38/test</code>) <b>6회</b>를 '
    '<b>전부 오답 0 · 「완벽한 레슨」</b>으로 통과했어요(각 <b>+50 XP</b>, 6회 <b>+300 XP</b>). '
    '그 결과 <b>505 → 820 XP</b>가 되어 <b>1위 탈환</b>(2위 Lena 702와 <b>+118</b>, 3위 조성호 598과 <b>+222</b>)했어요. '
    '<b>보석은 한 개도 쓰지 않았어요</b>(414 → 419, 완료 보상 +5) · 하트 <b>5/5</b> 유지 · '
    '<b>820일 연속 스트릭</b> 갱신을 완료 화면에서 확인했어요. 무료 <b>2배 XP 부스트</b>는 상점(<code>/shop</code>)에 여전히 없어서(슈퍼·하트 채우기·연속 학습 멈춤뿐) 그냥 무료 점프만 돌렸어요. '
    '학습 뒤엔 <code>/courses</code>에서 <b>일본어 코스로 복귀</b>해 뒀어요. 영어 코스는 <b>유닛 28 잠금 해제</b> 상태이고, '
    '체스 점프 테스트는 다음 회차 후보로 남아 있어요.'
)

EDITS = [
    ('<div class="snap"><i></i>SNAPSHOT · 12.13 21:42</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.14 02:05</div>', 1),

    ('<span class="chip p"><i></i>12-13 주간 최종 2위 · 8,289 XP</span>',
     '<span class="chip p"><i></i>토너먼트 1위 · 820 XP</span>', 1),
    ('<span class="chip"><i></i>🎉 다이아몬드 토너먼트 잠금 해제</span>',
     '<span class="chip"><i></i>🔥 820일 연속 스트릭</span>', 1),

    ('<div class="k">다이아몬드 리그 · 12-13 주간 마감</div>',
     '<div class="k">다이아몬드 토너먼트 · 12-20 마감</div>', 1),
    ('<div class="v">2<small>위</small></div>',
     '<div class="v">1<small>위</small></div>', 1),
    ('<div class="m">12-13 주간 <b>최종 2위</b> · 8,289 XP<br><b>다이아몬드 토너먼트</b> 2위 · 490 XP(12-20 마감) · 1위와 -212 · 하트 5/5 · 보석 414 · 819일</div>',
     '<div class="m">12-14 새벽 <b>토너먼트 1위</b> · 820 XP<br>2위 Lena 702(+118) · 3위 조성호 598 · 하트 5/5 · 보석 419 · 820일</div>', 1),

    ('<span>최종 2위 · 8,289 XP</span>',
     '<span>토너먼트 1위 · 820 XP</span>', 1),
    ('<span>819일 연속 · 보석 414</span>',
     '<span>820일 연속 · 보석 419</span>', 1),

    ('<small>12.13 19:00 · 발표 · 오늘 신청 24건 · 위버스 · 듀오링고</small>',
     '<small>12.14 02:05 · 토너먼트 1위 820 XP · 820일 · 보석 0 사용</small>', 1),

    ('<div class="chk-duo"><b>2위</b><span>8,289 XP</span></div>',
     '<div class="chk-duo"><b>1위</b><span>820 XP</span></div>', 1),
    ('<p class="chk-li">12-13 주간 <b>최종 2위</b>로 마감 · 상위 12위 자격으로 <b>다이아몬드 토너먼트 잠금 해제</b></p>',
     '<p class="chk-li"><b>다이아몬드 토너먼트 1위</b> · 2위 Lena 702(<b>+118</b>) · 3위 조성호 598(<b>+222</b>)</p>', 1),
    ('<p class="chk-li"><b>819일</b> 연속 · 보석 <b>1,169</b> · 하트 <b>0/5</b> · 새 주간(12-13 19:00~12-20 19:00) <b>0 XP</b>에서 시작</p>',
     '<p class="chk-li"><b>820일</b> 연속 · 보석 <b>419</b> · 하트 <b>5/5</b> · 이번 회차 보석 <b>0개</b> 사용</p>', 1),
    ('<p class="chk-li"><span class="mu">토너먼트 2위 490 XP · 하트 5/5 · 보석 414 (21:42 확인)</span></p>',
     '<p class="chk-li"><span class="mu">영어 점프 테스트 6회 +300 XP(보석 0, 전부 완벽한 레슨) · 12-14 02:05 확인</span></p>', 1),

    ('<span class="t">🦉 12-13 주간 최종 2위!</span>',
     '<span class="t">🦉 토너먼트 1위 · 820 XP!</span>', 1),
    ('<span class="desc">819일 연속 · 12-13 주간 최종 2위 8,289 XP</span>',
     '<span class="desc">820일 연속 · 토너먼트 1위 820 XP</span>', 1),

    ('<div class="n">819<small>일</small></div>',
     '<div class="n">820<small>일</small></div>', 1),
    ('<div class="cap">연속 스트릭 · 12-13 19:01 확인</div>',
     '<div class="cap">연속 스트릭 · 12-14 02:05 확인</div>', 1),
    ('<span class="chip p"><i></i>하트 2/5</span>',
     '<span class="chip p"><i></i>하트 5/5</span>', 1),
    ('<span class="chip g"><i></i>보석 414</span>',
     '<span class="chip g"><i></i>보석 419</span>', 1),

    ('<div class="head-note">2위 · 490 XP 🦉</div>',
     '<div class="head-note">1위 · 820 XP 🦉</div>', 1),
    ('<p class="note" style="margin:0 0 8px">12-13 19:00 시작한 <b>다이아몬드 토너먼트</b>(12-20 19:00 마감)예요 · 상위 10위가 준결승 진출, 현재 <b>2위 490 XP</b>(1위 Lena 702와 -212, 3위 Kei 390과 +100). 직전 12-13 주간 다이아몬드 리그는 <b>최종 2위</b>(8,289 XP)로 마감하며 잠금 해제됐어요.</p>',
     '<p class="note" style="margin:0 0 8px">12-13 19:00 시작한 <b>다이아몬드 토너먼트</b>(12-20 19:00 마감)예요 · 상위 10위가 준결승 진출, 현재 <b>1위 820 XP</b>(2위 Lena 702와 <b>+118</b>, 3위 조성호 598과 <b>+222</b>). 직전 12-13 주간 다이아몬드 리그는 <b>최종 2위</b>(8,289 XP)로 마감하며 잠금 해제됐어요.</p>', 1),
    ('<div class="tm" style="font-size:12px">토너먼트 2위 · 490 XP</div>',
     '<div class="tm" style="font-size:12px">토너먼트 1위 · 820 XP</div>', 1),

    ('<p class="foot">무료 계정 · 하트 5/5 · 보석 414개 · 토너먼트 2위 490 XP · 12-13 21:42 기준</p>',
     '<p class="foot">무료 계정 · 하트 5/5 · 보석 419개 · 토너먼트 1위 820 XP · 12-14 02:05 기준</p>', 1),

    ("var STATUS_VER = '20261213_2034';",
     "var STATUS_VER = '20261214_0205';", 1),

    ('<li><b>@꿍이</b> — <b>12-13 주간 최종 2위</b> · 8,289 XP · <b>다이아몬드 토너먼트 잠금 해제</b> · 새 주간 12-13 19:00~12-20 19:00 토너먼트 <b>2위 490 XP</b>(21:42) · 하트 5/5 · 보석 414 · 819일</li>',
     '<li><b>@꿍이</b> — <b>12-14 새벽 토너먼트 1위 820 XP</b>(영어 점프 테스트 6회 +300 · 보석 0) · 하트 5/5 · 보석 419 · <b>820일</b></li>', 1),

    ("['owl', '819일 연속 스트릭! 12-13 주간은 8,289 XP로 최종 2위예요. 토너먼트는 2위 490 XP · 하트 5/5 🦉', 42],",
     "['owl', '820일 연속 스트릭! 토너먼트는 1위 820 XP · 하트 5/5 · 보석 419 🦉', 42],", 1),
    ("'스트릭은 819일째! 끊기지 않게 챙길게요',",
     "'스트릭은 820일째! 끊기지 않게 챙길게요',", 1),
]

for path in TARGETS:
    with io.open(path, encoding="utf-8") as f:
        html = f.read()

    # 리그 표 블록 통째 교체
    start = html.index('<div class="lb">')
    end = html.index('<p class="note">🆕 <b>21:00~21:42 회차</b>')
    if '490<small>XP</small>' not in html[start:end]:
        raise SystemExit("[MISS] 리그 표 블록이 예상과 다릅니다")
    html = html[:start] + NEW_ROWS + '<p class="note">' + NOTE_NEW + '</p>\n        ' + html[end:]

    for old, new, count in EDITS:
        found = html.count(old)
        if found != count:
            raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:90]))
        html = html.replace(old, new, count)

    old_foot = '2026.12.13 19:00 기준'
    n = html.count(old_foot)
    if n < 1:
        raise SystemExit("[MISS] 푸터 기준 시각 없음")
    html = html.replace(old_foot, '2026.12.14 02:05 기준')

    with io.open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("OK", path, "| 푸터 갱신", n, "곳")
