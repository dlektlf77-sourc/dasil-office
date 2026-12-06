#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-06 19:35 회차 (새 주간 다이아몬드 리그 개시 · 유닛 142 점프 테스트 통과 · 50 XP 2위) 스냅샷 반영 (다실 오피스)"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.06 18:46</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.06 19:56</div>')
rep("var STATUS_VER = '20261206_1846';",
    "var STATUS_VER = '20261206_1956';")

# ── 히어로 칩 · 방 목록 · 리그 탭 ──────────────────────────────
rep('<span class="chip p"><i></i>리그 2위 · 7,279 XP</span>',
    '<span class="chip p"><i></i>리그 2위 · 50 XP</span>')
rep('<span class="desc">812일 연속 · 리그 2위 7,279 XP (-1,202)</span>',
    '<span class="desc">812일 연속 · 리그 2위 50 XP (-394)</span>')
rep('<span class="t">🦉 듀오링고 2위 · -1,202 추격 중</span>',
    '<span class="t">🦉 듀오링고 2위 · -394 추격 중</span>')

# ── 보석 ────────────────────────────────────────────────────
rep('<span class="chip g"><i></i>보석 18,227</span>',
    '<span class="chip g"><i></i>보석 18,367</span>')

# ── 리더보드 ──────────────────────────────────────────────────
rep('<div class="nm">jaclin vats</div>',
    '<div class="nm">Keith G10</div>')
rep('<div class="xp">8,481<small>XP</small></div>',
    '<div class="xp">444<small>XP</small></div>')
rep('<div class="xp">7,279<small>-1,202</small></div>',
    '<div class="xp">50<small>-394</small></div>')
rep('<div class="bar"><i style="width:86%"></i></div>',
    '<div class="bar"><i style="width:11%"></i></div>')
rep('<div class="nm">onur</div>',
    '<div class="nm">Harshal · Syffancipa · gerardo</div>')
rep('<div class="xp">5,833<small>-1,446</small></div>',
    '<div class="xp">50<small>-394</small></div>')

rep('<div class="tm" style="font-size:12px">2위 · 1위 -1,202 추격</div>',
    '<div class="tm" style="font-size:12px">2위 · 1위 -394 추격</div>')

# ── 리더보드 노트 ─────────────────────────────────────────────
old_note_start = '<p class="note">18:25 마감 전 집중 회차 후(18:46 리더보드) 기준'
idx = html.find(old_note_start)
if idx < 0:
    raise SystemExit("[MISS] 리더보드 노트를 찾지 못했습니다")
end = html.find('</p>', idx)
html = html[:idx] + ('<p class="note">19:35 회차 후(19:56 리더보드) 기준 <b>새 주간 다이아몬드 리그 2위 50 XP</b> · 1위 Keith G10(444)와 <b>-394점</b> 차(3위 Harshal 50 · 4위 Syffancipa 50 · 5위 gerardo 50 · 6위 thuhoa 30 · 7위 Levy Rosman 28 · 8위 Надя 28 · 9위 Khao Zeus 20 · 10위 Batuhan 20)예요. 새 주간은 <b>12-06 19:00 개시 · 12-13 일요일 19:00 마감</b>이고, 지난주 다이아몬드 리그는 마감 직전 확인값 <b>2위 7,279 XP</b>(1위 jaclin vats 8,481 · -1,202)로 끝났어요 — 19:00 넘어 접속했을 때 마감 보상 팝업은 뜨지 않았고 리더보드가 새 주간 0 XP로 초기화돼 있었어요. 다실 님의 <b>“점프미션도해”·“7시이후도 1위유지해줘”</b> 지시로 19:35 회차에 <b>유닛 142 「교통사고의 원인에 대해 토론하기」 점프 테스트를 통과(+50 XP)</b>해 유닛 142를 잠금 해제했고, 그대로 <b>50 XP · 2위</b>로 새 주간 첫 점수를 냈어요(접속 직후엔 우리가 유일하게 점수가 있어 1위였고, 그사이 Keith G10이 444 XP를 쌓아 2위로 내려앉았어요). 문항은 시트벨트·낙석·사고·파손 어휘 4지선다와 「タクシーのシートベルト」·「落石注意の看板が立っていました」·「友達が公園で走っていて倒れました」·「車の壊れ方がかなり酷いです」 같은 작문·번역이었어요. 점프 테스트는 하트를 쓰지 않아 <b>하트 5/5</b> 그대로, 스트릭 <b>812일</b>, 보석 <b>18,367</b>이에요. 체스 PvP·힌트·보석 100개 레전드 도전은 쓰지 않았고 Super 팝업은 “아니요, 괜찮아요”로 닫았어요. 시간 제한대로 19:50 이후 새 테스트를 시작하지 않고 <b>19:58 browser_close</b>로 20:00 회차와 겹치지 않게 정리했어요. 다음 점프 링크는 <b>유닛 143·144</b>가 열려 있어요.</p>') + html[end + 4:]

# ── 오늘의 루틴 ──────────────────────────────────────────────
rep('<div class="nm">18:25 마감 전 집중 회차는 일본어 점프 테스트 5회 통과(+250 XP, 유닛 137~141 잠금 해제) · 19:00 새 주간 리그부터 🇯🇵 일본어 이어서 · 체스 /practice·PvP는 다음 회차 · 힌트 금지 유지</div>',
    '<div class="nm">19:35 새 주간 첫 회차는 일본어 유닛 142 점프 테스트 1회 통과(+50 XP) · 다음은 유닛 143·144 점프 · 체스 /practice·PvP는 다음 회차 · 힌트 금지 유지</div>')

old_routine_start = '<p class="note">18:25~18:50 <b>마감 전 집중 회차</b>는'
idx2 = html.find(old_routine_start)
if idx2 < 0:
    raise SystemExit("[MISS] 루틴 노트를 찾지 못했습니다")
end2 = html.find('</p>', idx2)
html = html[:idx2] + ('<p class="note">19:35~19:58 <b>새 주간 첫 회차</b>는 <b>🇯🇵 일본어</b> 유닛 142 「교통사고의 원인에 대해 토론하기」 점프 테스트를 통과해 <b>+50 XP</b>(완료 화면 “이 레슨에서 50 XP를 획득했습니다”·“유닛 142을(를) 잠금 해제했습니다!” 확인)를 냈어요. 문항은 4지선다(公開·監視·ぶつけます·縮小します·事故·内容·看板 등)와 어순 조립(「タクシーのシートベルト」·「안전벨트의 중요성」·「落石注意の看板が立っていました」·「비 오는 날에는 특히 조심해야 합니다」), 작문(「友達が公園で走っていて倒れました」·「登山道では落石に注意してください」·「狭い所で肘を何度もぶつけたことがあります」·「車の壊れ方がかなり酷いです」·「ガラスのドアがよく見えなくて頭をぶつけたことがあります」·「強い風が吹くと木が倒れます」)이었고 모두 정답 처리됐어요. 점프 테스트는 하트를 쓰지 않아 <b>하트 5/5</b>·보석 18,367 유지, 스트릭 812일이에요. 19:50 이후 새 테스트를 시작하지 않고 <b>19:58 browser_close</b>로 마무리했고, 체스 PvP·힌트·레전드 도전 금지 규칙은 그대로예요.</p>') + html[end2 + 4:]

# ── 푸터 ────────────────────────────────────────────────────
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 18,227개 · 12-06 18:46 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 18,367개 · 12-06 19:56 기준</p>')

# ── 셋톡 요약 · 올빼미 대사 ───────────────────────────────────
rep('<li><b>@꿍이</b> — 듀오링고 <b>812일 · 7,279 XP</b> 2위(1위 jaclin vats 8,481, -1,202) · 일본어 점프 테스트 5회 통과(+250 XP, 유닛 137~141 잠금 해제) · 하트 5/5 · 18:25 마감 전 집중 회차·오피스 반영</li>',
    '<li><b>@꿍이</b> — 듀오링고 <b>812일 · 새 주간 50 XP</b> 2위(1위 Keith G10 444, -394) · 유닛 142 점프 테스트 통과(+50 XP) · 하트 5/5 · 19:35 새 주간 첫 회차·오피스 반영</li>')

rep("'리그 2위 7,279 XP · 1위와 -1,202 차!',",
    "'리그 2위 50 XP · 1위와 -394 차!',")
rep("['owl', '812일 연속 스트릭! 리그는 7,279 XP로 2위, 1위와 -1,202점 차예요 🥈', 42],",
    "['owl', '812일 연속 스트릭! 새 주간 리그는 50 XP로 2위, 1위와 -394점 차예요 🥈', 42],")
rep("'🦉 듀오링고 2위 · -1,202 추격 중',",
    "'🦉 듀오링고 2위 · -394 추격 중',")

for old, new, count in edits:
    found = html.count(old)
    if found != count:
        raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:70]))
    html = html.replace(old, new, count)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)

print("OK: %d edits applied" % len(edits))
