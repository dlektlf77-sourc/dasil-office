#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-02 19:00 저녁 현황 브리핑 반영 (다실 오피스)"""
import io, sys

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.02 09:00</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.02 19:00</div>')

rep("var STATUS_VER = '20261202_0900';",
    "var STATUS_VER = '20261202_1900';")

# ── 오피스 히어로 칩 ──────────────────────────────────────────────
rep('<span class="chip p"><i></i>리그 1위 · 3,631 XP</span>',
    '<span class="chip p"><i></i>리그 1위 · 3,996 XP</span>')
rep('<span class="chip a"><i></i>오늘 카카오 8건 발표</span>',
    '<span class="chip a"><i></i>오늘 카카오 8건 전부 미당첨</span>')

# ── 오늘 브리핑 head-note ─────────────────────────────────────────
rep('<div class="eyebrow">오늘 브리핑 · 12.02 WED</div>\n          <div class="head-note">09:00 기준</div>',
    '<div class="eyebrow">오늘 브리핑 · 12.02 WED</div>\n          <div class="head-note">19:00 기준</div>')

# ── 날씨 · 미세먼지 ───────────────────────────────────────────────
rep('<div class="v">4<small>℃</small></div>',
    '<div class="v">11<small>℃</small></div>')
rep('<div class="m">구름 많음 · 최고 14℃ · 최저 2℃<br>밤 늦게 약한 비 가능성 있어요</div>',
    '<div class="m">대체로 흐림 · 일몰 17:13<br>내일 새벽~오전 비 예보</div>')
rep('<div class="v">좋음</div>',
    '<div class="v">보통</div>')
rep('<div class="m">PM10 24 · PM2.5 10 µg/m³<br>09:00 송파구 측정 · 환기 좋아요</div>',
    '<div class="m">PM10 52 · PM2.5 25 µg/m³<br>18:00 송파구 측정 · 보통</div>')

# ── 지도 범례 · ROOM INDEX ───────────────────────────────────────
rep('<span>5개 방 · 12.02 아침 기준</span>',
    '<span>5개 방 · 12.02 저녁 기준</span>')
rep('<span class="desc">808일 연속 · 리그 1위 3,631 XP (+1,324)</span>',
    '<span class="desc">808일 연속 · 리그 1위 3,996 XP (+1,320)</span>')
rep('<span class="desc">2026-062**** 처리중 · 답변 대기</span>',
    '<span class="desc">2026-062**** 처리중 · 소비자원 재확인 중</span>')

# ── 체험단 플랫폼 카드 집계 ──────────────────────────────────────
rep('<span class="pm">응모 26 · 선정 19<br>미당첨 47 · 당첨 0</span>',
    '<span class="pm">응모 26 · 선정 8<br>미당첨 58 · 당첨 0</span>')
rep('<span class="pm">대기 15 · 당첨 1<br>미당첨 12</span>',
    '<span class="pm">대기 12 · 당첨 1<br>미당첨 15</span>')

# ── 오늘 발표 결과 카드 ───────────────────────────────────────────
rep('<div class="head-note" style="color:#B37E7A">08:50 선정중</div>',
    '<div class="head-note" style="color:#B37E7A">전부 미당첨</div>')
rep('<p class="sub">메디힐 · 얼라인랩 2종 · 동구밭<br>8건 모두 ‘당첨자 선정중’ · 낮 12시에 다시 확인해요</p>',
    '<p class="sub">메디힐 · 얼라인랩 2종 · 동구밭<br>8건 모두 미당첨 확정 · 12-04 예정 3건도 미리 미당첨</p>')
rep('<span>어제 4건은 미당첨 확정</span>',
    '<span>내일 12-03 3건 발표</span>')

# ── 카카오 phead ─────────────────────────────────────────────────
rep('<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>오늘 92건 · 신규 후보 382건(49,990원 미만) · 발표 8건은 낮 12시 재확인</p>',
    '<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>오늘 92건 · 12시 이후 신규 0건 · 발표 8건 전부 미당첨 · 내일 3건</p>')
rep('<div><b>19</b><span>선정중</span></div>',
    '<div><b>8</b><span>선정중</span></div>')
rep('<div><b>47</b><span>미당첨</span></div>',
    '<div><b>58</b><span>미당첨</span></div>')

# ── 카카오 접수 완료 카드 · 코토나 결과 ──────────────────────────
rep('<div class="s">12-01 접수 · 오늘 12-02 발표 · 08:50 선정중</div>',
    '<div class="s">12-01 접수 · 오늘 12-02 발표 · 미당첨</div>')
rep('<p class="note">4건 모두 5만 원 미만 · 발표일은 알림톡으로 확인해요.<br>11-30 접수분(퍼리키·마스마룰즈·러쉬·애프터블로우 외)은 12-07~12-09에 결과가 나와요.</p>',
    '<p class="note">4건 모두 5만 원 미만 · 발표일은 알림톡으로 확인해요.<br>11-30 접수분(퍼리키·마스마룰즈·러쉬·애프터블로우 외)은 12-07~12-09에 결과가 나와요.<br>내일은 일곱빛깔 롤케이크 · EMIS 파우치 · 무드 스위치 3건이 발표돼요.</p>')

# ── 카카오 다가오는 발표 타임라인 ────────────────────────────────
old_kakao_tl = """            <div class="tl-item on">
              <div class="d">12-02</div><div class="line"></div>
              <div class="c">코토나 · 에이쁘 · 이에르로르 외 8건 선정중<span>08:50 기준 ‘당첨자 선정중’ · 낮 12시 재확인 · 알림톡 확인</span></div>
            </div>"""
new_kakao_tl = """            <div class="tl-item on">
              <div class="d">12-02</div><div class="line"></div>
              <div class="c">코토나 · 에이쁘 · 이에르로르 외 8건 미당첨<span>오늘 발표 8건 전부 미당첨 · 당첨 0 유지</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-03</div><div class="line"></div>
              <div class="c">일곱빛깔 롤케이크 · EMIS 파우치 · 무드 스위치<span>3건 · 내일 발표 · 알림톡 확인</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-04</div><div class="line"></div>
              <div class="c">진저브레드 립 마스크 · 어린쑥 팩폼 · 글레이즈 립세럼<span>3건 · 예정보다 먼저 미당첨으로 게시됐어요</span></div>
            </div>"""
rep(old_kakao_tl, new_kakao_tl)

# ── 네이버 phead ─────────────────────────────────────────────────
rep('<p class="crit">무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · 09:00 기준 28건 · 오늘 발표 2건(닥터올가 10:00 · 닥터펩티 11:00)</p>',
    '<p class="crit">무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · 19:00 기준 28건 · 오늘 발표 3건 미당첨 · 내일 후르디아 09:00 · 닥터시드 18:00</p>')
rep('<div><b>15</b><span>발표 대기</span></div>',
    '<div><b>12</b><span>발표 대기</span></div>')
rep('<div><b>12</b><span>미당첨</span></div>',
    '<div><b>15</b><span>미당첨</span></div>')

# ── 네이버 후기 마감 카드 (구매확정 전) ──────────────────────────
rep('<p class="sub">12-01 17:30 배송완료 · 방이동 집 도착<br>12-05까지 스마트스토어 리뷰 + 인스타 <span class="mono">@d********</span></p>',
    '<p class="sub">12-01 17:30 배송완료 · 구매확정 전<br>12-05까지 스마트스토어 리뷰 + 인스타 <span class="mono">@d********</span></p>')

# ── 네이버 타임라인 ──────────────────────────────────────────────
rep('<div class="c">닥터올가 · 닥터펩티 2건<span>오늘 · 10:00 베리어 플루이드 · 11:00 펩티드 세럼</span></div>',
    '<div class="c">닥터올가 · 닥터펩티 2건 미당첨<span>오늘 발표 3건 모두 미당첨 확정</span></div>')
rep('<div class="c">후르디아 · 닥터시드 2건 · 이자녹스 오픈<span>09:00 레티날 마스크 · 18:00 샴푸 · 이자녹스는 00:00 오픈</span></div>',
    '<div class="c">후르디아 · 닥터시드 · 이자녹스 오픈<span>09:00 레티날 마스크 · 18:00 샴푸(별도 응모) · 이자녹스는 00:00 오픈</span></div>')

# ── 무신사 note ──────────────────────────────────────────────────
rep('<p class="note">아래 건수는 마지막으로 확인된 11-25 기준 · 기록 확인분 20건이에요.<br>12-02 09:00도 웹이 막혀 신규 목록은 @루나 수집분을 @꿍나가 정리해 전달해요.</p>',
    '<p class="note">아래 건수는 마지막으로 확인된 11-25 기준 · 기록 확인분 20건이에요.<br>12-02 19:00도 웹이 막혀 신규 목록은 @루나 수집분을 @꿍나가 정리해 전달해요.</p>')

# ── 듀오링고 ─────────────────────────────────────────────────────
rep('<span class="chip p"><i></i>하트 3/5</span>',
    '<span class="chip p"><i></i>하트 4/5</span>')
rep('<div class="xp">3,631<small>XP</small></div>',
    '<div class="xp">3,996<small>XP</small></div>')
rep("""              <div class="nm">Pieter Bakarbessy</div>
              <div class="bar"><i style="width:64%"></i></div>
            </div>
            <div class="xp">2,307<small>-1,324</small></div>""",
    """              <div class="nm">jaclin vats</div>
              <div class="bar"><i style="width:67%"></i></div>
            </div>
            <div class="xp">2,676<small>-1,320</small></div>""")
rep("""              <div class="nm">jaclin vats</div>
              <div class="bar"><i style="width:59%"></i></div>
            </div>
            <div class="xp">2,146<small>-1,485</small></div>""",
    """              <div class="nm">Pieter Bakarbessy</div>
              <div class="bar"><i style="width:63%"></i></div>
            </div>
            <div class="xp">2,527<small>-1,469</small></div>""")
rep('<p class="note">막대 길이는 1위 XP 기준 비율 · 12-02 09:00 리더보드에서 2위 Pieter Bakarbessy와 +1,324점 차로 1위예요. 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>',
    '<p class="note">막대 길이는 1위 XP 기준 비율 · 12-02 19:00 리더보드에서 2위 jaclin vats와 +1,320점 차로 1위예요. 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>')
rep('<div class="nm">섹션 8 · 유닛 93 통과 · 다음 94</div>',
    '<div class="nm">섹션 8 · 유닛 100 통과 · 다음 101</div>')
rep('<p class="note">유닛 93 통과 · 다음은 유닛 94예요 · 점프 테스트는 +50 XP에 하트를 쓰지 않아요.<br>하트가 3/5라 두 번 틀리면 학습이 막혀요 · /practice로 미리 채워 두면 좋아요.</p>',
    '<p class="note">유닛 100 통과 · 다음은 유닛 101이에요 · 점프 테스트는 +50 XP에 하트를 쓰지 않아요.<br>하트가 4/5라 세 번 틀리면 학습이 막혀요 · /practice로 미리 채워 두면 좋아요.</p>')
rep('<p class="foot">무료 계정 · 하트 3/5 · 보석 18,103개 · 12-02 09:00 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 18,103개 · 12-02 19:00 기준</p>')

# ── 위버스 ───────────────────────────────────────────────────────
rep('<div class="head-note">12.02 09:00</div>',
    '<div class="head-note">12.02 19:00</div>')
rep('<p class="note">10분 감시 정상(실패 0회) · 12-02 09:00 점검도 품절 · 재입고 시 즉시 결제 후 알려드려요.</p>',
    '<p class="note">10분 감시 정상(실패 0회) · 12-02 19:00 점검도 품절 · 재입고 시 즉시 결제 후 알려드려요.</p>')
rep('<div class="head-note" style="color:#B37E7A">오늘 15:00 시작</div>',
    '<div class="head-note" style="color:#B37E7A">오늘 타임세일 종료</div>')
rep('<p class="sub">오늘 12-02 15:00~16:00 타임세일 · 내일 12-03도 15:00~16:00 · 라스트 세일 12-04 12:00<br>타임세일가 T-Shirt(Navy) 29,400 · Bag 27,300 · Postcard Set 12,600</p>',
    '<p class="sub">오늘 15:00~16:00 타임세일 끝 · 재고 변동 없음 · 내일 12-03 15:00~16:00 · 라스트 세일 12-04 12:00<br>타임세일가 T-Shirt(Navy) 29,400 · Bag 27,300 · Postcard Set 12,600</p>')

# ── 1372 · 한국소비자원 ─────────────────────────────────────────
rep('<div class="head-note">12-02 08:03 점검 · 변동 없음</div>',
    '<div class="head-note">12-02 08·16시 점검 · 변동 없음</div>')
rep('<div class="c">08:03 점검 · ‘보기’ 상태<span>변동 없음 · 담당자 중재 결과 계속 대기</span></div>',
    '<div class="c">08·16시 점검 · ‘보기’ 상태<span>변동 없음 · 담당자 중재 결과 계속 대기</span></div>')

old_1372_card = """      <div class="card">
        <div class="card-head">
          <div class="eyebrow">점검 일정</div>
          <div class="head-note">12-01부터 @뮤즈</div>
        </div>"""
new_1372_card = """      <div class="card hl">
        <div class="card-head" style="margin-bottom:8px">
          <div class="eyebrow" style="color:#B37E7A">한국소비자원 피해구제</div>
          <div class="head-note" style="color:#B37E7A">1시간마다 재확인</div>
        </div>
        <p class="big">1372와 별도로 직접 신청이 필요해요</p>
        <p class="sub">1372 상담은 중재 결과를 기다리는 중이고, 한국소비자원 피해구제는 별도 접수라 상담이력까지 함께 봐야 해요.<br>1시간마다 상담이력과 접수 상태를 다시 확인하고 새 답변이 오면 알려드려요.</p>
      </div>

      <div class="card">
        <div class="card-head">
          <div class="eyebrow">점검 일정</div>
          <div class="head-note">12-01부터 @뮤즈</div>
        </div>"""
rep(old_1372_card, new_1372_card)

# ── 셋톡 요약 ────────────────────────────────────────────────────
rep('<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-02 09:00 기준</small></div>',
    '<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-02 19:00 기준</small></div>')
rep('<li><b>12-02 새벽 기준 재정리</b>',
    '<li><b>12-02 저녁 기준 정비</b> — 체험단 가방류 가격 기준을 <b>판매가 49,900원 미만 포함(초과만 제외)</b>로 통일하고, 파트별 브리핑 기준을 다시 정리했어요</li>\n            <li><b>12-02 새벽 기준 재정리</b>')

# ── 우편함 캐릭터 대사 · 시드 대화 · 반응 규칙 ───────────────────
rep("'다실님, 12-02 아침 브리핑 올렸어요 🐰'",
    "'다실님, 12-02 저녁 브리핑 올렸어요 🐰'")
rep("'오늘은 카카오 8건 발표예요!'",
    "'오늘 카카오 8건은 전부 미당첨이에요'")
rep("'리그 1위 3,631 XP · +1,324 차!'",
    "'리그 1위 3,996 XP · +1,320 차!'")
rep("'블프 타임세일은 오늘 15시예요!'",
    "'블프 타임세일은 내일 15시예요!'", count=None)
rep("'12-02 08:03 점검도 ‘보기’예요'",
    "'12-02 08·16시 점검도 ‘보기’예요'")
rep("['kkungi', '다실님, 12-02 아침 브리핑 준비됐어요 🐰 오늘도 5개 파트 다 돌려요', 0],",
    "['kkungi', '다실님, 12-02 저녁 브리핑 준비됐어요 🐰 오늘도 5개 파트 다 돌았어요', 0],")
rep("['ruby', '체험단 140건 정리 끝! 카카오 92 · 네이버 28 · 무신사 20이에요. 오늘 카카오 8건, 08:50엔 선정중이었어요 🌸', 7],",
    "['ruby', '체험단 140건 정리 끝! 카카오 92 · 네이버 28 · 무신사 20이에요. 오늘 카카오 8건은 전부 미당첨이에요 🌸', 7],")
rep("['owl', '808일 연속 스트릭 갱신! 리그는 3,631 XP로 1위예요 🥇', 42],",
    "['owl', '808일 연속 스트릭 갱신! 리그는 3,996 XP로 1위예요 🥇', 42],")
rep("['toomi', '키링 4종 전 옵션 품절이에요. 10분 감시 정상이고, 블프 타임세일은 오늘 15시예요 🧸', 47],",
    "['toomi', '키링 4종 전 옵션 품절이에요. 10분 감시 정상이고, 블프 타임세일은 내일 15시예요 🧸', 47],")
rep("['heart', '1372는 08:03 점검도 ‘보기’ 상태예요. 전화는 안 하고 사이트 답변만 보고 있어요 💗', 53],",
    "['heart', '1372는 08·16시 점검도 ‘보기’ 상태예요. 전화는 안 하고 사이트 답변만 보고 있어요 💗', 53],")

# ── 푸터 기준 시각 (모두 19:00) ─────────────────────────────────
rep('2026.12.02 09:00 기준', '2026.12.02 19:00 기준', count=None)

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
for probe in ["2,959", "3,631", "1,324", "09:00 기준", "12.02 09:00", "하트 3/5", "선정 19", "47</b>"]:
    print("remaining %r:" % probe, html.count(probe))
