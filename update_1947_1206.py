#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-06 19:35~19:47 회차 최종 (유닛 142·143 점프 테스트 통과 · 새 주간 100 XP 4위) 스냅샷 반영 (다실 오피스)"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.06 19:40</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.06 19:47</div>')
rep("var STATUS_VER = '20261206_1940';",
    "var STATUS_VER = '20261206_1947';")

# ── 히어로 칩 · 방 목록 · 리그 탭 ──────────────────────────────
rep('<span class="chip p"><i></i>리그 2위 · 50 XP</span>',
    '<span class="chip p"><i></i>리그 4위 · 100 XP</span>')
rep('<span class="desc">812일 연속 · 리그 2위 50 XP (-394)</span>',
    '<span class="desc">812일 연속 · 리그 4위 100 XP (-344)</span>')
rep('<span class="t">🦉 듀오링고 2위 · -394 추격 중</span>',
    '<span class="t">🦉 듀오링고 4위 · -344 추격 중</span>')

# ── 리더보드 ──────────────────────────────────────────────────
rep("""<div class="rk">2</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:11%"></i></div>
            </div>
            <div class="xp">50<small>-394</small></div>""",
    """<div class="rk">4</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:23%"></i></div>
            </div>
            <div class="xp">100<small>-344</small></div>""")
rep("""<div class="rk">3</div>
            <div class="who">
              <div class="nm">Harshal · Syffancipa · gerardo</div>
              <div class="bar"><i style="width:69%"></i></div>
            </div>
            <div class="xp">50<small>-394</small></div>""",
    """<div class="rk">2</div>
            <div class="who">
              <div class="nm">LACRO-POLE</div>
              <div class="bar"><i style="width:42%"></i></div>
            </div>
            <div class="xp">185<small>-259</small></div>""")

rep('<div class="tm" style="font-size:12px">2위 · 1위 -394 추격</div>',
    '<div class="tm" style="font-size:12px">4위 · 1위 -344 추격</div>')

# ── 리더보드 노트 ─────────────────────────────────────────────
old_note_start = '<p class="note">19:35 회차 후(19:39 리더보드) 기준'
idx = html.find(old_note_start)
if idx < 0:
    raise SystemExit("[MISS] 리더보드 노트를 찾지 못했습니다")
end = html.find('</p>', idx)
html = html[:idx] + ('<p class="note">19:35~19:47 회차 후(19:47 리더보드) 기준 <b>새 주간 다이아몬드 리그 4위 100 XP</b> · 1위 Keith G10(444)와 <b>-344점</b> 차(2위 LACRO-POLE 185 · 3위 Batuhan 150 · 5위 マタマユ 85 · 6위 Harshal 80 · 7위 Надя 72 · 8위 Annabel Twinkleberry 68 · 9위 Iyo sky 60 · 10위 Syffancipa 50)예요. 새 주간은 <b>12-06 19:00 개시 · 12-13 일요일 19:00 마감</b>이고, 지난주 다이아몬드 리그는 마감 직전 확인값 <b>2위 7,279 XP</b>(1위 jaclin vats 8,481 · -1,202)로 끝났어요 — 19:00 넘어 접속했을 때 마감 보상 팝업은 뜨지 않았고 리더보드가 새 주간 0 XP로 초기화돼 있었어요. 다실 님의 <b>“점프미션도해”·“7시이후도 1위유지해줘”</b> 지시로 <b>유닛 142 「교통사고의 원인에 대해 토론하기」</b>와 <b>유닛 143 「악천후로 인한 사고 설명하기」</b> 점프 테스트를 연속 통과해 <b>+100 XP</b>를 쌓고 두 유닛을 잠금 해제했어요(접속 직후 0 XP·전원 0 XP였고, 그사이 다른 참가자들이 먼저 점수를 내 19:47 현재 4위예요). 문항은 시트벨트·낙석·사고·파손·표지판·에어백·가속 페달·핸들·고장·안전성 어휘 4지선다와 「タクシーのシートベルト」·「落石注意の看板が立っていました」·「登山道では落石に注意してください」·「友達が公園で走っていて倒れました」·「車の壊れ方がかなり酷いです」·「アクセルをゆっくり踏むように注意しています」 같은 조립·작문이었어요. 점프 테스트는 하트를 쓰지 않아 <b>하트 5/5</b> 그대로, 스트릭 <b>812일</b>, 보석 <b>18,367</b>이에요. 오늘의 퀘스트 3종(50 XP 획득 · 레슨 4개 80% 이상 · 20분 학습)도 모두 완료됐어요. 체스 PvP·힌트·보석 100개 레전드 도전은 쓰지 않았고 Super 팝업은 “아니요, 괜찮아요”로 닫았어요. 19:50 이후 새 테스트를 시작하지 않고 <b>19:48 browser_close</b>로 20:00 회차와 겹치지 않게 정리했어요. 다음 점프 링크는 <b>유닛 144·145</b>가 열려 있어요.</p>') + html[end + 4:]

# ── 오늘의 루틴 ──────────────────────────────────────────────
rep('<div class="nm">19:35 새 주간 첫 회차는 일본어 유닛 142 점프 테스트 1회 통과(+50 XP) · 다음은 유닛 143·144 점프 · 체스 /practice·PvP는 다음 회차 · 힌트 금지 유지</div>',
    '<div class="nm">19:35 새 주간 첫 회차는 일본어 유닛 142·143 점프 테스트 2회 통과(+100 XP) · 다음은 유닛 144·145 점프 · 체스 /practice·PvP는 다음 회차 · 힌트 금지 유지</div>')

old_routine_start = '<p class="note">19:35~19:39 <b>새 주간 첫 회차</b>는'
idx2 = html.find(old_routine_start)
if idx2 < 0:
    raise SystemExit("[MISS] 루틴 노트를 찾지 못했습니다")
end2 = html.find('</p>', idx2)
html = html[:idx2] + ('<p class="note">19:35~19:47 <b>새 주간 첫 회차</b>는 <b>🇯🇵 일본어</b> 점프 테스트 두 개를 연속 통과해 <b>+100 XP</b>를 냈어요 — <b>유닛 142 「교통사고의 원인에 대해 토론하기」(+50 XP)</b> → <b>유닛 143 「악천후로 인한 사고 설명하기」(+50 XP)</b>이고, 완료 화면에서 “이 레슨에서 50 XP를 획득했습니다”와 “유닛 142·143을(를) 잠금 해제했습니다!”를 확인했어요. 문항은 4지선다(公開·監視·ぶつけます·縮小します·事故·内容·看板·標識·依存する·翻訳·ギフトカード 등)와 어순 조립(「タクシーのシートベルト」·「안전벨트의 중요성」·「落石注意の看板が立っていました」·「에어백 덕분에 다치지 않았습니다」), 작문(「友達が公園で走っていて倒れました」·「登山道では落石に注意してください」·「狭い所で肘を何度もぶつけたことがあります」·「車の壊れ方がかなり酷いです」·「ガラスのドアがよく見えなくて頭をぶつけたことがあります」·「強い風が吹くと木が倒れます」·「アクセルをゆっくり踏むように注意しています」·「標識がよく見えない所では事故が起こりやすいです」)이었어요. 점프 테스트는 하트를 쓰지 않아 <b>하트 5/5</b>·보석 18,367 유지, 스트릭 812일이고 오늘의 퀘스트 3종도 모두 완료됐어요. 19:50 이후 새 테스트를 시작하지 않고 <b>19:48 browser_close</b>로 마무리했고, 체스 PvP·힌트·레전드 도전 금지 규칙은 그대로예요.</p>') + html[end2 + 4:]

# ── 푸터 ────────────────────────────────────────────────────
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 18,367개 · 12-06 19:40 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 18,367개 · 12-06 19:47 기준</p>')

# ── 셋톡 요약 · 올빼미 대사 ───────────────────────────────────
rep('<li><b>@꿍이</b> — 듀오링고 <b>812일 · 새 주간 50 XP</b> 2위(1위 Keith G10 444, -394) · 유닛 142 점프 테스트 통과(+50 XP) · 하트 5/5 · 19:35 새 주간 첫 회차·오피스 반영</li>',
    '<li><b>@꿍이</b> — 듀오링고 <b>812일 · 새 주간 100 XP</b> 4위(1위 Keith G10 444, -344) · 유닛 142·143 점프 테스트 통과(+100 XP) · 하트 5/5 · 19:35 새 주간 첫 회차·오피스 반영</li>')

rep("'리그 2위 50 XP · 1위와 -394 차!',",
    "'리그 4위 100 XP · 1위와 -344 차!',")
rep("['owl', '812일 연속 스트릭! 새 주간 리그는 50 XP로 2위, 1위와 -394점 차예요 🥈', 42],",
    "['owl', '812일 연속 스트릭! 새 주간 리그는 100 XP로 4위, 1위와 -344점 차예요 🦉', 42],")
rep("'🦉 듀오링고 2위 · -394 추격 중',",
    "'🦉 듀오링고 4위 · -344 추격 중',")
rep("'1위와 -394점 차예요. 방금 새 주간 첫 회차로 유닛 142 점프 테스트를 통과해 +50 XP 쌓았어요 🦉',",
    "'1위와 -344점 차예요. 방금 새 주간 첫 회차로 유닛 142·143 점프 테스트를 통과해 +100 XP 쌓았어요 🦉',")

for old, new, count in edits:
    found = html.count(old)
    if found != count:
        raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:70]))
    html = html.replace(old, new, count)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)

print("OK: %d edits applied" % len(edits))
