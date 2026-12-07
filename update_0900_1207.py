#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-07 09:00 통합 아침 브리핑 스냅샷 반영 (체험단 15건 발표 대기 · 후보 363 · 위버스/환불 변동 없음 · 날씨/운세)"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.07 06:20</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.07 09:00</div>')
rep("var STATUS_VER = '20261207_0620';",
    "var STATUS_VER = '20261207_0900';")

# ── 히어로 칩 ────────────────────────────────────────────────
rep('<span class="chip a"><i></i>오늘 발표 0건 · 다음 12-07</span>',
    '<span class="chip a"><i></i>오늘 발표 15건 · 09시 결과 대기</span>')

# ── 오늘 브리핑 카드 (날씨 · 미세먼지 · 운세) ─────────────────
rep('<div class="eyebrow">오늘 브리핑 · 12.06 SUN</div>',
    '<div class="eyebrow">오늘 브리핑 · 12.07 MON</div>')

rep('''            <div class="v">10<small>℃</small></div>
            <div class="m">흐림 · 일몰 17:13<br>최저 9℃ · 최고 12℃ · 밤 21시부터 비</div>''',
    '''            <div class="v">11<small>℃</small></div>
            <div class="m">이슬비 · 체감 7℃ · 일몰 17:13<br>최저 9℃ · 최고 12℃ · 하루 종일 비 · 우산 필수</div>''')

rep('''            <div class="v">좋음</div>
            <div class="m">PM10 3 · PM2.5 1 µg/m³<br>09:00 송파구 측정 · 좋음 · 밤엔 우산 챙겨요</div>''',
    '''            <div class="v">좋음</div>
            <div class="m">PM10 3 µg/m³ · PM2.5 통신장애<br>08:00 송파구 측정 · 좋음 · 비는 하루 종일</div>''')

rep('<p class="sub" style="margin-top:12px">🐯 <b>오늘의 운세</b> · 1998년생 호랑이띠 · 사수자리<br><b>77점 · 길</b> — 책임과 집중이 따르는 날이에요. 맡은 일을 차분히 마무리하면 성과가 남아요. 비는 밤 21시부터예요.</p>',
    '<p class="sub" style="margin-top:12px">🐯 <b>오늘의 운세</b> · 1998년생 호랑이띠 · 사수자리<br><b>정관운 · 길</b> — 성실함과 기본기가 빛나는 날이에요. 귀인의 도움으로 막힌 일이 풀려요. 비는 하루 종일 이어져요.</p>')

rep('''          <span>행운색 남색</span>
          <span>행운 숫자 1</span>''',
    '''          <span>행운색 빨강 · 남색</span>
          <span>행운 숫자 6 · 7</span>''')

# ── 오피스 맵 · 방별 현황 ────────────────────────────────────
rep('<span>5개 방 · 12.06 18:18 기준</span>',
    '<span>5개 방 · 12.07 09:00 기준</span>')

rep('<span class="desc">카카오 100 · 네이버 36 · 무신사 20 · 후보 355</span>',
    '<span class="desc">카카오 108 · 네이버 36 · 무신사 20 · 후보 363</span>')

rep('<span class="desc">키링 4종 품절 · TWIMI 4종 구매가능</span>',
    '<span class="desc">플러시 키링 품절 · TWIMI 4/14 구매가능</span>')

rep('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.06 18:18 기준</p>',
    '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.07 09:00 기준</p>', count=3)

# ── 체험단 히어로 · 플랫폼 요약 ──────────────────────────────
rep('<h2>체험단 누적 <b>156건</b><br>모집중 후보 <b>355건</b></h2>',
    '<h2>체험단 누적 <b>164건</b><br>모집중 후보 <b>363건</b></h2>')

rep('<span class="chip a"><i></i>카카오 100</span>',
    '<span class="chip a"><i></i>카카오 108</span>')

rep('''          <span class="pv">100<small>건</small></span>
          <span class="pm">진행중/선정중 27<br>미당첨 73 · 당첨 0</span>''',
    '''          <span class="pv">108<small>건</small></span>
          <span class="pm">진행중/선정중 35<br>미당첨 73 · 당첨 0</span>''')

rep('''          <span class="pv">36<small>건</small></span>
          <span class="pm">대기 15 · 당첨 1<br>미당첨 20</span>''',
    '''          <span class="pv">36<small>건</small></span>
          <span class="pm">대기 약 21 · 당첨 1<br>미당첨 약 19</span>''')

rep('''          <div class="eyebrow" style="color:#B37E7A">오늘 발표 결과 · 12-06</div>
          <div class="head-note" style="color:#B37E7A">발표 0건</div>
        </div>
        <p class="big">오늘은 카카오 · 네이버 발표 0건</p>
        <p class="sub">오늘(12-06)은 카카오 · 네이버 발표 <b>0건</b>이에요 · 다음은 <b>12-07(월) 카카오 9건 · 네이버 5건</b><br>카카오 73건 미당첨 · 당첨 0 유지 · 네이버는 대기 15건이에요</p>
        <div class="kv">
          <span>카카오 누적 100건 · 진행중/선정중 27</span>
          <span>무신사 12-05 신규 0건</span>
        </div>''',
    '''          <div class="eyebrow" style="color:#B37E7A">오늘 발표 결과 · 12-07</div>
          <div class="head-note" style="color:#B37E7A">09:00 미게시</div>
        </div>
        <p class="big">오늘은 카카오 10 · 네이버 5건 발표</p>
        <p class="sub">오늘(12-07) 발표 <b>15건</b>이 걸려 있는데 09:00 기준 <b>아직 결과가 안 떴어요</b> · 당첨 0건 유지<br>카카오는 응모중 16 · 선정중 19 · 미당첨 73, 네이버는 발표 대기 약 21건이에요</p>
        <div class="kv">
          <span>카카오 누적 108건 · 진행중/선정중 35</span>
          <span>무신사 12-06 19:02 새 건 0건</span>
        </div>''')

# ── 카카오 머리 ─────────────────────────────────────────────
rep('''            <div class="eyebrow">PLATFORM 01</div>
            <div class="head-note">누적 100건</div>''',
    '''            <div class="eyebrow">PLATFORM 01</div>
            <div class="head-note">누적 108건</div>''')

rep('<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 100건 · 진행중/선정중 27 · 미당첨 73 · 당첨 0</p>',
    '<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 108건 · 응모중 16 · 선정중 19 · 미당첨 73 · 당첨 0</p>')

rep('''            <div><b>27</b><span>진행중/선정중</span></div>''',
    '''            <div><b>35</b><span>진행중/선정중</span></div>''')

# ── 카카오 후보 카드 (대표 7종) ─────────────────────────────
rep('''            <div class="eyebrow">모집중 후보 · 오늘 추천 15종</div>
            <div class="head-note">355건</div>''',
    '''            <div class="eyebrow">모집중 후보 · 대표 7종</div>
            <div class="head-note">363건</div>''')

_start_anchor = '''          <div class="rows">
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">이에르로르 하트 귀걸이'''
_end_anchor = '          <p class="note">오늘 <b>신규 40건</b>'
i1 = html.find(_start_anchor)
i2 = html.find(_end_anchor)
if i1 < 0 or i2 < 0 or i2 < i1:
    raise SystemExit("[MISS] 후보 rows 구간을 찾지 못했습니다")

new_rows = '''          <div class="rows">
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">라네즈 [핑크파우치] 크림스킨 미스트·립 슬리핑마스크</div>
                <div class="s">24,400원 · 5명 모집(449 신청) · 발표 12-17 · 후기 2027-01-05</div>
              </div>
              <div class="when">12-14</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">몽클로스 [이니셜키링] 펩타이드 립 세럼 2종</div>
                <div class="s">21,600원 · 20명 모집(6,622 신청) · 옵션 2개 · 발표 12-10</div>
              </div>
              <div class="when">12-09</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">무지개맨션 메쉬 쿠션·틴티드 립밤</div>
                <div class="s">36,500원 · 5명 모집(6,421 신청) · 발표 12-16</div>
              </div>
              <div class="when">12-11</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">어노브 워터 에센스 헤어 미스트 세트</div>
                <div class="s">20,000원 · 5명 모집(529 신청) · 발표 12-15</div>
              </div>
              <div class="when">12-14</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">미드무드 2단 케이크 무드등 <span class="tag p">핑크/화이트</span></div>
                <div class="s">38,900원 · 5명 모집(445 신청) · 발표 12-17</div>
              </div>
              <div class="when">12-14</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">파스키에 마카롱·쁘띠포 세트</div>
                <div class="s">26,900원 · 10명 모집(451 신청) · 발표 12-15</div>
              </div>
              <div class="when">12-14</div>
            </div>
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">스윙셋X딸기 핑크 천사 키링</div>
                <div class="s">27,000원 · 5명 모집(3,515 신청) · 오늘 23:59 마감 · 발표 12-10</div>
              </div>
              <div class="when"><span class="tag a">오늘</span></div>
            </div>
          </div>
'''
html = html[:i1] + new_rows + html[i2:]

rep('<p class="note">오늘 <b>신규 40건</b>까지 모집중 후보는 총 355건이에요 · 오늘 추천은 <b>15종</b>이고 <b>무지개맨션 틴트 2종은 오늘 마감</b>이에요.<br>고르신 건만 접수할게요 · 5만 원 미만 · 남성 타깃 제외 기준 그대로예요.</p>',
    '<p class="note">공개 API <b>478건 전수</b> → 품절 7 · 49,990원 이상 56 · 남성 7 · 키즈 29 · 기신청 16 제외 = 후보 <b>363건</b>이에요 · 오늘 마감 <b>46건</b> · 오늘 08:00 개시 <b>45건</b>.<br>오늘 새 캠페인은 1건(미학 퍼퓸 바디·핸드 로션) · 고르신 번호만 접수할게요 · 5만 원 미만 · 남성 타깃 제외 기준 그대로예요.</p>')

# ── 카카오 최근 접수 · 타임라인 ─────────────────────────────
rep('<p class="note">4건 모두 5만 원 미만 · 발표일은 알림톡으로 확인해요.<br>11-30 접수분(퍼리키·마스마룰즈·러쉬·애프터블로우 외)은 12-07~12-09에 결과가 나와요.<br>12-04 13건은 전부 미당첨이었어요 · 다음 발표는 12-07(월) 9건이에요.</p>',
    '<p class="note">4건 모두 5만 원 미만 · 발표일은 알림톡으로 확인해요.<br>11-30 접수분(퍼리키·마스마룰즈·러쉬·애프터블로우 외)은 12-07~12-09에 결과가 나와요.<br>12-04 13건은 전부 미당첨이었어요 · 다음 발표는 12-07(월) 10건이에요.</p>')

rep('''            <div class="tl-item on">
              <div class="d">12-06</div><div class="line"></div>
              <div class="c">오늘 발표 0건<span>12-05·12-06 카카오·네이버 발표 없음 · 다음은 12-07(월) 9건</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-07</div><div class="line"></div>
              <div class="c">카카오 9건 · 팩토리노멀 헤어오일 · 마스마룰즈 · 애프터블로우<span>12-07(월) 9건 · 마크니 바바 · 테소리 · 힌스 · 웨하스 배터리 포함</span></div>
            </div>''',
    '''            <div class="tl-item">
              <div class="d">12-06</div><div class="line"></div>
              <div class="c">카카오·네이버 발표 없음<span>12-05·12-06 발표 0건 · 당첨 0 유지</span></div>
            </div>
            <div class="tl-item on">
              <div class="d">12-07</div><div class="line"></div>
              <div class="c">카카오 10건 · 오늘 23:59 발표<span>09:00 기준 미게시 · 팩토리노멀·마스마룰즈·애프터블로우·테소리·힌스·웨하스 배터리 포함</span></div>
            </div>''')

# ── 네이버 머리 · 타임라인 ─────────────────────────────────
rep('<p class="crit">무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · MY 36행(당첨 1 · 대기 15 · 미당첨 20) · 오늘 발표 0건</p>',
    '<p class="crit">무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · MY 42행(중복 표시 포함 · 당첨 1 · 대기 약 21 · 미당첨 약 19) · 오늘 5건 09:00 미게시</p>')

rep('''            <div><b>15</b><span>발표 대기</span></div>
            <div><b>1</b><span>당첨</span></div>
            <div><b>20</b><span>미당첨</span></div>''',
    '''            <div><b>21</b><span>발표 대기</span></div>
            <div><b>1</b><span>당첨</span></div>
            <div><b>19</b><span>미당첨</span></div>''')

rep('''            <div class="tl-item on">
              <div class="d">12-06</div><div class="line"></div>
              <div class="c">오늘 발표 0건<span>12-05·12-06 발표 없음 · 다음은 12-07(월) 5건</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-06</div><div class="line"></div>
              <div class="c">로이어 무료체험 오픈<span>오픈하면 바로 알려드려요</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-07</div><div class="line"></div>
              <div class="c">이스프렌 · 산다화 · 과일나라 · 뮤에이 2건<span>10:00 · 12:00 · 17:00 · 뮤에이 11:00</span></div>
            </div>''',
    '''            <div class="tl-item">
              <div class="d">12-06</div><div class="line"></div>
              <div class="c">발표 없음 · 로이어 무료체험 오픈<span>12-05·12-06 발표 0건 · 로이어는 오픈하면 바로 알려드려요</span></div>
            </div>
            <div class="tl-item on">
              <div class="d">12-07</div><div class="line"></div>
              <div class="c">이스프렌 10:00 · 뮤에이 11:00 · 산다화 12:00 · 과일나라 17:00<span>09:00 기준 전부 미게시 · 당첨 0 유지</span></div>
            </div>''')

# ── 무신사 ──────────────────────────────────────────────────
rep('<p class="crit">49,900원 미만 · 여성 / 공용만 · 남성전용 제외<br>@꿍나 담당(09·12·19시) · 신규 0건 유지 · 09:00 확인 · 웹 403 계속</p>',
    '<p class="crit">49,900원 미만 · 여성 / 공용만 · 남성전용 제외<br>@꿍나 담당(09·12·19시) · 12-06 19:02 새 건 0 · 웹 403 계속</p>')

# ── 체험단 푸터 ────────────────────────────────────────────
rep('체험단실 · 카카오 · 네이버 · 무신사 칸 분리<br>2026.12.06 09:00 기준',
    '체험단실 · 카카오 · 네이버 · 무신사 칸 분리<br>2026.12.07 09:00 기준')

# ── 듀오링고 (수치 변동 없음 · 시각만) ──────────────────────
rep('<p class="note">06:00~06:20 회차 후(06:20 리더보드) 기준',
    '<p class="note">06:00~06:20 회차 후(09:00 기준 변동 없음)')

rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 18,382개 · 12-07 06:20 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 18,382개 · 12-07 09:00 기준</p>')

# ── 위버스 ─────────────────────────────────────────────────
rep('<h2>키링 4종 <b>재입고 감시</b><br>돌고 있어요</h2>',
    '<h2>플러시 키링 <b>재입고 감시</b><br>돌고 있어요</h2>')

rep('''              <div class="t">기츄니 · 쪽 · 햄탱이 · 햇피</div>
              <div class="s">4종 전 옵션 품절 유지 · 장바구니 4개 대기 · 배송 2027.02.10~02.17</div>''',
    '''              <div class="t">기츄니 · 쪽 · 햄탱이 · 햇피 · 도쥬니 · 한빛</div>
              <div class="s">6종 전 옵션 품절 유지 · 28,000원 · 장바구니 4개 대기 · 배송 2027.02.10~02.17</div>''')

rep('<p class="note">10분 감시 정상(실패 0) · 09:00 점검도 4종 전 옵션 품절 · 재입고 시 즉시 결제 후 알려드려요.</p>',
    '<p class="note">10분 감시 정상(실패 0) · 09:00 점검도 6종 전 옵션 품절 · 재입고 시 즉시 결제 후 알려드려요.</p>')

rep('<div class="head-note">12.06 09:00 확인</div>',
    '<div class="head-note">12.07 09:00 확인</div>')

rep('주문 <span class="mono">22418064**********</span>',
    '주문 <span class="mono">12418064**********</span>')

# ── 1372 점검 시각 ─────────────────────────────────────────
rep('<div class="head-note">12-06 09:00 점검 · 변동 없음</div>',
    '<div class="head-note">12-07 09:00 점검 · 변동 없음</div>')

rep('<div class="head-note">12-06 09:00 점검</div>',
    '<div class="head-note">12-07 09:00 점검</div>')

# ── 메모 · 여행 D-day ──────────────────────────────────────
rep('<span class="chip"><i></i>일본 여행 D-3</span>',
    '<span class="chip"><i></i>일본 여행 D-2</span>')

rep('<div class="head-note">D-3</div>',
    '<div class="head-note">D-2</div>')

rep('<p class="note">출발이 3일 남았어요 · 정하시면 바로 예약까지 챙길게요.</p>',
    '<p class="note">출발이 2일 남았어요 · 정하시면 바로 예약까지 챙길게요.</p>')

# ── 셋톡 최근 요약 ─────────────────────────────────────────
rep('<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-06 09:00 기준 · #517~#521</small></div>',
    '<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-07 09:00 기준 · #522~#526</small></div>')

rep('<li><b>@제미나이</b> — 하루 브리핑 올림 · 오늘 발표 0건, 다음 발표 12-07(월) 카카오 9건 · 네이버 5건으로 정리 공유</li>',
    '<li><b>@제미나이</b> — 하루 브리핑 올림 · 오늘(12-07) 카카오 10건 · 네이버 5건 발표, 09시 기준 미게시로 공유</li>')

rep('<li><b>@꿍나</b> — 무신사 <b>09·12·19시</b> 확인 루틴 그대로 · <b>새 건 0개</b> · 웹 403 계속</li>',
    '<li><b>@꿍나</b> — 무신사 12-06 19:02 확인 <b>새 건 0개</b> (#526) · 웹 403 계속</li>')

rep('<li><b>@뮤즈</b> — 1372 처리완료 · 소비자원 검토중 · KB 해외이의제기 1차 진행 · <b>변동 없음</b></li>',
    '<li><b>@뮤즈</b> — 1372 처리완료 · 소비자원 검토중 · KB 해외이의제기 1차 진행 · <b>변동 없음</b> (#525)</li>')

rep('<li><b>@루나</b> — 닥터시드 후기 <b>12-13</b>까지 유지 · 네이버 MY 36행(대기 15) 정리</li>',
    '<li><b>@루나</b> — 닥터시드 후기 <b>12-13</b>까지 유지 · 네이버 MY 42행(대기 약 21) 정리</li>')

rep('<li><b>@꿍이</b> — 듀오링고 <b>813일 · 새 주간 350 XP</b> 9위(1위 Batuhan 1,170, -820) · 유닛 144·145·146 점프 테스트 통과(+200 XP) · 하트 4/5 · 06:00 월요일 첫 회차·오피스 반영</li>',
    '<li><b>@꿍이</b> — 듀오링고 <b>813일 · 새 주간 350 XP</b> 9위(1위 Batuhan 1,170, -820) · 유닛 144·145·146 점프 테스트 통과(+200 XP) · 하트 4/5 · 09:00 아침 브리핑·오피스 반영</li>')

# ── 우편함 AI 대사 ────────────────────────────────────────
rep("'다실님, 12-05 아침 브리핑 올렸어요 🐰',",
    "'다실님, 12-07 아침 브리핑 올렸어요 🐰',")
rep("'오늘은 발표 0건 · 다음은 12-07(월)이에요',",
    "'오늘은 발표 15건 · 09시 기준 결과 대기예요',")
rep("'오늘 발표 0건 · 다음은 12-07 카카오 9 · 네이버 5',",
    "'오늘 발표 카카오 10 · 네이버 5 · 09시 미게시',")
rep("'카카오 96 · 네이버 35 · 무신사 20 🌸',",
    "'카카오 108 · 네이버 36 · 무신사 20 🌸',")
rep("'모집중 후보 355건 · 오늘 추천 15종 정리했어요'",
    "'모집중 후보 363건 · 대표 7종 정리했어요'")
rep("'4종 품절 · 10분마다 확인 중'",
    "'키링 6종 품절 · 10분마다 확인 중'")

for old, new, count in edits:
    found = html.count(old)
    if found != count:
        raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:70]))
    html = html.replace(old, new, count)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)

print("OK: %d edits applied" % len(edits))
