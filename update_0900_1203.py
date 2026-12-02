#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-03 09:00 아침 브리핑 반영 (다실 오피스)"""
import io, sys

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.02 19:00</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.03 09:00</div>')

rep("var STATUS_VER = '20261202_1900';",
    "var STATUS_VER = '20261203_0900';")

# ── 오피스 히어로 칩 ──────────────────────────────────────────────
rep('<span class="chip p"><i></i>리그 1위 · 3,996 XP</span>',
    '<span class="chip p"><i></i>리그 1위 · 4,772 XP</span>')
rep('<span class="chip a"><i></i>오늘 카카오 8건 전부 미당첨</span>',
    '<span class="chip a"><i></i>오늘 카카오 3건 · 네이버 2건 발표</span>')

# ── 오늘 브리핑 head-note ─────────────────────────────────────────
rep('<div class="eyebrow">오늘 브리핑 · 12.02 WED</div>\n          <div class="head-note">19:00 기준</div>',
    '<div class="eyebrow">오늘 브리핑 · 12.03 THU</div>\n          <div class="head-note">09:00 기준</div>')

# ── 날씨 · 미세먼지 ───────────────────────────────────────────────
rep('<div class="v">11<small>℃</small></div>',
    '<div class="v">10<small>℃</small></div>')
rep('<div class="m">대체로 흐림 · 일몰 17:13<br>내일 새벽~오전 비 예보</div>',
    '<div class="m">이슬비 · 최고 12℃ · 최저 4℃<br>정오 무렵부터 맑아져요</div>')
rep('<div class="m">PM10 52 · PM2.5 25 µg/m³<br>18:00 송파구 측정 · 보통</div>',
    '<div class="m">PM10 23 · PM2.5 16 µg/m³<br>08:00 송파구 측정 · 보통</div>')

# ── 지도 범례 · ROOM INDEX ───────────────────────────────────────
rep('<span>5개 방 · 12.02 저녁 기준</span>',
    '<span>5개 방 · 12.03 아침 기준</span>')
rep('<span class="desc">808일 연속 · 리그 1위 3,996 XP (+1,320)</span>',
    '<span class="desc">809일 연속 · 리그 1위 4,772 XP (+1,586)</span>')
rep('<span class="desc">2026-062**** 처리중 · 소비자원 재확인 중</span>',
    '<span class="desc">2026-062**** 처리중 · 09:30 전화 확인 예정</span>')

# ── 체험단 플랫폼 카드 집계 ──────────────────────────────────────
rep('<span class="pm">응모 26 · 선정 8<br>미당첨 58 · 당첨 0</span>',
    '<span class="pm">응모 24 · 선정 10<br>미당첨 58 · 당첨 0</span>')

# ── 오늘 발표 결과 카드 ───────────────────────────────────────────
rep('<div class="head-note" style="color:#B37E7A">전부 미당첨</div>',
    '<div class="head-note" style="color:#B37E7A">09시 선정중</div>')
rep('<p class="sub">메디힐 · 얼라인랩 2종 · 동구밭<br>8건 모두 미당첨 확정 · 12-04 예정 3건도 미리 미당첨</p>',
    '<p class="sub">일곱빛깔 롤케이크 · EMIS 파우치 · 무드 스위치 팔레트<br>3건 모두 ‘당첨자 선정중’ · 낮 12시에 다시 확인해요</p>')
rep('<span>내일 12-03 3건 발표</span>',
    '<span>오늘 네이버 2건도 발표</span>')

# ── 카카오 phead ─────────────────────────────────────────────────
rep('<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>오늘 92건 · 12시 이후 신규 0건 · 발표 8건 전부 미당첨 · 내일 3건</p>',
    '<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>오늘 92건 · 오늘 발표 3건 선정중 · 낮 12시 신규/결과 재확인</p>')
rep('<div><b>26</b><span>응모중</span></div>',
    '<div><b>24</b><span>응모중</span></div>')
rep('<div><b>8</b><span>선정중</span></div>',
    '<div><b>10</b><span>선정중</span></div>')

# ── 네이버 phead ─────────────────────────────────────────────────
rep('<p class="crit">무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · 19:00 기준 28건 · 오늘 발표 3건 미당첨 · 내일 후르디아 09:00 · 닥터시드 18:00</p>',
    '<p class="crit">무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · 09:00 기준 28건 · 오늘 후르디아 09:00(미반영) · 닥터시드 18:00 발표</p>')

# ── 무신사 note ──────────────────────────────────────────────────
rep('<p class="note">아래 건수는 마지막으로 확인된 11-25 기준 · 기록 확인분 20건이에요.<br>12-02 19:00도 웹이 막혀 신규 목록은 @루나 수집분을 @꿍나가 정리해 전달해요.</p>',
    '<p class="note">아래 건수는 마지막으로 확인된 11-25 기준 · 기록 확인분 20건이에요.<br>무신사 신규 목록은 @꿍나가 직접 읽어 09·12·19시에 정리해 전달해요.</p>')

# ── 듀오링고 ─────────────────────────────────────────────────────
rep("'808일 스트릭 오늘도 갱신 🔥',",
    "'809일 스트릭 오늘도 갱신 🔥',")
rep("'스트릭은 808일째! 끊기지 않게 챙길게요',",
    "'스트릭은 809일째! 끊기지 않게 챙길게요',")
rep('<span class="chip p"><i></i>하트 4/5</span>',
    '<span class="chip p"><i></i>하트 5/5</span>')
rep('<span class="chip g"><i></i>보석 18,103</span>',
    '<span class="chip g"><i></i>보석 18,129</span>')
rep('<div class="xp">3,996<small>XP</small></div>',
    '<div class="xp">4,772<small>XP</small></div>')
rep("""              <div class="nm">jaclin vats</div>
              <div class="bar"><i style="width:67%"></i></div>
            </div>
            <div class="xp">2,676<small>-1,320</small></div>""",
    """              <div class="nm">jaclin vats</div>
              <div class="bar"><i style="width:67%"></i></div>
            </div>
            <div class="xp">3,186<small>-1,586</small></div>""")
rep("""              <div class="nm">Pieter Bakarbessy</div>
              <div class="bar"><i style="width:63%"></i></div>
            </div>
            <div class="xp">2,527<small>-1,469</small></div>""",
    """              <div class="nm">Pieter Bakarbessy</div>
              <div class="bar"><i style="width:56%"></i></div>
            </div>
            <div class="xp">2,654<small>-2,118</small></div>""")
rep('<p class="note">막대 길이는 1위 XP 기준 비율 · 12-02 19:00 리더보드에서 2위 jaclin vats와 +1,320점 차로 1위예요. 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>',
    '<p class="note">막대 길이는 1위 XP 기준 비율 · 12-03 06:18 리더보드에서 2위 jaclin vats와 +1,586점 차로 1위예요. 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>')
rep('<div class="nm">섹션 8 · 유닛 100 통과 · 다음 101</div>',
    '<div class="nm">섹션 8 · 유닛 114 통과 · 다음 115</div>')
rep('<p class="note">유닛 100 통과 · 다음은 유닛 101이에요 · 점프 테스트는 +50 XP에 하트를 쓰지 않아요.<br>하트가 4/5라 세 번 틀리면 학습이 막혀요 · /practice로 미리 채워 두면 좋아요.</p>',
    '<p class="note">유닛 114 통과 · 다음은 유닛 115예요 · 점프 테스트는 +50 XP에 하트를 쓰지 않아요.<br>하트가 5/5로 가득 차 있어 안정적으로 유지 중이에요.</p>')
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 18,103개 · 12-02 19:00 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 18,129개 · 12-03 06:18 기준</p>')

# ── 위버스 ───────────────────────────────────────────────────────
rep('<div class="head-note">12.02 19:00</div>',
    '<div class="head-note">12.03 08:47</div>')
rep('<p class="note">10분 감시 정상(실패 0회) · 12-02 19:00 점검도 품절 · 재입고 시 즉시 결제 후 알려드려요.</p>',
    '<p class="note">10분 감시 정상(실패 0회) · 12-03 08:47 점검도 품절 · 재입고 시 즉시 결제 후 알려드려요.</p>')
rep('<div class="head-note" style="color:#B37E7A">오늘 타임세일 종료</div>',
    '<div class="head-note" style="color:#B37E7A">오늘 15:00 타임세일</div>')
rep('<p class="sub">오늘 15:00~16:00 타임세일 끝 · 재고 변동 없음 · 내일 12-03 15:00~16:00 · 라스트 세일 12-04 12:00<br>타임세일가 T-Shirt(Navy) 29,400 · Bag 27,300 · Postcard Set 12,600</p>',
    '<p class="sub">오늘 12-03 15:00~16:00 2주차 마지막 타임세일 · 행사 12-04 23:59까지 · 라스트 세일 12-04 12:00<br>구매 가능 18종 · 품절 10종 유지 (Name Tag 등)</p>')

# ── 1372 · 한국소비자원 ─────────────────────────────────────────
rep('<div class="head-note">12-02 08·16시 점검 · 변동 없음</div>',
    '<div class="head-note">12-03 08:02 점검 · 변동 없음</div>')
rep('<div class="c">08·16시 점검 · ‘보기’ 상태<span>변동 없음 · 담당자 중재 결과 계속 대기</span></div>',
    '<div class="c">08:02 점검 · ‘보기’ 상태<span>변동 없음 · 오늘 09:30 전산이관 전화 확인 예정</span></div>')

# ── 셋톡 요약 ────────────────────────────────────────────────────
rep('<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-02 19:00 기준</small></div>',
    '<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-03 09:00 기준</small></div>')
rep('<li><b>12-02 저녁 기준 정비</b>',
    '<li><b>12-03 새벽 정비</b> — 무신사 가방류 기준을 <b>49,900원 이하 포함</b>으로 정정하고 새 멤버 제미나이가 합류했어요</li>\n            <li><b>12-02 저녁 기준 정비</b>')

# ── 우편함 캐릭터 대사 · 시드 대화 · 반응 규칙 ───────────────────
rep("'다실님, 12-02 저녁 브리핑 올렸어요 🐰'",
    "'다실님, 12-03 아침 브리핑 올렸어요 🐰'")
rep("'오늘 카카오 8건은 전부 미당첨이에요'",
    "'오늘은 카카오 3건 · 네이버 2건 발표예요!'")
rep("'리그 1위 3,996 XP · +1,320 차!'",
    "'리그 1위 4,772 XP · +1,586 차!'")
rep("'블프 타임세일은 내일 15시예요!'",
    "'블프 타임세일은 오늘 15시예요!'", count=None)
rep("'12-02 08·16시 점검도 ‘보기’예요'",
    "'09:30에 1372 전산이관 전화 확인해요'")
rep("['kkungi', '다실님, 12-02 저녁 브리핑 준비됐어요 🐰 오늘도 5개 파트 다 돌았어요', 0],",
    "['kkungi', '다실님, 12-03 아침 브리핑 준비됐어요 🐰 오늘도 5개 파트 다 돌려요', 0],")
rep("['ruby', '체험단 140건 정리 끝! 카카오 92 · 네이버 28 · 무신사 20이에요. 오늘 카카오 8건은 전부 미당첨이에요 🌸', 7],",
    "['ruby', '체험단 140건 정리 끝! 카카오 92 · 네이버 28 · 무신사 20이에요. 오늘은 카카오 3건·네이버 2건 발표일이에요 🌸', 7],")
rep("['owl', '808일 연속 스트릭 갱신! 리그는 3,996 XP로 1위예요 🥇', 42],",
    "['owl', '809일 연속 스트릭 갱신! 리그는 4,772 XP로 1위예요 🥇', 42],")
rep("['toomi', '키링 4종 전 옵션 품절이에요. 10분 감시 정상이고, 블프 타임세일은 내일 15시예요 🧸', 47],",
    "['toomi', '키링 4종 전 옵션 품절이에요. 10분 감시 정상이고, 블프 타임세일은 오늘 15시예요 🧸', 47],")
rep("['heart', '1372는 08·16시 점검도 ‘보기’ 상태예요. 전화는 안 하고 사이트 답변만 보고 있어요 💗', 53],",
    "['heart', '08:02 점검도 ‘보기’ 상태예요. 오늘 09:30에 1372 전산이관 전화 확인을 할 예정이에요 💗', 53],")

# ── 푸터 기준 시각 (모두 12-03 09:00) ───────────────────────────
rep('2026.12.02 19:00 기준', '2026.12.03 09:00 기준', count=None)

# ── 적용 ────────────────────────────────────────────────────────
fail = []
for old, new, count in edits:
    n = html.count(old)
    if count is not None and n != count:
        fail.append((old[:70], n, count))
        continue
    if n == 0:
        fail.append((old[:70], 0, count))
        continue
    html = html.replace(old, new)

if fail:
    print("FAILED:")
    for f in fail:
        print("  count=%s expected=%s :: %s" % (f[1], f[2], f[0]))
    sys.exit(1)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("OK · %d replacements" % len(edits))
