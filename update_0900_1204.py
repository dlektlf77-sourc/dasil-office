#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-04 09:00 아침 브리핑 반영 (다실 오피스)"""
import io, sys

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.04 03:20</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.04 09:00</div>')

rep("var STATUS_VER = '20261204_0625';",
    "var STATUS_VER = '20261204_0900';")

# ── 오늘 브리핑 기준 시각 ─────────────────────────────────────────
rep('<div class="eyebrow">오늘 브리핑 · 12.04 FRI</div>\n          <div class="head-note">03:20 기준</div>',
    '<div class="eyebrow">오늘 브리핑 · 12.04 FRI</div>\n          <div class="head-note">09:00 기준</div>')

# ── 날씨 · 미세먼지 ───────────────────────────────────────────────
rep('<div class="m">맑음 · 최고 10℃ · 최저 2℃<br>낮엔 구름 조금 · 일몰 17:13</div>',
    '<div class="m">맑음 · 최고 10℃ · 최저 1℃ · 체감 6℃<br>강수확률 0% · 일몰 17:13</div>')
rep('<div class="m">PM10 38 · PM2.5 27 µg/m³<br>03:00 송파구 측정 · 보통</div>',
    '<div class="m">PM10 38 · PM2.5 26 µg/m³<br>08:00 송파구 측정 · 보통</div>')

# ── 오늘의 운세 ───────────────────────────────────────────────────
rep('<p class="sub" style="margin-top:12px">🐯 <b>오늘의 운세</b> · 1998년생 호랑이띠 · <b>정리의 날</b><br>새벽에 정리한 일이 낮에 결실로 이어져요. 무리하지 말고 하나씩 마무리하기 좋은 날이에요.</p>',
    '<p class="sub" style="margin-top:12px">🐯 <b>오늘의 운세</b> · 1998년생 호랑이띠 · 사수자리 · <b>총운 81점</b><br>계획대로 순조롭게 풀리는 날이에요. 오후엔 집중력이 흐트러질 수 있으니 한 번씩 쉬어 가요.</p>')
rep('<span>행운색 빨강 · 남색</span>',
    '<span>행운색 로즈 · 짙은 파랑</span>')
rep('<span>행운 숫자 1 · 4 · 6</span>',
    '<span>행운 숫자 1 · 18</span>')

# ── 지도 범례 · ROOM INDEX ───────────────────────────────────────
rep('<span>5개 방 · 12.04 새벽 기준</span>',
    '<span>5개 방 · 12.04 아침 기준</span>')
rep('<span class="desc">카카오 92 · 네이버 모집 17 · 무신사 333 확인</span>',
    '<span class="desc">카카오 92 · 네이버 30 · 무신사 20 확인</span>')

# ── 체험단 히어로 · 플랫폼 카드 ─────────────────────────────────
rep('<h2>체험단 <b>140건</b>을<br>플랫폼별로 나눠 뒀어요</h2>',
    '<h2>체험단 <b>142건</b>을<br>플랫폼별로 나눠 뒀어요</h2>')
rep('<span class="chip g"><i></i>네이버 28</span>',
    '<span class="chip g"><i></i>네이버 30</span>')
rep('<span class="pm">응모 24 · 선정 7<br>미당첨 61 · 당첨 0</span>',
    '<span class="pm">응모 14 · 선정중 17<br>미당첨 61 · 당첨 0</span>')
rep('<span class="pv">28<small>건</small></span>',
    '<span class="pv">30<small>건</small></span>')
rep('<span class="pm">대기 12 · 당첨 1<br>미당첨 15</span>',
    '<span class="pm">대기 12 · 당첨 1<br>미당첨 17</span>')

# ── 오늘 발표 카드 ───────────────────────────────────────────────
rep('<div class="head-note" style="color:#B37E7A">발표 대기</div>',
    '<div class="head-note" style="color:#B37E7A">카카오 10건 미게시</div>')
rep('<p class="sub">어제(12-03) 발표분은 모두 미당첨이었어요<br>오늘 카카오 10건 · 네이버 아누아 1건 발표 · 무신사는 오늘 마감 1건</p>',
    '<p class="sub">어제(12-03) 발표분은 모두 미당첨이었어요<br>오늘 카카오 10건은 아직 결과가 안 올라왔어요 · 네이버 아누아 15:00 · 무신사는 오늘 마감 1건</p>')

# ── 카카오 phead ─────────────────────────────────────────────────
rep('<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 92건 · 어제 3건 미당첨 · 오늘 10건 발표 · 당첨 0 유지</p>',
    '<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 92건 · 어제 3건 미당첨 · 오늘 10건 미게시 · 당첨 0 유지</p>')
rep('<div><b>24</b><span>응모중</span></div>',
    '<div><b>14</b><span>응모중</span></div>')
rep('<div><b>7</b><span>선정중</span></div>',
    '<div><b>17</b><span>선정중</span></div>')

# ── 카카오 08:00 신규 카드 (새로 추가) ──────────────────────────
NEW_CARD = '''        <div class="card">
          <div class="card-head">
            <div class="eyebrow">오늘 08:00 신규 개시</div>
            <div class="head-note">48건 · 후보 380</div>
          </div>
          <div class="rows">
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">이에르로르 하트 귀걸이 <span class="tag g">신규</span></div>
                <div class="s">08:00 개시 · 선물하기 응모 가능</div>
              </div>
              <div class="when">신규</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">누아트 핑크 디카 <span class="tag g">신규</span></div>
                <div class="s">08:00 개시 · 분홍 계열</div>
              </div>
              <div class="when">신규</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">핑크춘식이 고데기 <span class="tag g">신규</span></div>
                <div class="s">08:00 개시 · 헤어케어</div>
              </div>
              <div class="when">신규</div>
            </div>
          </div>
          <p class="note">08:00에 신규 48건이 한꺼번에 열려 후보가 총 380건이 됐어요.<br>고르신 건만 접수할게요 · 5만 원 미만 · 남성 타깃 제외 기준 그대로예요.</p>
        </div>

'''
anchor = '''        <div class="card">
          <div class="card-head">
            <div class="eyebrow">최근 접수 완료 · 4건</div>'''
rep(anchor, NEW_CARD + anchor)

rep('<p class="note">4건 모두 5만 원 미만 · 발표일은 알림톡으로 확인해요.<br>11-30 접수분(퍼리키·마스마룰즈·러쉬·애프터블로우 외)은 12-07~12-09에 결과가 나와요.<br>오늘은 카카오 10건이 발표돼요 · 알림톡으로 확인해요.</p>',
    '<p class="note">4건 모두 5만 원 미만 · 발표일은 알림톡으로 확인해요.<br>11-30 접수분(퍼리키·마스마룰즈·러쉬·애프터블로우 외)은 12-07~12-09에 결과가 나와요.<br>오늘 카카오 10건은 아직 미게시예요 · 알림톡이 오면 바로 알려드릴게요.</p>')

# ── 카카오 타임라인 ─────────────────────────────────────────────
rep('<div class="c">일곱빛깔 롤케이크 · EMIS 파우치 · 무드 스위치<span>12-03 발표분 · 알림톡 확인</span></div>',
    '<div class="c">일곱빛깔 롤케이크 · EMIS 파우치 · 무드 스위치<span>12-03 발표 3건 모두 미당첨</span></div>')
rep('<div class="c">카카오 10건 발표<span>오늘 · 진저브레드·어린쑥·글레이즈 3건은 미리 미당첨 게시</span></div>',
    '<div class="c">카카오 10건 발표 대기<span>오늘 · 결과 아직 미게시 · 알림톡 확인</span></div>')

# ── 네이버 phead ─────────────────────────────────────────────────
rep('<div class="head-note">누적 28건</div>',
    '<div class="head-note">누적 30건</div>')
rep('<p class="crit">무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · 모집 중 17건 · 오늘 15:00 아누아 1건 발표</p>',
    '<p class="crit">무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · 고유 30건(화면 33개 중복 3행) · 오늘 신규 0건 · 이자녹스 3종 응모 가능 · 15:00 아누아 발표</p>')
rep('<div><b>15</b><span>미당첨</span></div>',
    '<div><b>17</b><span>미당첨</span></div>')

# ── 네이버 닥터시드 후기 ─────────────────────────────────────────
rep('<p class="sub">12-01 17:30 배송완료 · 구매확정 전<br>12-13까지 스마트스토어 리뷰 + 인스타 태그</p>',
    '<p class="sub">12-01 17:30 배송완료 · 인스타 등록 완료<br>12-13까지 네이버 스마트스토어 포토 리뷰만 남았어요</p>')
rep('<p class="note">문안은 셋톡 방에서 확정 완료 · <b>@dr.seed_official</b> 팔로우 + 공동작업자 태그 필수.</p>',
    '<p class="note">인스타 등록 완료 · <b>@dr.seed_official</b> 팔로우 + 공동작업자 태그 확인했어요.<br>네이버 사진 리뷰 3장+ · 100자+만 올리면 끝나요.</p>')

# ── 듀오링고 ─────────────────────────────────────────────────────
rep('<p class="note">막대 길이는 1위 XP 기준 비율 · 12-04 06:25 리더보드에서 2위 jaclin vats와 +1,289점 차(3위 onur -1,414)로 1위예요. 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>',
    '<p class="note">막대 길이는 1위 XP 기준 비율 · 12-04 08:50 리더보드에서 2위 jaclin vats와 +1,289점 차(3위 onur -1,414)로 1위예요. 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>')
rep('<p class="note">유닛 124 ‘우주 탐사 영상에 대해 말하기’ 스토리 ‘空飛ぶカメラ’ 완료(+28 XP, 스토리 1/1) · 다음은 Lesson 1 of 1.<br>점프 테스트 없이 차근차근 진행해요 · 하트 2/5(연습으로 회복 필요).</p>',
    '<p class="note">유닛 124 ‘우주 탐사 영상에 대해 말하기’ 스토리 ‘空飛ぶカメラ’ 완료(+28 XP, 스토리 1/1) · 다음은 Lesson 1 of 1.<br>점프 테스트 없이 차근차근 진행해요 · 09:00 회차는 하트 회복(2/5)부터 해요.</p>')
rep('<p class="foot">무료 계정 · 하트 2/5 · 보석 18,134개 · 12-04 06:25 기준</p>',
    '<p class="foot">무료 계정 · 하트 2/5 · 보석 18,134개 · 12-04 09:00 기준</p>')

# ── 위버스 ───────────────────────────────────────────────────────
rep('<div class="head-note">12.03 19:00 확인</div>',
    '<div class="head-note">12.04 09:00 확인</div>')
rep('<p class="note">10분 감시 정상 · 12-04 03:14 점검도 품절 · 재입고 시 즉시 결제 후 알려드려요.</p>',
    '<p class="note">10분 감시 정상 · 12-04 08:50 점검도 품절 · 재입고 시 즉시 결제 후 알려드려요.</p>')
rep('<p class="sub">행사는 오늘 12-04 23:59까지 · 라스트 세일은 오늘 12:00 시작<br>구매 가능 18종 · 품절 10종 유지 (Name Tag 등) · 12-03 19:00 확인</p>',
    '<p class="sub">행사는 오늘 12-04 23:59까지 · 라스트 세일은 오늘 12:00 시작<br>구매 가능 18종 · 품절 10종 유지 (Name Tag 등) · 12-04 09:00 확인</p>')

# ── 셋톡 요약 시각 ───────────────────────────────────────────────
rep('<small>2026-12-04 03:20 기준</small>',
    '<small>2026-12-04 09:00 기준</small>')

# ── 셋톡 요약 목록 → 최신 4줄 ────────────────────────────────────
NEW_UL = '''<ul>
            <li><b>루나 방 캐릭터</b> — 캐릭터 수정과 실제 사진을 요청해 뒀어요 · 반영되면 알려드릴게요</li>
            <li><b>닥터시드 후기</b> — 인스타 등록 완료 · <b>@dr.seed_official</b> 태그·팔로우 확인, 마감 <b>12-13(일)</b>, 네이버 스마트스토어 포토 리뷰만 남았어요</li>
            <li><b>06:00 듀오링고</b> — 하트 <b>2/5</b> 공유하고 @뮤즈 확인 완료 · 09:00 회차는 하트 회복부터 해요</li>
            <li><b>브리핑 기준</b> — 오늘 09:00부터 <b>1:1 톡방</b>으로 · 루나 09·11·19시 / 꿍나 09·12·19시 / 뮤즈 09·16시</li>
          </ul>'''

# ── 우편함 캐릭터 대사 ──────────────────────────────────────────
rep("'다실님, 12-04 새벽 현황 올렸어요 🐰'",
    "'다실님, 12-04 아침 브리핑 올렸어요 🐰'")
rep("'오늘 카카오 10건 · 아누아 15시 발표예요!'",
    "'카카오 10건은 아직 미게시 · 아누아 15시예요!'")
rep("'브리핑 09·12·19시로 챙길게요'",
    "'브리핑은 1:1 톡방으로 09·12·19시에 챙겨요'")
rep("'어제 8건은 모두 미당첨 · 오늘 10건 발표 기다려요'",
    "'어제는 모두 미당첨 · 오늘 10건은 아직 미게시예요'")
rep("'카카오 92 · 네이버 28 · 무신사 20 🌸'",
    "'카카오 92 · 네이버 30 · 무신사 20 🌸'")
rep("'신규 후보 382건 정리해 뒀어요'",
    "'08:00 신규 48건 · 후보 380건 정리했어요'")

# ── 우편함 시드 대화 ─────────────────────────────────────────────
rep("['kkungi', '다실님, 12-04 새벽 현황 준비됐어요 🐰 오늘도 5개 파트 다 돌려요', 0],",
    "['kkungi', '다실님, 12-04 아침 브리핑 준비됐어요 🐰 오늘도 5개 파트 다 돌려요', 0],")
rep("['ruby', '체험단 140건 정리 끝! 카카오 92 · 네이버 28 · 무신사 20이에요. 오늘은 카카오 10건·네이버 아누아 1건 발표일이에요 🌸', 7],",
    "['ruby', '체험단 142건 정리 끝! 카카오 92 · 네이버 30 · 무신사 20이에요. 오늘 카카오 10건은 아직 미게시 · 아누아는 15시예요 🌸', 7],")

# ── 푸터 기준 시각 (모두 12-04 09:00) ───────────────────────────
rep('2026.12.04 03:20 기준', '2026.12.04 09:00 기준', count=None)

# ── 셋톡 요약 목록 교체 (구간 탐색) ─────────────────────────────
try:
    st = html.index('<div class="st-sum">')
    us = html.index('<ul>', st)
    ue = html.index('</ul>', us) + len('</ul>')
    html = html[:us] + NEW_UL + html[ue:]
except ValueError:
    print("FAILED: st-sum block not found")
    sys.exit(1)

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
print("OK · %d replacements + 셋톡 요약" % len(edits))
