#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-06 09:00 통합 아침 브리핑 반영"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 스냅샷 · 버전 ────────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.06 08:18</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.06 09:00</div>')
rep("var STATUS_VER = '20261206_0818';",
    "var STATUS_VER = '20261206_0900';")
rep('<span>5개 방 · 12.05 09:00 기준</span>',
    '<span>5개 방 · 12.06 09:00 기준</span>')

# ── 오늘 브리핑 카드: 날씨 · 미세먼지 · 운세 ────────────────
rep('<div class="eyebrow">오늘 브리핑 · 12.05 SAT</div>',
    '<div class="eyebrow">오늘 브리핑 · 12.06 SUN</div>')
rep('''            <div class="v">6<small>℃</small></div>
            <div class="m">흐림 · 체감 5℃ · 일몰 17:13<br>최저 4℃ · 최고 10℃ · 11시부터 비(강수 90%+)</div>''',
    '''            <div class="v">10<small>℃</small></div>
            <div class="m">흐림 · 일몰 17:13<br>최저 9℃ · 최고 12℃ · 밤 21시부터 비</div>''')
rep('''            <div class="v">보통</div>
            <div class="m">PM10 34 · PM2.5 25 µg/m³<br>08:00 송파구 측정 · 보통 · 우산 챙겨요</div>''',
    '''            <div class="v">좋음</div>
            <div class="m">PM10 3 · PM2.5 1 µg/m³<br>09:00 송파구 측정 · 좋음 · 밤엔 우산 챙겨요</div>''')
rep('<p class="sub" style="margin-top:12px">🐯 <b>오늘의 운세</b> · 1998년생 호랑이띠 · 사수자리<br>계획대로 차근차근 정리하면 실속이 따르는 날이에요. 10시 빗방울부터 비 소식이니 우산 챙겨요.</p>',
    '<p class="sub" style="margin-top:12px">🐯 <b>오늘의 운세</b> · 1998년생 호랑이띠 · 사수자리<br><b>77점 · 길</b> — 책임과 집중이 따르는 날이에요. 맡은 일을 차분히 마무리하면 성과가 남아요. 비는 밤 21시부터예요.</p>')

# ── 체험단: 누적·플랫폼 수치 ────────────────────────────────
rep('<span class="desc">카카오 96 · 네이버 35 · 무신사 20 · 후보 355</span>',
    '<span class="desc">카카오 100 · 네이버 36 · 무신사 20 · 후보 355</span>')
rep('<h2>체험단 누적 <b>151건</b><br>모집중 후보 <b>355건</b></h2>',
    '<h2>체험단 누적 <b>156건</b><br>모집중 후보 <b>355건</b></h2>')
rep('<span class="chip a"><i></i>카카오 96</span>', '<span class="chip a"><i></i>카카오 100</span>')
rep('<span class="chip g"><i></i>네이버 35</span>', '<span class="chip g"><i></i>네이버 36</span>')
rep('''          <span class="pv">96<small>건</small></span>
          <span class="pm">응모 16 · 선정중 7<br>미당첨 73 · 당첨 0</span>''',
    '''          <span class="pv">100<small>건</small></span>
          <span class="pm">진행중/선정중 27<br>미당첨 73 · 당첨 0</span>''')
rep('''          <span class="pv">35<small>건</small></span>
          <span class="pm">대기 12 · 당첨 1<br>미당첨 18</span>''',
    '''          <span class="pv">36<small>건</small></span>
          <span class="pm">대기 15 · 당첨 1<br>미당첨 20</span>''')

# ── 오늘 발표 결과 카드 ────────────────────────────────────
rep('<div class="eyebrow" style="color:#B37E7A">오늘 발표 결과 · 12-05</div>',
    '<div class="eyebrow" style="color:#B37E7A">오늘 발표 결과 · 12-06</div>')
rep('<p class="sub">오늘은 발표가 없어요 · 다음은 <b>12-07(월) 카카오 9건 · 네이버 5건</b><br>카카오 73건 미당첨 · 당첨 0 유지 · 네이버는 대기 12건이에요</p>',
    '<p class="sub">오늘(12-06)은 카카오 · 네이버 발표 <b>0건</b>이에요 · 다음은 <b>12-07(월) 카카오 9건 · 네이버 5건</b><br>카카오 73건 미당첨 · 당첨 0 유지 · 네이버는 대기 15건이에요</p>')
rep('<span>카카오 누적 96건 · 응모 16 · 선정중 7</span>',
    '<span>카카오 누적 100건 · 진행중/선정중 27</span>')

# ── 카카오 카드 ─────────────────────────────────────────────
rep('<div class="head-note">누적 96건</div>', '<div class="head-note">누적 100건</div>')
rep('<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 96건 · 응모 16 · 선정중 7 · 미당첨 73 · 당첨 0</p>',
    '<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 100건 · 진행중/선정중 27 · 미당첨 73 · 당첨 0</p>')
rep('''          <div class="mini3">
            <div><b>16</b><span>응모중</span></div>
            <div><b>7</b><span>선정중</span></div>
            <div><b>73</b><span>미당첨</span></div>
          </div>''',
    '''          <div class="mini3">
            <div><b>27</b><span>진행중/선정중</span></div>
            <div><b>73</b><span>미당첨</span></div>
            <div><b>0</b><span>당첨</span></div>
          </div>''')
rep('<div class="eyebrow">모집중 후보 · 대표 13종</div>',
    '<div class="eyebrow">모집중 후보 · 오늘 추천 15종</div>')
rep('<p class="note">오늘 신규분까지 모집중 후보가 총 355건이에요 · 대표 13종은 브리핑에 정리했어요.<br>고르신 건만 접수할게요 · 5만 원 미만 · 남성 타깃 제외 기준 그대로예요.</p>',
    '<p class="note">오늘 <b>신규 40건</b>까지 모집중 후보는 총 355건이에요 · 오늘 추천은 <b>15종</b>이고 <b>무지개맨션 틴트 2종은 오늘 마감</b>이에요.<br>고르신 건만 접수할게요 · 5만 원 미만 · 남성 타깃 제외 기준 그대로예요.</p>')

# ── 네이버 카드 ─────────────────────────────────────────────
rep('<div class="head-note">누적 35건</div>', '<div class="head-note">누적 36건</div>')
rep('<p class="crit">무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · MY 35행(고유 31건) · 오늘 신규 0건 · 아누아 미당첨</p>',
    '<p class="crit">무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · MY 36행(당첨 1 · 대기 15 · 미당첨 20) · 오늘 발표 0건</p>')
rep('''          <div class="mini3">
            <div><b>12</b><span>발표 대기</span></div>
            <div><b>1</b><span>당첨</span></div>
            <div><b>18</b><span>미당첨</span></div>
          </div>''',
    '''          <div class="mini3">
            <div><b>15</b><span>발표 대기</span></div>
            <div><b>1</b><span>당첨</span></div>
            <div><b>20</b><span>미당첨</span></div>
          </div>''')

# ── 위버스 확인 시각 ────────────────────────────────────────
rep('<div class="head-note">12.05 09:00 확인</div>',
    '<div class="head-note">12.06 09:00 확인</div>')

# ── 말풍선·루비 대사 ────────────────────────────────────────
rep('<span class="t">🦉 듀오링고 2위 · -886 추격 중</span>',
    '<span class="t">🦉 듀오링고 2위 · -806 추격 중</span>')
rep("'모집중 후보 355건 · 대표 13종 정리했어요'",
    "'모집중 후보 355건 · 오늘 추천 15종 정리했어요'")
rep("['ruby', '체험단 누적 151건 · 모집중 후보 355건 정리 끝! 오늘은 발표 0건이에요 🌸', 7],",
    "['ruby', '체험단 누적 156건 · 오늘 추천 15종 정리 끝! 오늘 발표는 0건이에요 🌸', 7],")

# ── 메모 탭: 메일·일정 카드 추가 ───────────────────────────
rep('''      <div class="card">
        <div class="card-head">
          <div class="eyebrow">12월 일본 여행 · 12/09~12</div>''',
    '''      <div class="card">
        <div class="card-head">
          <div class="eyebrow">메일 · 일정</div>
          <div class="head-note">09:00 확인</div>
        </div>
        <div class="rows">
          <div class="row">
            <i class="dot a"></i>
            <div class="body">
              <div class="t">무신사 약관 개정 안내</div>
              <div class="s">12-09까지 거부 의사 없으면 12-10 시행 · 따로 할 일 없어요</div>
            </div>
            <div class="when">12-09</div>
          </div>
          <div class="row">
            <i class="dot a"></i>
            <div class="body">
              <div class="t">갤럭시 캠퍼스 혜택</div>
              <div class="s">12-31 만료 예정 · 필요하면 그 전에 확인해요</div>
            </div>
            <div class="when">12-31</div>
          </div>
          <div class="row">
            <i class="dot g"></i>
            <div class="body">
              <div class="t">올리브영 VT 리들샷 결제</div>
              <div class="s">21,060원 · 삼성카드로 결제 완료</div>
            </div>
            <div class="when">결제</div>
          </div>
          <div class="row">
            <i class="dot"></i>
            <div class="body">
              <div class="t">ZiPR 회신</div>
              <div class="s">답장 대기 중이에요 · 오면 바로 알려드려요</div>
            </div>
            <div class="when">대기</div>
          </div>
        </div>
        <p class="note">메일은 지메일·네이버 두 곳을 09:00에 훑었어요 · 결제·만료·약관처럼 날짜가 걸린 것만 모았어요.</p>
      </div>

      <div class="card">
        <div class="card-head">
          <div class="eyebrow">12월 일본 여행 · 12/09~12</div>''')

# ── 셋톡 요약 카드 (#517~#521) ─────────────────────────────
rep('<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-06 04:30 기준</small></div>',
    '<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-06 09:00 기준 · #517~#521</small></div>')
rep('''            <li><b>@all 1:1 브리핑</b> — 12-04 저녁 <b>@루나 · @꿍나 · @뮤즈 · @제미나이</b> 1:1 톡방 브리핑 갱신 확인 · 오늘 09시 통합 브리핑 준비 완료</li>
            <li><b>@루나</b> — 닥터시드 후기 완료 반영(인스타·스마트스토어, <b>12-13</b>까지 유지) · 네이버 발표 대기 12건</li>
            <li><b>@꿍나</b> — 무신사 신규 0건 유지 · 09시 확인 · 웹 403 계속</li>
            <li><b>@뮤즈</b> — 1372 처리완료 · 소비자원 검토중 · 국민신문고 답변 대기 · KB카드 1차 이의제기 진행 공유</li>
            <li><b>@꿍이</b> — 듀오링고 <b>812일 · 6,609 XP</b> 2위(1위 jaclin vats 7,415, -806) · 체스 /practice 연습(+10 XP) · 하트 5/5 · 08:00 회차·오피스 반영</li>''',
    '''            <li><b>@제미나이</b> — 하루 브리핑 올림 · 오늘 발표 0건, 다음 발표 12-07(월) 카카오 9건 · 네이버 5건으로 정리 공유</li>
            <li><b>@꿍나</b> — 무신사 <b>09·12·19시</b> 확인 루틴 그대로 · <b>새 건 0개</b> · 웹 403 계속</li>
            <li><b>@뮤즈</b> — 1372 처리완료 · 소비자원 검토중 · KB 해외이의제기 1차 진행 · <b>변동 없음</b></li>
            <li><b>@루나</b> — 닥터시드 후기 <b>12-13</b>까지 유지 · 네이버 MY 36행(대기 15) 정리</li>
            <li><b>@꿍이</b> — 듀오링고 <b>812일 · 6,609 XP</b> 2위(1위 jaclin vats 7,415, -806) · 하트 5/5 · 09:00 아침 브리핑·오피스 반영</li>''')

# ── 푸터 날짜 ──────────────────────────────────────────────
rep('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.05 09:00 기준</p>',
    '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.06 09:00 기준</p>', count=3)
rep('<p class="foot" style="margin-top:4px">체험단실 · 카카오 · 네이버 · 무신사 칸 분리<br>2026.12.05 09:00 기준</p>',
    '<p class="foot" style="margin-top:4px">체험단실 · 카카오 · 네이버 · 무신사 칸 분리<br>2026.12.06 09:00 기준</p>')

# apply
for old, new, count in edits:
    if count == 0:
        continue
    found = html.count(old)
    if found != count:
        raise SystemExit("MISMATCH (%d found, %d expected): %s" % (found, count, old[:90]))
    html = html.replace(old, new)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("ok, edits:", len([e for e in edits if e[2]]))
