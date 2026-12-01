#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-01 19:00 저녁 현황 브리핑 반영 (다실 오피스)"""
import io, sys

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.01 09:00</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.01 19:00</div>')

rep("var STATUS_VER = '20261201_0900';",
    "var STATUS_VER = '20261201_1900';")

# ── 오피스 히어로 칩 ──────────────────────────────────────────────
rep('<span class="chip p"><i></i>리그 1위 · 2,959 XP</span>',
    '<span class="chip p"><i></i>리그 1위 · 3,518 XP</span>')
rep('<span class="chip a"><i></i>오늘 발표 4건</span>',
    '<span class="chip a"><i></i>오늘 발표 4건 전부 미당첨</span>')

# ── 오늘 브리핑 head-note ─────────────────────────────────────────
rep('<div class="eyebrow">오늘 브리핑 · 12.01 TUE</div>\n          <div class="head-note">09:00 기준</div>',
    '<div class="eyebrow">오늘 브리핑 · 12.01 TUE</div>\n          <div class="head-note">19:00 기준</div>')

# ── 날씨 · 미세먼지 (18:53 관측 / 18:00 송파구 측정) ──────────────
rep("""            <div class="k">서울 방이동 날씨</div>
            <div class="v">7<small>℃</small></div>
            <div class="m">구름 조금 · 체감 10℃ · 일몰 17:13<br>최저 3℃ · 최고 12℃ · 강수 0%</div>""",
    """            <div class="k">서울 방이동 날씨</div>
            <div class="v">8<small>℃</small></div>
            <div class="m">대체로 맑음 · 체감 7℃ · 일몰 17:13<br>최저 4℃ · 최고 12℃ · 강수 0%</div>""")

rep("""            <div class="k">미세먼지</div>
            <div class="v">나쁨</div>
            <div class="m">PM10 89 · PM2.5 47 µg/m³<br>08:00 송파구 측정 · 마스크 권장</div>""",
    """            <div class="k">미세먼지</div>
            <div class="v">좋음</div>
            <div class="m">PM10 30 · PM2.5 7 µg/m³<br>18:00 송파구 측정 · 환기 좋아요</div>""")

# ── ROOM INDEX ───────────────────────────────────────────────────
rep('<span class="desc">카카오 88 · 네이버 26 · 무신사 20</span>',
    '<span class="desc">카카오 92 · 네이버 28 · 무신사 20</span>')
rep('<span class="desc">807일 연속 · 리그 1위 2,959 XP (+1,298)</span>',
    '<span class="desc">807일 연속 · 리그 1위 3,518 XP (+1,718)</span>')

# ── 체험단 히어로 · 플랫폼 버튼 ───────────────────────────────────
rep('<h2>체험단 <b>134건</b>을<br>플랫폼별로 나눠 뒀어요</h2>',
    '<h2>체험단 <b>140건</b>을<br>플랫폼별로 나눠 뒀어요</h2>')
rep('<span class="chip a"><i></i>카카오 88</span>',
    '<span class="chip a"><i></i>카카오 92</span>')
rep('<span class="chip g"><i></i>네이버 26</span>',
    '<span class="chip g"><i></i>네이버 28</span>')

rep("""          <span class="pv">88<small>건</small></span>
          <span class="pm">진행 45 · 당첨 0<br>미당첨 43</span>""",
    """          <span class="pv">92<small>건</small></span>
          <span class="pm">응모 41 · 선정 4<br>미당첨 47</span>""")

rep("""          <span class="pv">26<small>건</small></span>
          <span class="pm">대기 13 · 당첨 1<br>미당첨 12</span>""",
    """          <span class="pv">28<small>건</small></span>
          <span class="pm">대기 15 · 당첨 1<br>미당첨 12</span>""")

# ── 오늘 발표 결과 카드 ───────────────────────────────────────────
rep("""          <div class="eyebrow" style="color:#B37E7A">오늘 발표 · 카카오 4건 선정중</div>
          <div class="head-note" style="color:#B37E7A">12-01</div>
        </div>
        <p class="big">마크니 · 미니덕트 · 베흐트 · 어노브</p>
        <p class="sub">크로스백(핑크) · 보조배터리 · 은 귀걸이 · 퍼퓸+키링<br>오전까지 ‘당첨자 선정중’ · 낮 12시·저녁 19시에 다시 확인</p>
        <div class="kv">
          <span>카카오는 알림톡으로</span>
          <span>루프트맨션 다잉백은 11-30 미당첨 확정</span>
        </div>""",
    """          <div class="eyebrow" style="color:#B37E7A">오늘 발표 결과 · 카카오 4건</div>
          <div class="head-note" style="color:#B37E7A">모두 미당첨</div>
        </div>
        <p class="big">마크니 · 미니덕트 · 베흐트 · 어노브</p>
        <p class="sub">크로스백(핑크) · 보조배터리 · 은 귀걸이 · 퍼퓸+키링<br>12-01 발표 4건 전부 미당첨 · 내일 12-02에 8건 더 발표해요</p>
        <div class="kv">
          <span>카카오는 알림톡으로</span>
          <span>내일 8건 · 코토나 · 에이쁘 · 이에르로르 외</span>
        </div>""")

# ── 카카오 phead ─────────────────────────────────────────────────
rep('<div class="head-note">누적 88건</div>',
    '<div class="head-note">누적 92건</div>')
rep('<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>모집 475건 중 후보 364건 · 오늘 신규 54건(09:00 기준)</p>',
    '<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>오늘 총 92건 · 저녁 확인 신규 캠페인 0건 (19:00 기준)</p>')
rep("""            <div><b>45</b><span>응모 37 · 선정 8</span></div>
            <div><b>0</b><span>당첨</span></div>
            <div><b>43</b><span>미당첨</span></div>""",
    """            <div><b>41</b><span>응모중</span></div>
            <div><b>4</b><span>선정중</span></div>
            <div><b>47</b><span>미당첨</span></div>""")

# ── 카카오 오늘 접수 완료 카드 (기존 6건 → 오늘 4건) ──────────────
old_kakao_recent = """          <div class="card-head">
            <div class="eyebrow">최근 접수 완료 · 6건</div>
            <div class="head-note">11.30 오전 접수</div>
          </div>
          <div class="rows">
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">퍼리키 실크실드 글로우 샴푸 EL 300ml <span class="tag g">신규</span></div>
                <div class="s">26,400원 · 11-30 11:40 접수 · 응모중 37건</div>
              </div>
              <div class="when">12-08</div>
            </div>
            <div class="row">
              <i class="dot"></i>
              <div class="body">
                <div class="t">마스마룰즈 스트링 파우치 퍼 레오파드 <span class="tag p">포그 핑크</span></div>
                <div class="s">24,500원 · 10명 모집 · 1,950명 지원</div>
              </div>
              <div class="when">12-07</div>
            </div>
            <div class="row">
              <i class="dot"></i>
              <div class="body">
                <div class="t">수집미학 오 드 퍼퓸 10mL</div>
                <div class="s">49,000원 · 에코포션 / For you</div>
              </div>
              <div class="when">12-09</div>
            </div>
            <div class="row">
              <i class="dot"></i>
              <div class="body">
                <div class="t">레나에너지 미니 글레이즈 도넛 무드등 <span class="tag p">스트로베리</span></div>
                <div class="s">29,800원 · 키링 증정 · 5명 모집</div>
              </div>
              <div class="when">12-09</div>
            </div>
            <div class="row">
              <i class="dot"></i>
              <div class="body">
                <div class="t">러쉬 샤워 젤리 <span class="tag p">스노우 페어리</span></div>
                <div class="s">20,000원 · 홀리데이 리미티드 · 10명 모집</div>
              </div>
              <div class="when">12-07</div>
            </div>
            <div class="row">
              <i class="dot"></i>
              <div class="body">
                <div class="t">애프터블로우 오브제 롤 온 퍼퓸 9ml <span class="tag p">퍼플 쿼츠</span></div>
                <div class="s">16,900원 · 5명 모집 · 1,372명 지원</div>
              </div>
              <div class="when">12-07</div>
            </div>
          </div>
          <p class="note">6건 모두 5만 원 미만 · 퍼리키는 발표 12-08 · 발송 12-09 이내 · 후기 12-24 마감<br>롬앤 글래스팅 컬러 글로스(25 크림 빈즈)는 오늘 후보에서 패스했어요.</p>"""

new_kakao_recent = """          <div class="card-head">
            <div class="eyebrow">오늘 접수 완료 · 4건</div>
            <div class="head-note">12.01 접수</div>
          </div>
          <div class="rows">
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">코토나 <span class="tag p">아이보리</span> <span class="tag g">신규</span></div>
                <div class="s">12-01 접수 · 내일 12-02 발표 · 알림톡 확인</div>
              </div>
              <div class="when">12-02</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">팩토리노멀 <span class="tag g">신규</span></div>
                <div class="s">12-01 접수 · 발표 12-07</div>
              </div>
              <div class="when">12-07</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">아로마티카 <span class="tag g">신규</span></div>
                <div class="s">12-01 접수 · 발표 12-09</div>
              </div>
              <div class="when">12-09</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">톤28 <span class="tag g">신규</span></div>
                <div class="s">12-01 접수 · 발표 12-11</div>
              </div>
              <div class="when">12-11</div>
            </div>
          </div>
          <p class="note">4건 모두 5만 원 미만 · 발표일은 알림톡으로 확인해요.<br>11-30 접수분(퍼리키·마스마룰즈·러쉬·애프터블로우 외)은 12-07~12-09에 결과가 나와요.</p>"""
rep(old_kakao_recent, new_kakao_recent)

# ── 카카오 다가오는 발표 타임라인 ────────────────────────────────
old_kakao_tl = """          <div class="tl">
            <div class="tl-item">
              <div class="d">11-30</div><div class="line"></div>
              <div class="c">롬앤 · 루프트맨션 다잉백 미당첨<span>롬앤 하트 글래스팅 멜팅 밤 · 다잉백은 조기 발표</span></div>
            </div>
            <div class="tl-item on">
              <div class="d">12-01</div><div class="line"></div>
              <div class="c">마크니 · 미니덕트 · 베흐트 · 어노브 4건<span>오늘 발표 · 오전 선정중 · 알림톡 확인</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-02</div><div class="line"></div>
              <div class="c">메디힐 · 에이센트 · 이에르로르 외 7건<span>토너패드·디퓨저·목걸이·클렌저</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-07</div><div class="line"></div>
              <div class="c">마스마룰즈 · 러쉬 · 애프터블로우 외 5건<span>11-30 접수분 다수가 여기서 발표돼요</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-08</div><div class="line"></div>
              <div class="c">퍼리키 실크실드 글로우 샴푸<span>11-30 접수분 · 26,400원 · 발송 12-09 이내 · 후기 12-24 마감</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-09</div><div class="line"></div>
              <div class="c">도넛 무드등 · 수집미학 · 플루 바디스크럽<span>3건</span></div>
            </div>
          </div>"""

new_kakao_tl = """          <div class="tl">
            <div class="tl-item on">
              <div class="d">12-01</div><div class="line"></div>
              <div class="c">마크니 · 미니덕트 · 베흐트 · 어노브 4건 미당첨<span>오늘 발표 결과 · 4건 모두 미당첨 확정</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-02</div><div class="line"></div>
              <div class="c">코토나 · 에이쁘 · 이에르로르 외 8건<span>에이센트 · 메디힐 · 얼라인랩 2종 · 동구밭 포함 · 알림톡 확인</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-07</div><div class="line"></div>
              <div class="c">마스마룰즈 · 러쉬 · 애프터블로우 · 팩토리노멀 외<span>11-30 접수분 다수가 여기서 발표돼요</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-08</div><div class="line"></div>
              <div class="c">퍼리키 실크실드 글로우 샴푸<span>11-30 접수분 · 26,400원 · 발송 12-09 이내 · 후기 12-24 마감</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-09</div><div class="line"></div>
              <div class="c">도넛 무드등 · 수집미학 · 아로마티카<span>3건 · 12-01 접수분 포함</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-11</div><div class="line"></div>
              <div class="c">톤28<span>12-01 접수 · 12-11 발표</span></div>
            </div>
          </div>"""
rep(old_kakao_tl, new_kakao_tl)

# ── 네이버 phead ─────────────────────────────────────────────────
rep('<div class="head-note">누적 26건</div>',
    '<div class="head-note">누적 28건</div>')
rep('<p class="crit">무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · 12-01 신규 3건 (뷰티 전역 342건)</p>',
    '<p class="crit">무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · 오늘 신규 3건 (뷰티 전역 342건) · 19:00 기준 28건</p>')
rep("""            <div><b>13</b><span>발표 대기</span></div>
            <div><b>1</b><span>당첨</span></div>
            <div><b>12</b><span>미당첨</span></div>""",
    """            <div><b>15</b><span>발표 대기</span></div>
            <div><b>1</b><span>당첨</span></div>
            <div><b>12</b><span>미당첨</span></div>""")

# ── 네이버 후기 마감 카드 (배송완료) ─────────────────────────────
rep('<div class="eyebrow" style="color:#B37E7A">후기 마감 · D-4</div>',
    '<div class="eyebrow" style="color:#B37E7A">후기 작성 · D-4</div>')
rep('<p class="sub">동서울 터미널 도착 · 07:31 배송 준비중 · 오늘 도착 예상<br>스마트스토어 리뷰 + 인스타 <span class="mono">@d********</span></p>',
    '<p class="sub">17:30 배송완료 · 방이동 집 도착<br>12-05까지 스마트스토어 리뷰 + 인스타 <span class="mono">@d********</span></p>')

# ── 무신사 phead · note ──────────────────────────────────────────
rep('<p class="crit">49,900원 미만 · 여성 / 공용만 · 남성전용 제외<br>12-01부터 @꿍나 담당 · 웹 403 지속 · 폰 앱으로 확인</p>',
    '<p class="crit">49,900원 미만 · 여성 / 공용만 · 남성전용 제외<br>@꿍나 담당(09·12·19시) · 웹 403(Cloudflare) 계속 · @루나가 목록 수집 지원</p>')
rep('<p class="note">아래 건수는 마지막으로 확인된 11-25 기준 · 기록 확인분 20건이에요.</p>',
    '<p class="note">아래 건수는 마지막으로 확인된 11-25 기준 · 기록 확인분 20건이에요.<br>오늘 09·12·19시 모두 웹이 막혀 신규 목록은 @꿍나가 @루나 수집분으로 받아 전달해요.</p>')

# ── 위버스 ───────────────────────────────────────────────────────
rep('<div class="head-note">12.01 09:00</div>',
    '<div class="head-note">12.01 19:00</div>')
rep('<div class="s">4종 모두 품절 · 장바구니 4개 대기 · 배송 2027.02.10~02.17</div>',
    '<div class="s">4종 전 옵션 품절 유지 · 장바구니 4개 대기 · 배송 2027.02.10~02.17</div>')
rep('<p class="note">실패 0회로 감시 중 · 재입고 시 즉시 결제 후 알려드려요.</p>',
    '<p class="note">10분 감시 정상 · 오늘 19:00 점검도 품절 · 재입고 시 즉시 결제 후 알려드려요.</p>')
rep("""          <div class="eyebrow" style="color:#B37E7A">블프 타임세일</div>
          <div class="head-note" style="color:#B37E7A">오늘 15:00 2일차</div>
        </div>
        <p class="big">2주차 2일차 · 18종 구매 가능</p>
        <p class="sub">2주차는 11-30~12-03 매일 15:00~16:00 · 라스트 세일 12-04 12:00<br>타임세일가 T-Shirt(Navy) 29,400 · Bag 27,300 · Postcard Set 12,600</p>""",
    """          <div class="eyebrow" style="color:#B37E7A">블프 타임세일</div>
          <div class="head-note" style="color:#B37E7A">12-02·03 15:00 남음</div>
        </div>
        <p class="big">18종 구매 가능 · 12-04까지</p>
        <p class="sub">오늘 2일차 15~16시는 끝났어요 · 남은 타임세일 12-02 · 12-03 15:00~16:00 · 라스트 세일 12-04 12:00<br>타임세일가 T-Shirt(Navy) 29,400 · Bag 27,300 · Postcard Set 12,600</p>""")

# ── 1372 ─────────────────────────────────────────────────────────
rep('<div class="head-note">12-01 08:00 점검 · 변동 없음</div>',
    '<div class="head-note">12-01 16:00 점검 · 변동 없음</div>')
rep('<div class="c">배정 2주차 · 처리중 유지<span>12-01 08:00 목록 점검도 변동 없음 · 담당자 중재 결과 대기</span></div>',
    '<div class="c">배정 2주차 · 처리중 유지<span>12-01 08:00·16:00 목록 점검 모두 ‘보기’ · 변동 없음 · 담당자 중재 결과 대기</span></div>')

# ── 듀오링고 ─────────────────────────────────────────────────────
rep('<span class="chip p"><i></i>하트 3/5</span>',
    '<span class="chip p"><i></i>하트 1/5</span>')

old_lb = """          <div class="lb-row me">
            <div class="rk">1</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">2,959<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">2</div>
            <div class="who">
              <div class="nm">Pieter Bakarbessy</div>
              <div class="bar"><i style="width:56%"></i></div>
            </div>
            <div class="xp">1,661<small>-1,298</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">jaclin vats</div>
              <div class="bar"><i style="width:51%"></i></div>
            </div>
            <div class="xp">1,513<small>-1,446</small></div>
          </div>"""

new_lb = """          <div class="lb-row me">
            <div class="rk">1</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">3,518<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">2</div>
            <div class="who">
              <div class="nm">Benjamin</div>
              <div class="bar"><i style="width:51%"></i></div>
            </div>
            <div class="xp">1,800<small>-1,718</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">Pieter Bakarbessy</div>
              <div class="bar"><i style="width:51%"></i></div>
            </div>
            <div class="xp">1,781<small>-1,737</small></div>
          </div>"""
rep(old_lb, new_lb)

rep('<p class="note">막대 길이는 1위 XP 기준 비율 · 12-01 08:41 리더보드에서 2위 Pieter Bakarbessy와 +1,298점 차로 1위예요. 일요일 19:00 마감까지 이 격차를 지켜요.</p>',
    '<p class="note">막대 길이는 1위 XP 기준 비율 · 12-01 19:00 리더보드에서 2위 Benjamin과 +1,718점 차로 1위예요. 일요일 19:00 마감까지 이 격차를 지켜요.</p>')

rep('<div class="rt"><div class="em">🇯🇵</div><div class="h">일본어</div><div class="sp"></div><div class="nm">섹션 8 · 유닛 83 해금 · 다음 점프 84</div></div>',
    '<div class="rt"><div class="em">🇯🇵</div><div class="h">일본어</div><div class="sp"></div><div class="nm">섹션 8 · 유닛 93 통과 · 다음 94</div></div>')
rep('<p class="note">유닛 83까지 해금 · 다음 점프 테스트 대상은 유닛 84예요 · 점프 테스트는 +50 XP에 하트를 쓰지 않아요.<br>하트가 3/5라 두 번 틀리면 학습이 막혀요 · /practice로 먼저 회복해요.</p>',
    '<p class="note">유닛 93 통과 · 다음은 유닛 94예요 · 점프 테스트는 +50 XP에 하트를 쓰지 않아요.<br>하트가 1/5라 한 번만 틀려도 학습이 막혀요 · /practice로 먼저 회복해요.</p>')
rep('<p class="foot">무료 계정 · 하트 3/5 · 보석 18,088개 · 12-01 09:00 기준</p>',
    '<p class="foot">무료 계정 · 하트 1/5 · 보석 18,088개 · 12-01 19:00 기준</p>')

# ── 셋톡 요약 ────────────────────────────────────────────────────
rep('<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-01 09:00 기준</small></div>',
    '<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-01 19:00 기준</small></div>')

rep("""            <li><b>12-01 팀 분담 가동</b> — 무신사 <b>@꿍나</b>(09·12·19시 · 기준 인계 완료) · 네이버 <b>@루나</b>(09·11·19시) · 1372 <b>@뮤즈</b>(08·16시)와 영어 평일 :30 · 카카오·총괄 <b>@꿍이</b></li>
            <li><b>매일 저녁 팀 점검</b> — 저녁 브리핑 때 팀원별 진행 상황을 서로 확인해요</li>
            <li><b>브리핑 시간 통일</b> — 아침 <b>09:00</b> · 저녁 <b>19:00</b> (낮 12:00은 체험단 신규 확인)</li>
            <li><b>구글 로그인 요청 문의</b> — 팀원 전원 “요청한 적 없음” 확인 · 계정·로그인 이야기는 방에 남기지 않기로</li>
            <li><b>장기 알림 등록 완료</b> — 2027-01-01 00:00 네이버 멤버십 · 듀오링고 1년권</li>""",
    """            <li><b>12-01 팀 분담 재정리</b> — 무신사 <b>@꿍나</b>(09·12·19시 · 목록 정리 + 다실 오피스) · 네이버 <b>@루나</b>(09·11·19시 · 무신사 목록 수집 지원) · 1372 <b>@뮤즈</b>(08·16시 · 듀오링고 영어 :30) · 카카오·총괄 <b>@꿍이</b></li>
            <li><b>무신사 웹 차단</b> — 09·12·19시 모두 Cloudflare 403 · @꿍나가 막히면 @루나 수집분을 받아 다실 님께 전달하기로</li>
            <li><b>16:00 점검 완료</b> — @뮤즈 1372 목록 ‘보기’ · 답변 변동 없음 · 16:30 학습 회차도 마쳤어요 (하트 1개라 19:30은 조심)</li>
            <li><b>브리핑 시간 통일</b> — 아침 <b>09:00</b> · 저녁 <b>19:00</b> (낮 12:00은 체험단 신규 확인)</li>
            <li><b>계정·로그인 이야기</b> — 방에는 남기지 않기로 유지</li>
            <li><b>장기 알림 등록 완료</b> — 2027-01-01 00:00 네이버 멤버십 · 듀오링고 1년권</li>""")

# ── 우편함 캐릭터 대사 · 시드 대화 ───────────────────────────────
rep("'카카오 88 · 네이버 26 · 무신사 20 🌸'",
    "'카카오 92 · 네이버 28 · 무신사 20 🌸'")
rep("'오늘 퍼리키 샴푸 1건 접수 완료!'",
    "'오늘 코토나·팩토리노멀·아로마티카·톤28 4건 접수 완료!'")
rep("'블프 2주차 2일차 · 오늘 15시예요!'",
    "'블프 타임세일은 12-02·03 15시예요!'")
rep("['ruby', '체험단 134건 정리 끝! 카카오 88 · 네이버 26 · 무신사 20이에요. 오늘 12-01 발표 4건 같이 기다려요 🌸', 7],",
    "['ruby', '체험단 140건 정리 끝! 카카오 92 · 네이버 28 · 무신사 20이에요. 오늘 발표 4건은 미당첨, 내일 8건 기다려요 🌸', 7],")
rep("['owl', '807일 연속 스트릭 갱신! 리그는 2,959 XP로 1위예요 🥇', 42],",
    "['owl', '807일 연속 스트릭 갱신! 리그는 3,518 XP로 1위예요 🥇', 42],")
rep("['toomi', '키링 4종 아직 품절이에요. 10분마다 보고 있고, 블프 2주차 타임세일은 오늘 15시예요 🧸', 47],",
    "['toomi', '키링 4종 전 옵션 품절이에요. 10분마다 보고 있고, 블프 타임세일은 12-02·03 15시예요 🧸', 47],")

# ── 푸터 기준 시각 (모두 19:00) ─────────────────────────────────
rep('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.01 09:00 기준</p>',
    '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.01 19:00 기준</p>', count=None)
rep('<p class="foot" style="margin-top:4px">체험단실 · 카카오 · 네이버 · 무신사 칸 분리<br>2026.12.01 09:00 기준</p>',
    '<p class="foot" style="margin-top:4px">체험단실 · 카카오 · 네이버 · 무신사 칸 분리<br>2026.12.01 19:00 기준</p>')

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
print("remaining 2,959:", html.count("2,959"))
print("remaining 09:00:", html.count("09:00"))
print("remaining 카카오 88:", html.count("카카오 88"))
print("remaining 3/5:", html.count("3/5"))
