#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-07 06:00~06:20 회차 (유닛 144·145·146 점프 테스트 3연속 통과 · 새 주간 350 XP 9위) 스냅샷 반영"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.06 19:47</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.07 06:20</div>')
rep("var STATUS_VER = '20261206_1947';",
    "var STATUS_VER = '20261207_0620';")

# ── 히어로 칩 · 방 목록 · 리그 탭 ──────────────────────────────
rep('<span class="chip p"><i></i>리그 4위 · 100 XP</span>',
    '<span class="chip p"><i></i>리그 9위 · 350 XP</span>')
rep('<span class="desc">812일 연속 · 리그 4위 100 XP (-344)</span>',
    '<span class="desc">813일 연속 · 리그 9위 350 XP (-820)</span>')
rep('<span class="t">🦉 듀오링고 4위 · -344 추격 중</span>',
    '<span class="t">🦉 듀오링고 9위 · -820 추격 중</span>')
rep("'🦉 듀오링고 4위 · -344 추격 중',",
    "'🦉 듀오링고 9위 · -820 추격 중',")

# ── 오피스 듀오링고 카드 머리 · 칩 ─────────────────────────────
rep('<span class="chip p"><i></i>하트 5/5</span>',
    '<span class="chip p"><i></i>하트 4/5</span>')
rep('<span class="chip g"><i></i>보석 18,367</span>',
    '<span class="chip g"><i></i>보석 18,382</span>')
rep('<div class="head-note">2위 🥈</div>',
    '<div class="head-note">9위 🦉</div>')

# ── 리더보드 ──────────────────────────────────────────────────
rep("""<div class="nm">Keith G10</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">444<small>XP</small></div>""",
    """<div class="nm">Batuhan</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">1170<small>XP</small></div>""")
rep("""<div class="nm">LACRO-POLE</div>
              <div class="bar"><i style="width:42%"></i></div>
            </div>
            <div class="xp">185<small>-259</small></div>""",
    """<div class="nm">gerardo</div>
              <div class="bar"><i style="width:64%"></i></div>
            </div>
            <div class="xp">750<small>-420</small></div>""")
rep("""<div class="rk">4</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:23%"></i></div>
            </div>
            <div class="xp">100<small>-344</small></div>""",
    """<div class="rk">9</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:30%"></i></div>
            </div>
            <div class="xp">350<small>-820</small></div>""")

rep('<div class="tm" style="font-size:12px">4위 · 1위 -344 추격</div>',
    '<div class="tm" style="font-size:12px">9위 · 1위 -820 추격</div>')

# ── 리더보드 노트 ─────────────────────────────────────────────
old_note_start = '<p class="note">19:35~19:47 회차 후(19:47 리더보드) 기준'
idx = html.find(old_note_start)
if idx < 0:
    raise SystemExit("[MISS] 리더보드 노트를 찾지 못했습니다")
end = html.find('</p>', idx)
new_note = ('<p class="note">06:00~06:20 회차 후(06:20 리더보드) 기준 <b>새 주간 다이아몬드 리그 9위 350 XP</b> · 1위 Batuhan(1,170)와 <b>-820점</b> 차'
            '(2위 gerardo 750 · 3위 Надя 628 · 4위 Annabel Twinkleberry 588 · 5위 LACRO-POLE 530 · 6위 Keith G10 444 · 7위 Холерик Меланхольный 399 · 8위 Iyo sky 390 · 10위 Harshal 338)예요. '
            '새 주간은 <b>12-06 19:00 개시 · 12-13 일요일 19:00 마감</b>이에요. '
            '다실 님의 <b>“점프미션도해”·“7시이후도 1위유지해줘”</b> 지시대로 이번 회차는 <b>🇯🇵 일본어 점프 테스트</b>만 세 번 연속 통과해 <b>+200 XP</b>를 쌓았어요 — '
            '<b>유닛 144 「경미한 사고 신고하기」(+50 XP)</b> → <b>유닛 145 「대중교통과 안전에 대해 말하기」(+50 XP)</b> → <b>유닛 146 「비상 가방 싸기」(+100 XP)</b>이고, '
            '완료 화면에서 “유닛 144·145·146을(를) 잠금 해제했습니다!”와 순위 상승 팝업(11위 → <b>9위</b>)을 확인했어요. '
            '문항은 일시정지·통화·폭설·토사붕괴·의도적으로·보험회사·경상·접촉사고·자기평가·대중교통·타이어·비상 가방 같은 어휘 4지선다와 '
            '「大雪で一時停止の標識が見えにくくなります」·「軽傷でしたが念のため検査を受けました」·「交通事故のせいで道が混んでいました」·「タイヤに問題がないか確認してください」·「背の高い建物を離れて避難してください」·「急いで走るのは危険です」 같은 조립·작문이었어요. '
            '점프 테스트는 하트를 쓰지 않아 <b>하트 4/5</b>(오늘 00·03시 회차에서 1개 사용) 그대로, 스트릭 <b>813일</b>, 보석 <b>18,382</b>예요. '
            '오늘의 퀘스트 3종(50 XP 획득 · 15분 학습 · 레슨 5개 90% 이상)도 모두 완료됐어요. '
            '체스 PvP·힌트·보석 100개 레전드 도전은 쓰지 않았고 Super 팝업은 “아니요, 괜찮아요”로 닫았어요. '
            '06:18 이후 새 테스트를 시작하지 않고 <b>06:20 browser_close</b>로 @뮤즈의 06:30 영어 회차와 겹치지 않게 정리했어요. 다음 점프 링크는 <b>유닛 147·148</b>이 열려 있어요.</p>')
html = html[:idx] + new_note + html[end + 4:]

# ── 오늘의 루틴 ──────────────────────────────────────────────
rep('<div class="nm">19:35 새 주간 첫 회차는 일본어 유닛 142·143 점프 테스트 2회 통과(+100 XP) · 다음은 유닛 144·145 점프 · 체스 /practice·PvP는 다음 회차 · 힌트 금지 유지</div>',
    '<div class="nm">06:00 회차는 일본어 유닛 144·145·146 점프 테스트 3회 통과(+200 XP) · 다음은 유닛 147·148 점프 · 체스 /practice·PvP는 다음 회차 · 힌트 금지 유지</div>')

old_routine_start = '<p class="note">19:35~19:47 <b>새 주간 첫 회차</b>는'
idx2 = html.find(old_routine_start)
if idx2 < 0:
    raise SystemExit("[MISS] 루틴 노트를 찾지 못했습니다")
end2 = html.find('</p>', idx2)
new_routine = ('<p class="note">06:00~06:20 <b>월요일 첫 회차</b>는 <b>🇯🇵 일본어</b> 점프 테스트 세 개를 연속 통과해 <b>+200 XP</b>를 냈어요 — '
               '<b>유닛 144 「경미한 사고 신고하기」(+50 XP)</b> → <b>유닛 145 「대중교통과 안전에 대해 말하기」(+50 XP)</b> → <b>유닛 146 「비상 가방 싸기」(+100 XP)</b>이고, '
               '완료 화면에서 “이 레슨에서 50/100 XP를 획득했습니다”와 “유닛 144·145·146을(를) 잠금 해제했습니다!”를 확인했어요. '
               '문항은 4지선다(リフォーム·生徒会·一時停止·通話·土砂崩れ·意図的に·保険会社·事故·경찰·におい·危ない·대단한·使う·安全·空気·大事 등)와 '
               '어순 조립(「폭설로 정지 표지판이 잘 보이지 않게 됩니다」·「일시 정지 위반」·「눈 오는 날의 통화」·「의도적으로 천천히 달립니다」·「보험회사의 서류」·「경상이었지만 만일을 대비해 검사를 받았습니다」·「의사에 따르면 경상이라고 합니다」·「가벼운 접촉이었습니다」·「교통사고 때문에 길이 막혀 있었어요」·「별거 아니니까 괜찮아요」·「대중교통 요금」), '
               '작문(「大雪で一時停止の標識が見えにくくなります」·「わざと大通りを選んで走ろうとしています」·「軽いけがだったので、すぐに家に帰りました」·「台所のガス漏れ」·「交通事故保険」·「タイヤに問題がないか確認してください」·「自己評価の重要性」·「冷静な自己評価」·「公共交通の料金」·「公共交通のマナー」)이었어요. '
               '점프 테스트는 하트를 쓰지 않아 <b>하트 4/5</b>·보석 18,382 유지, 스트릭 <b>813일</b>이고 오늘의 퀘스트 3종도 모두 완료됐어요. '
               '06:18 이후 새 테스트를 시작하지 않고 <b>06:20 browser_close</b>로 마무리했고, 체스 PvP·힌트·레전드 도전 금지 규칙은 그대로예요.</p>')
html = html[:idx2] + new_routine + html[end2 + 4:]

# ── 푸터 ────────────────────────────────────────────────────
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 18,367개 · 12-06 19:47 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 18,382개 · 12-07 06:20 기준</p>')

# ── 셋톡 요약 · 올빼미 대사 ───────────────────────────────────
rep('<li><b>@꿍이</b> — 듀오링고 <b>812일 · 새 주간 100 XP</b> 4위(1위 Keith G10 444, -344) · 유닛 142·143 점프 테스트 통과(+100 XP) · 하트 5/5 · 19:35 새 주간 첫 회차·오피스 반영</li>',
    '<li><b>@꿍이</b> — 듀오링고 <b>813일 · 새 주간 350 XP</b> 9위(1위 Batuhan 1,170, -820) · 유닛 144·145·146 점프 테스트 통과(+200 XP) · 하트 4/5 · 06:00 월요일 첫 회차·오피스 반영</li>')

rep("'리그 4위 100 XP · 1위와 -344 차!',",
    "'리그 9위 350 XP · 1위와 -820 차!',")
rep("'812일 스트릭 오늘도 갱신 🔥',",
    "'813일 스트릭 오늘도 갱신 🔥',")
rep("['owl', '812일 연속 스트릭! 새 주간 리그는 100 XP로 4위, 1위와 -344점 차예요 🦉', 42],",
    "['owl', '813일 연속 스트릭! 새 주간 리그는 350 XP로 9위, 1위와 -820점 차예요 🦉', 42],")
rep("'1위와 -344점 차예요. 방금 새 주간 첫 회차로 유닛 142·143 점프 테스트를 통과해 +100 XP 쌓았어요 🦉',",
    "'1위와 -820점 차예요. 방금 06시 회차로 유닛 144·145·146 점프 테스트를 통과해 +200 XP 쌓았어요 🦉',")
rep("'스트릭은 812일째! 끊기지 않게 챙길게요',",
    "'스트릭은 813일째! 끊기지 않게 챙길게요',")

for old, new, count in edits:
    found = html.count(old)
    if found != count:
        raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:70]))
    html = html.replace(old, new, count)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)

print("OK: %d edits applied" % len(edits))
