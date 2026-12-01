#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-02 09:00 아침 브리핑 반영 (다실 오피스)"""
import io, sys

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.01 19:00</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.02 09:00</div>')

rep("var STATUS_VER = '20261201_1900';",
    "var STATUS_VER = '20261202_0900';")

# ── 오피스 히어로 칩 ──────────────────────────────────────────────
rep('<span class="chip p"><i></i>리그 1위 · 3,518 XP</span>',
    '<span class="chip p"><i></i>리그 1위 · 3,631 XP</span>')
rep('<span class="chip a"><i></i>오늘 발표 4건 전부 미당첨</span>',
    '<span class="chip a"><i></i>오늘 카카오 8건 발표</span>')

# ── 오늘 브리핑 헤더 ─────────────────────────────────────────────
rep('<div class="eyebrow">오늘 브리핑 · 12.01 TUE</div>\n          <div class="head-note">19:00 기준</div>',
    '<div class="eyebrow">오늘 브리핑 · 12.02 WED</div>\n          <div class="head-note">09:00 기준</div>')

# ── 날씨 · 미세먼지 ──────────────────────────────────────────────
rep("""            <div class="k">서울 방이동 날씨</div>
            <div class="v">8<small>℃</small></div>
            <div class="m">대체로 맑음 · 체감 7℃ · 일몰 17:13<br>최저 4℃ · 최고 12℃ · 강수 0%</div>""",
    """            <div class="k">서울 방이동 날씨</div>
            <div class="v">4<small>℃</small></div>
            <div class="m">구름 많음 · 최고 14℃ · 최저 2℃<br>밤 늦게 약한 비 가능성 있어요</div>""")

rep("""            <div class="k">미세먼지</div>
            <div class="v">좋음</div>
            <div class="m">PM10 30 · PM2.5 7 µg/m³<br>18:00 송파구 측정 · 환기 좋아요</div>""",
    """            <div class="k">미세먼지</div>
            <div class="v">좋음</div>
            <div class="m">PM10 24 · PM2.5 10 µg/m³<br>09:00 송파구 측정 · 환기 좋아요</div>""")

# ── 운세 ─────────────────────────────────────────────────────────
rep('<p class="sub" style="margin-top:12px">🐯 <b>오늘의 운세</b> · 1998년생 호랑이띠 61점<br>큰 변화 없이 평온한 하루예요. 욕심을 살짝 내려놓고 내실을 다지면 편안해져요.</p>',
    '<p class="sub" style="margin-top:12px">🐯 <b>오늘의 운세</b> · 1998년생 호랑이띠 · <b>삼합의 날</b><br>표현과 여유의 기운이 좋은 날이에요. 대인관계와 아이디어가 잘 풀리는 흐름이에요.</p>')
rep("""          <span>행운색 로즈</span>
          <span>행운 숫자 29 · 낮 11–1시</span>""",
    """          <span>행운색 빨강 · 남색</span>
          <span>행운 숫자 1 · 4 · 6</span>""")

# ── 오피스 맵 범례 ───────────────────────────────────────────────
rep('<span>5개 방 · 12.01 저녁 기준</span>',
    '<span>5개 방 · 12.02 아침 기준</span>')

# ── ROOM INDEX ───────────────────────────────────────────────────
rep('<span class="desc">807일 연속 · 리그 1위 3,518 XP (+1,718)</span>',
    '<span class="desc">808일 연속 · 리그 1위 3,631 XP (+1,324)</span>')

# ── 체험단 플랫폼 버튼 · 카카오 ───────────────────────────────────
rep("""          <span class="pv">92<small>건</small></span>
          <span class="pm">응모 41 · 선정 4<br>미당첨 47</span>""",
    """          <span class="pv">92<small>건</small></span>
          <span class="pm">응모 26 · 선정 19<br>미당첨 47 · 당첨 0</span>""")

# ── 오늘 발표 카드 ───────────────────────────────────────────────
rep("""          <div class="eyebrow" style="color:#B37E7A">오늘 발표 결과 · 카카오 4건</div>
          <div class="head-note" style="color:#B37E7A">모두 미당첨</div>
        </div>
        <p class="big">마크니 · 미니덕트 · 베흐트 · 어노브</p>
        <p class="sub">크로스백(핑크) · 보조배터리 · 은 귀걸이 · 퍼퓸+키링<br>12-01 발표 4건 전부 미당첨 · 내일 12-02에 8건 더 발표해요</p>
        <div class="kv">
          <span>카카오는 알림톡으로</span>
          <span>내일 8건 · 코토나 · 에이쁘 · 이에르로르 외</span>
        </div>""",
    """          <div class="eyebrow" style="color:#B37E7A">오늘 발표 · 카카오 8건</div>
          <div class="head-note" style="color:#B37E7A">08:50 선정중</div>
        </div>
        <p class="big">코토나 · 에이쁘 · 이에르로르 · 에이센트</p>
        <p class="sub">메디힐 · 얼라인랩 2종 · 동구밭<br>8건 모두 ‘당첨자 선정중’ · 낮 12시에 다시 확인해요</p>
        <div class="kv">
          <span>카카오는 알림톡으로</span>
          <span>어제 4건은 미당첨 확정</span>
        </div>""")

# ── 카카오 phead ─────────────────────────────────────────────────
rep('<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>오늘 총 92건 · 저녁 확인 신규 캠페인 0건 (19:00 기준)</p>',
    '<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>오늘 92건 · 신규 후보 382건(49,990원 미만) · 발표 8건은 낮 12시 재확인</p>')
rep("""            <div><b>41</b><span>응모중</span></div>
            <div><b>4</b><span>선정중</span></div>
            <div><b>47</b><span>미당첨</span></div>""",
    """            <div><b>26</b><span>응모중</span></div>
            <div><b>19</b><span>선정중</span></div>
            <div><b>47</b><span>미당첨</span></div>""")

# ── 카카오 최근 접수 카드 ────────────────────────────────────────
rep('<div class="eyebrow">오늘 접수 완료 · 4건</div>\n            <div class="head-note">12.01 접수</div>',
    '<div class="eyebrow">최근 접수 완료 · 4건</div>\n            <div class="head-note">12.01 접수</div>')
rep('<div class="s">12-01 접수 · 내일 12-02 발표 · 알림톡 확인</div>',
    '<div class="s">12-01 접수 · 오늘 12-02 발표 · 08:50 선정중</div>')

# ── 카카오 타임라인 ─────────────────────────────────────────────
rep("""            <div class="tl-item on">
              <div class="d">12-01</div><div class="line"></div>
              <div class="c">마크니 · 미니덕트 · 베흐트 · 어노브 4건 미당첨<span>오늘 발표 결과 · 4건 모두 미당첨 확정</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-02</div><div class="line"></div>
              <div class="c">코토나 · 에이쁘 · 이에르로르 외 8건<span>에이센트 · 메디힐 · 얼라인랩 2종 · 동구밭 포함 · 알림톡 확인</span></div>
            </div>""",
    """            <div class="tl-item">
              <div class="d">12-01</div><div class="line"></div>
              <div class="c">마크니 · 미니덕트 · 베흐트 · 어노브 4건 미당첨<span>어제 발표 결과 · 4건 모두 미당첨 확정</span></div>
            </div>
            <div class="tl-item on">
              <div class="d">12-02</div><div class="line"></div>
              <div class="c">코토나 · 에이쁘 · 이에르로르 외 8건 선정중<span>08:50 기준 ‘당첨자 선정중’ · 낮 12시 재확인 · 알림톡 확인</span></div>
            </div>""")

# ── 네이버 phead ────────────────────────────────────────────────
rep('<p class="crit">무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · 오늘 신규 3건 (뷰티 전역 342건) · 19:00 기준 28건</p>',
    '<p class="crit">무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · 09:00 기준 28건 · 오늘 발표 2건(닥터올가 10:00 · 닥터펩티 11:00)</p>')

# ── 네이버 후기 카드 ────────────────────────────────────────────
rep('<div class="eyebrow" style="color:#B37E7A">후기 작성 · D-4</div>',
    '<div class="eyebrow" style="color:#B37E7A">후기 작성 · D-3</div>')
rep('<div class="dday">D-4</div>',
    '<div class="dday">D-3</div>')
rep('<p class="sub">17:30 배송완료 · 방이동 집 도착<br>12-05까지 스마트스토어 리뷰 + 인스타',
    '<p class="sub">12-01 17:30 배송완료 · 방이동 집 도착<br>12-05까지 스마트스토어 리뷰 + 인스타')
rep('<div class="s">무료체험 · 12-05 23:59 마감</div>\n              </div>\n              <div class="when"><span class="tag a">D-4</span></div>',
    '<div class="s">무료체험 · 12-05 23:59 마감</div>\n              </div>\n              <div class="when"><span class="tag a">D-3</span></div>')

# ── 네이버 타임라인 ─────────────────────────────────────────────
rep('<div class="c">닥터올가 · 닥터펩티 2건<span>10:00 베리어 플루이드 · 11:00 펩티드 세럼</span></div>',
    '<div class="c">닥터올가 · 닥터펩티 2건<span>오늘 · 10:00 베리어 플루이드 · 11:00 펩티드 세럼</span></div>')
rep('<div class="c">후르디아 · 닥터시드 2건<span>09:00 레티날 마스크 · 18:00 샴푸(별도 캠페인)</span></div>',
    '<div class="c">후르디아 · 닥터시드 2건 · 이자녹스 오픈<span>09:00 레티날 마스크 · 18:00 샴푸 · 이자녹스는 00:00 오픈</span></div>')
rep("""            <div class="tl-item">
              <div class="d">12-07</div><div class="line"></div>
              <div class="c">이스프렌 · 산다화 · 과일나라<span>10:00 · 12:00 · 17:00</span></div>
            </div>""",
    """            <div class="tl-item">
              <div class="d">12-06</div><div class="line"></div>
              <div class="c">로이어 무료체험 오픈<span>오픈하면 바로 알려드려요</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-07</div><div class="line"></div>
              <div class="c">이스프렌 · 산다화 · 과일나라<span>10:00 · 12:00 · 17:00</span></div>
            </div>""")

# ── 무신사 ──────────────────────────────────────────────────────
rep('<p class="crit">49,900원 미만 · 여성 / 공용만 · 남성전용 제외<br>@꿍나 담당(09·12·19시) · 웹 403(Cloudflare) 계속 · @루나가 목록 수집 지원</p>',
    '<p class="crit">49,900원 미만 · 여성 / 공용만 · 남성전용 제외<br>@꿍나 담당(09·12·19시) · 웹 403(Cloudflare) 계속 · @루나가 233건 수집분 전달</p>')
rep('<p class="note">아래 건수는 마지막으로 확인된 11-25 기준 · 기록 확인분 20건이에요.<br>오늘 09·12·19시 모두 웹이 막혀 신규 목록은 @꿍나가 @루나 수집분으로 받아 전달해요.</p>',
    '<p class="note">아래 건수는 마지막으로 확인된 11-25 기준 · 기록 확인분 20건이에요.<br>12-02 09:00도 웹이 막혀 신규 목록은 @루나 수집분을 @꿍나가 정리해 전달해요.</p>')

# ── 위버스 ──────────────────────────────────────────────────────
rep('<div class="head-note">12.01 19:00</div>',
    '<div class="head-note">12.02 09:00</div>')
rep('<p class="note">10분 감시 정상 · 오늘 19:00 점검도 품절 · 재입고 시 즉시 결제 후 알려드려요.</p>',
    '<p class="note">10분 감시 정상(실패 0회) · 12-02 09:00 점검도 품절 · 재입고 시 즉시 결제 후 알려드려요.</p>')
rep("""          <div class="eyebrow" style="color:#B37E7A">블프 타임세일</div>
          <div class="head-note" style="color:#B37E7A">12-02·03 15:00 남음</div>
        </div>
        <p class="big">18종 구매 가능 · 12-04까지</p>
        <p class="sub">오늘 2일차 15~16시는 끝났어요 · 남은 타임세일 12-02 · 12-03 15:00~16:00 · 라스트 세일 12-04 12:00<br>타임세일가 T-Shirt(Navy) 29,400 · Bag 27,300 · Postcard Set 12,600</p>""",
    """          <div class="eyebrow" style="color:#B37E7A">블프 타임세일</div>
          <div class="head-note" style="color:#B37E7A">오늘 15:00 시작</div>
        </div>
        <p class="big">18종 구매 가능 · 12-04 23:59까지</p>
        <p class="sub">오늘 12-02 15:00~16:00 타임세일 · 내일 12-03도 15:00~16:00 · 라스트 세일 12-04 12:00<br>타임세일가 T-Shirt(Navy) 29,400 · Bag 27,300 · Postcard Set 12,600</p>""")

# ── 1372 ────────────────────────────────────────────────────────
rep('<div class="head-note">12-01 16:00 점검 · 변동 없음</div>',
    '<div class="head-note">12-02 08:03 점검 · 변동 없음</div>')
rep("""          <div class="tl-item">
            <div class="d">12-01</div><div class="line"></div>
            <div class="c">배정 2주차 · 처리중 유지<span>12-01 08:00·16:00 목록 점검 모두 ‘보기’ · 변동 없음 · 담당자 중재 결과 대기</span></div>
          </div>""",
    """          <div class="tl-item">
            <div class="d">12-01</div><div class="line"></div>
            <div class="c">배정 2주차 · 처리중 유지<span>08:00·16:00 목록 점검 모두 ‘보기’ · 변동 없음</span></div>
          </div>
          <div class="tl-item on">
            <div class="d">12-02</div><div class="line"></div>
            <div class="c">08:03 점검 · ‘보기’ 상태<span>변동 없음 · 담당자 중재 결과 계속 대기</span></div>
          </div>""")
rep('<p class="note">상세 페이지는 보안문자가 있어 직접 확인이 필요할 때 알려드려요.<br>12-01부터 @뮤즈가 08:00·16:00 목록 점검을 이어가요.</p>',
    '<p class="note">상세 페이지는 보안문자가 있어 직접 확인이 필요할 때 알려드려요.<br>@뮤즈가 08:00·16:00 목록 점검을 이어가요 · 12-02 08:03도 ‘보기’ 확인.</p>')

# ── 듀오링고 ────────────────────────────────────────────────────
rep('<div class="n">807<small>일</small></div>',
    '<div class="n">808<small>일</small></div>')
rep('<span class="chip p"><i></i>하트 1/5</span>',
    '<span class="chip p"><i></i>하트 3/5</span>')
rep('<span class="chip g"><i></i>보석 18,088</span>',
    '<span class="chip g"><i></i>보석 18,103</span>')

rep("""            <div class="xp">3,518<small>XP</small></div>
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
          </div>""",
    """            <div class="xp">3,631<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">2</div>
            <div class="who">
              <div class="nm">Pieter Bakarbessy</div>
              <div class="bar"><i style="width:64%"></i></div>
            </div>
            <div class="xp">2,307<small>-1,324</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">jaclin vats</div>
              <div class="bar"><i style="width:59%"></i></div>
            </div>
            <div class="xp">2,146<small>-1,485</small></div>
          </div>""")

rep('<p class="note">막대 길이는 1위 XP 기준 비율 · 12-01 19:00 리더보드에서 2위 Benjamin과 +1,718점 차로 1위예요. 일요일 19:00 마감까지 이 격차를 지켜요.</p>',
    '<p class="note">막대 길이는 1위 XP 기준 비율 · 12-02 09:00 리더보드에서 2위 Pieter Bakarbessy와 +1,324점 차로 1위예요. 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>')

rep('하트가 1/5라 한 번만 틀려도 학습이 막혀요 · /practice로 먼저 회복해요.',
    '하트가 3/5라 두 번 틀리면 학습이 막혀요 · /practice로 미리 채워 두면 좋아요.')
rep('<p class="foot">무료 계정 · 하트 1/5 · 보석 18,088개 · 12-01 19:00 기준</p>',
    '<p class="foot">무료 계정 · 하트 3/5 · 보석 18,103개 · 12-02 09:00 기준</p>')

# ── 셋톡 요약 ───────────────────────────────────────────────────
rep('<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-01 19:00 기준</small></div>',
    '<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-02 09:00 기준</small></div>')

rep("""            <li><b>12-01 팀 분담 재정리</b> — 무신사 <b>@꿍나</b>(09·12·19시 · 목록 정리 + 다실 오피스) · 네이버 <b>@루나</b>(09·11·19시 · 무신사 목록 수집 지원) · 1372 <b>@뮤즈</b>(08·16시 · 듀오링고 영어 :30) · 카카오·총괄 <b>@꿍이</b></li>
            <li><b>무신사 웹 차단</b> — 09·12·19시 모두 Cloudflare 403 · @꿍나가 막히면 @루나 수집분을 받아 다실 님께 전달하기로</li>
            <li><b>16:00 점검 완료</b> — @뮤즈 1372 목록 ‘보기’ · 답변 변동 없음 · 16:30 학습 회차도 마쳤어요 (하트 1개라 19:30은 조심)</li>
            <li><b>브리핑 시간 통일</b> — 아침 <b>09:00</b> · 저녁 <b>19:00</b> (낮 12:00은 체험단 신규 확인)</li>
            <li><b>계정·로그인 이야기</b> — 방에는 남기지 않기로 유지</li>
            <li><b>장기 알림 등록 완료</b> — 2027-01-01 00:00 네이버 멤버십 · 듀오링고 1년권</li>""",
    """            <li><b>12-02 새벽 기준 재정리</b> — @꿍이가 아침·저녁 <b>09·19시</b> / 낮 <b>12시</b> 브리핑 기준과 체험단 필수 형식(<b>순번 · 사진 · 링크 · 자동 신청 금지</b>)을 팀 전원에게 다시 정리했어요</li>
            <li><b>팀 전원 확인</b> — @뮤즈 · @루나 · @꿍나 모두 “숙지했어요” 답장 완료 · 오늘부터 적용</li>
            <li><b>무신사 233건</b> — 웹이 막혀 @루나가 수집해 전달 · 3×3 이미지 카드로 한눈에 보는 방식 공유</li>
            <li><b>브리핑 시간</b> — 아침 <b>09:00</b> · 낮 <b>12:00</b> · 저녁 <b>19:00</b></li>
            <li><b>체험단 형식</b> — 순번 · 사진 · 링크는 필수, 자동 신청은 하지 않고 다실 님이 고른 것만 접수</li>
            <li><b>계정·로그인 이야기</b> — 방에는 남기지 않기로 유지</li>
            <li><b>장기 알림 등록 완료</b> — 2027-01-01 00:00 네이버 멤버십 · 듀오링고 1년권</li>""")

# ── 우편함 캐릭터 대사 ──────────────────────────────────────────
rep("""        '다실님, 5개 파트 다 돌았어요 🐰',
        '다음 지시 기다리고 있어요!',
        '브리핑 3회 모두 마쳤습니다'""",
    """        '다실님, 12-02 아침 브리핑 올렸어요 🐰',
        '오늘은 카카오 8건 발표예요!',
        '브리핑 09·12·19시로 챙길게요'""")

rep("""        '오늘 코토나·팩토리노멀·아로마티카·톤28 4건 접수 완료!',
        '카카오 92 · 네이버 28 · 무신사 20 🌸',
        '오늘 12-01 발표 4건 기다려요'""",
    """        '오늘 코토나·에이쁘·이에르로르 8건 발표 기다려요',
        '카카오 92 · 네이버 28 · 무신사 20 🌸',
        '신규 후보 382건 정리해 뒀어요'""")

rep("""        '새 리그 1위 유지 중!',
        '807일 스트릭 오늘도 갱신 🔥',
        '평일 3시간 간격으로 돌아요'""",
    """        '리그 1위 3,631 XP · +1,324 차!',
        '808일 스트릭 오늘도 갱신 🔥',
        '평일 3시간 간격으로 돌아요'""")

rep("""        '키링 재입고 감시 중 👀',
        '블프 타임세일은 12-02·03 15시예요!',
        '4종 품절 · 10분마다 확인 중'""",
    """        '키링 재입고 감시 중 👀',
        '블프 타임세일은 오늘 15시예요!',
        '4종 품절 · 10분마다 확인 중'""")

rep("""        '사이트 답변만 조용히 기다려요',
        '12-01 2주차 점검 중이에요',
        '전화 없이 진행할게요 💗'""",
    """        '사이트 답변만 조용히 기다려요',
        '12-02 08:03 점검도 ‘보기’예요',
        '전화 없이 진행할게요 💗'""")

# ── 우편함 시드 대화 ────────────────────────────────────────────
rep("['kkungi', '다실님, 5개 파트 오늘 다 돌았어요. 이제 여기서 한 번에 이야기해요 🐰', 0],",
    "['kkungi', '다실님, 12-02 아침 브리핑 준비됐어요 🐰 오늘도 5개 파트 다 돌려요', 0],")
rep("['ruby', '체험단 140건 정리 끝! 카카오 92 · 네이버 28 · 무신사 20이에요. 오늘 발표 4건은 미당첨, 내일 8건 기다려요 🌸', 7],",
    "['ruby', '체험단 140건 정리 끝! 카카오 92 · 네이버 28 · 무신사 20이에요. 오늘 카카오 8건, 08:50엔 선정중이었어요 🌸', 7],")
rep("['owl', '807일 연속 스트릭 갱신! 리그는 3,518 XP로 1위예요 🥇', 42],",
    "['owl', '808일 연속 스트릭 갱신! 리그는 3,631 XP로 1위예요 🥇', 42],")
rep("['toomi', '키링 4종 전 옵션 품절이에요. 10분마다 보고 있고, 블프 타임세일은 12-02·03 15시예요 🧸', 47],",
    "['toomi', '키링 4종 전 옵션 품절이에요. 10분 감시 정상이고, 블프 타임세일은 오늘 15시예요 🧸', 47],")
rep("['heart', '1372 건은 아직 처리중이에요. 전화는 안 하고 사이트 답변만 보고 있어요 💗', 53],",
    "['heart', '1372는 08:03 점검도 ‘보기’ 상태예요. 전화는 안 하고 사이트 답변만 보고 있어요 💗', 53],")

# ── 자동 답글 문구 ──────────────────────────────────────────────
rep("'스트릭은 807일째! 끊기지 않게 챙길게요',",
    "'스트릭은 808일째! 끊기지 않게 챙길게요',")
rep("'블프 2주차는 오늘 15시부터예요!',",
    "'블프 타임세일은 오늘 15시부터예요!',")
rep("'12-01까지 점검하고, 그 뒤 중재 결과 기다리면 돼요'",
    "'12-02 08:03 점검도 변동 없어요. 중재 결과 기다리면 돼요'")

# ── 푸터 기준 시각 (모두 12.02 09:00) ───────────────────────────
rep('2026.12.01 19:00 기준', '2026.12.02 09:00 기준', count=None)

# ── 적용 ────────────────────────────────────────────────────────
fail = []
for old, new, count in edits:
    n = html.count(old)
    if count is not None and n != count:
        fail.append((old[:80], n, count))
        continue
    if n == 0:
        fail.append((old[:80], 0, count))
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
for probe in ["3,518", "2,959", "807일", "1/5", "18,088", "Benjamin", "12.01 19:00", "D-4", "오늘 발표 4건"]:
    print("leftover %r: %d" % (probe, html.count(probe)))
