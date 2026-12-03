#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-04 03:20 기준 실시간 최신화 (다실 오피스)"""
import io, sys

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

orig = html
edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.03 19:00</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.04 03:20</div>')

rep("var STATUS_VER = '20261203_1900';",
    "var STATUS_VER = '20261204_0320';")

# ── 오피스 히어로 칩 ──────────────────────────────────────────────
rep('<span class="chip p"><i></i>리그 1위 · 5,232 XP</span>',
    '<span class="chip p"><i></i>리그 1위 · 5,437 XP</span>')
rep('<span class="chip a"><i></i>소비자원 접수 · 내일 11건 발표</span>',
    '<span class="chip a"><i></i>오늘 카카오 10건 · 아누아 15:00</span>')

# ── 오늘 브리핑 · 날씨 · 미세먼지 ─────────────────────────────────
rep('<div class="eyebrow">오늘 브리핑 · 12.03 THU</div>\n          <div class="head-note">19:00 기준</div>',
    '<div class="eyebrow">오늘 브리핑 · 12.04 FRI</div>\n          <div class="head-note">03:20 기준</div>')

rep('<div class="v">10<small>℃</small></div>',
    '<div class="v">2<small>℃</small></div>')
rep('<div class="m">이슬비 · 최고 12℃ · 최저 4℃<br>정오 무렵부터 맑아져요</div>',
    '<div class="m">맑음 · 최고 10℃ · 최저 2℃<br>낮엔 구름 조금 · 일몰 17:13</div>')
rep('<div class="m">PM10 23 · PM2.5 16 µg/m³<br>08:00 송파구 측정 · 보통</div>',
    '<div class="m">PM10 38 · PM2.5 27 µg/m³<br>03:00 송파구 측정 · 보통</div>')

rep('🐯 <b>오늘의 운세</b> · 1998년생 호랑이띠 · <b>삼합의 날</b><br>표현과 여유의 기운이 좋은 날이에요. 대인관계와 아이디어가 잘 풀리는 흐름이에요.',
    '🐯 <b>오늘의 운세</b> · 1998년생 호랑이띠 · <b>정리의 날</b><br>새벽에 정리한 일이 낮에 결실로 이어져요. 무리하지 말고 하나씩 마무리하기 좋은 날이에요.')

# ── 지도 범례 · ROOM INDEX ───────────────────────────────────────
rep('<span>5개 방 · 12.03 저녁 기준</span>',
    '<span>5개 방 · 12.04 새벽 기준</span>')

rep('<span class="desc">카카오 92 · 네이버 28 · 무신사 20</span>',
    '<span class="desc">카카오 92 · 네이버 모집 17 · 무신사 333 확인</span>')
rep('<span class="desc">809일 연속 · 리그 1위 5,232 XP (+1,616)</span>',
    '<span class="desc">810일 연속 · 리그 1위 5,437 XP (+1,321)</span>')
rep('<span class="desc">키링 4종 품절 · 10분 감시 가동 중</span>',
    '<span class="desc">키링 4종 품절 · 블프 12-04 23:59까지</span>')
rep('<span class="desc">소비자원 피해구제 접수 완료 · 신문고 1AA-****</span>',
    '<span class="desc">1372 답변 완료 · 소비자원 검토중 · 신문고 접수</span>')

# ── 체험단 · 오늘 발표 카드 ──────────────────────────────────────
rep('<div class="eyebrow" style="color:#B37E7A">오늘 발표 · 카카오 8건</div>',
    '<div class="eyebrow" style="color:#B37E7A">오늘 발표 · 카카오 10건</div>')
rep('<div class="head-note" style="color:#B37E7A">전부 미당첨</div>',
    '<div class="head-note" style="color:#B37E7A">발표 대기</div>')
rep('<p class="big">코토나 · 에이쁘 · 이에르로르 · 에이센트</p>',
    '<p class="big">카카오 10건 · 네이버 아누아 15:00</p>')
rep('<p class="sub">롤케이크 · EMIS 파우치 · 무드 스위치 팔레트 · 네이버 후르디아/닥터시드<br>오늘 발표 모두 미당첨 · 내일(12-04) 카카오 10건 · 네이버 아누아 1건 발표</p>',
    '<p class="sub">어제(12-03) 발표분은 모두 미당첨이었어요<br>오늘 카카오 10건 · 네이버 아누아 1건 발표 · 무신사는 오늘 마감 1건</p>')
rep('<span>내일 12-04 총 11건 발표</span>',
    '<span>낮 12시에 한 번 더 확인</span>')

# ── 카카오 phead ─────────────────────────────────────────────────
rep('<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>오늘 92건 · 12시 이후 신규 0건 · 오늘 3건 미당첨 · 내일 10건 발표</p>',
    '<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 92건 · 어제 3건 미당첨 · 오늘 10건 발표 · 당첨 0 유지</p>')

# ── 카카오 접수 카드 note ────────────────────────────────────────
rep('내일은 일곱빛깔 롤케이크 · EMIS 파우치 · 무드 스위치 3건이 발표돼요.',
    '오늘은 카카오 10건이 발표돼요 · 알림톡으로 확인해요.')

# ── 카카오 타임라인 (오늘 = 12-04) ───────────────────────────────
rep('''<div class="tl-item on">
              <div class="d">12-02</div><div class="line"></div>
              <div class="c">코토나 · 에이쁘 · 이에르로르 외 8건 미당첨<span>오늘 발표 8건 전부 미당첨 · 당첨 0 유지</span></div>
            </div>''',
    '''<div class="tl-item">
              <div class="d">12-02</div><div class="line"></div>
              <div class="c">코토나 · 에이쁘 · 이에르로르 외 8건 미당첨<span>12-02 발표 8건 전부 미당첨 · 당첨 0 유지</span></div>
            </div>''')

rep('''<div class="c">일곱빛깔 롤케이크 · EMIS 파우치 · 무드 스위치<span>3건 · 내일 발표 · 알림톡 확인</span></div>''',
    '''<div class="c">일곱빛깔 롤케이크 · EMIS 파우치 · 무드 스위치<span>12-03 발표분 · 알림톡 확인</span></div>''')

rep('''<div class="tl-item">
              <div class="d">12-04</div><div class="line"></div>
              <div class="c">진저브레드 립 마스크 · 어린쑥 팩폼 · 글레이즈 립세럼<span>3건 · 예정보다 먼저 미당첨으로 게시됐어요</span></div>
            </div>''',
    '''<div class="tl-item on">
              <div class="d">12-04</div><div class="line"></div>
              <div class="c">카카오 10건 발표<span>오늘 · 진저브레드·어린쑥·글레이즈 3건은 미리 미당첨 게시</span></div>
            </div>''')

# ── 네이버 phead ─────────────────────────────────────────────────
rep('남성용 제외 · 오늘 후르디아·닥터시드(별도) 미당첨 · 내일 아누아 15:00 발표',
    '남성용 제외 · 모집 중 17건 · 오늘 15:00 아누아 1건 발표')

# ── 닥터시드 후기 (마감 12-13 · D-9) ─────────────────────────────
rep('<div class="eyebrow" style="color:#B37E7A">후기 작성 · D-3</div>',
    '<div class="eyebrow" style="color:#B37E7A">후기 작성 · D-9</div>')
rep('<div class="head-note" style="color:#B37E7A">12-05까지</div>',
    '<div class="head-note" style="color:#B37E7A">12-13까지</div>')
rep('<div class="dday">D-3</div>', '<div class="dday">D-9</div>')
rep('<p class="sub">12-01 17:30 배송완료 · 구매확정 전<br>12-05까지 스마트스토어 리뷰 + 인스타 <span class="mono">@d********</span></p>',
    '<p class="sub">12-01 17:30 배송완료 · 구매확정 전<br>12-13까지 스마트스토어 리뷰 + 인스타 태그</p>')
rep('''            <span>사진 5장 · 100자 이상</span>
            <span>@dr.seed_official 태그</span>
          </div>''',
    '''            <span>네이버 사진 3장+ · 100자+</span>
            <span>인스타 사진 5장+ · 해시태그 10개</span>
          </div>
          <p class="note">문안은 셋톡 방에서 확정 완료 · <b>@dr.seed_official</b> 팔로우 + 공동작업자 태그 필수.</p>''')

# ── 네이버 타임라인 (오늘 = 12-04 아누아) ────────────────────────
rep('''<div class="tl-item on">
              <div class="d">12-02</div><div class="line"></div>
              <div class="c">닥터올가 · 닥터펩티 2건 미당첨<span>오늘 발표 3건 모두 미당첨 확정</span></div>
            </div>''',
    '''<div class="tl-item">
              <div class="d">12-02</div><div class="line"></div>
              <div class="c">닥터올가 · 닥터펩티 2건 미당첨<span>12-02 발표분 미당첨 확정</span></div>
            </div>''')

rep('''<div class="tl-item">
              <div class="d">12-04</div><div class="line"></div>
              <div class="c">아누아 다크스팟 세럼 마스크<span>15:00 발표 · 후기 12-13까지</span></div>
            </div>''',
    '''<div class="tl-item on">
              <div class="d">12-04</div><div class="line"></div>
              <div class="c">아누아 다크스팟 세럼 마스크<span>오늘 15:00 발표 · 후기 12-13까지</span></div>
            </div>''')

# ── 무신사 ───────────────────────────────────────────────────────
rep('@꿍나 담당(09·12·19시) · 웹 403(Cloudflare) 계속 · @루나가 233건 수집분 전달',
    '@꿍나 담당(09·12·19시) · 전체 333건 확인 · 웹 403(Cloudflare) 계속')
rep('아래 건수는 마지막으로 확인된 11-25 기준 · 기록 확인분 20건이에요.<br>무신사 신규 목록은 @꿍나가 직접 읽어 09·12·19시에 정리해 전달해요.',
    '기록 확인분 20건 · 12-03 19:01 @꿍나가 전체 333건을 훑었어요.<br>신규 목록은 09·12·19시에 정리해 전달해요.')

rep('<div class="head-note">11-30 마감</div>', '<div class="head-note">오늘 12-04 마감</div>')
rep('<div class="t">아이엠제이 아몬드 체인 팔찌</div>',
    '<div class="t">오 블러 크림 블러시 5종</div>')
rep('<div class="s">이벤트 <span class="mono">50501</span> · FREE 단일 · 앱 전용</div>',
    '<div class="s">12-04 23:59 마감 · 오늘 하루 남았어요</div>')
rep('<div class="when"><span class="tag n">마감</span></div>',
    '<div class="when"><span class="tag a">D-0</span></div>')
rep('앱 전용 캠페인은 폰에서 직접 신청해요 · 팔찌(50501)는 11-30 마감됐고 앱에서 상태를 확인해 주세요.',
    '오늘 마감은 이 1건이에요 · 마감 전에 한 번 확인해 주세요.')

# ── 듀오링고 ─────────────────────────────────────────────────────
rep('<div class="n">808<small>일</small></div>', '<div class="n">810<small>일</small></div>')
rep('<span class="chip g"><i></i>보석 18,129</span>', '<span class="chip g"><i></i>보석 18,134</span>')
rep('<div class="xp">5,232<small>XP</small></div>', '<div class="xp">5,437<small>XP</small></div>')
rep('''<div class="nm">jaclin vats</div>
              <div class="bar"><i style="width:69%"></i></div>
            </div>
            <div class="xp">3,616<small>-1,616</small></div>''',
    '''<div class="nm">jaclin vats</div>
              <div class="bar"><i style="width:76%"></i></div>
            </div>
            <div class="xp">4,116<small>-1,321</small></div>''')
rep('''<div class="nm">onur</div>
              <div class="bar"><i style="width:59%"></i></div>
            </div>
            <div class="xp">3,108<small>-2,124</small></div>''',
    '''<div class="nm">Pieter Bakarbessy</div>
              <div class="bar"><i style="width:61%"></i></div>
            </div>
            <div class="xp">3,328<small>-2,109</small></div>''')
rep('12-03 18:17 리더보드에서 2위 jaclin vats와 +1,616점 차로 1위예요.',
    '12-04 03:34 리더보드에서 2위 jaclin vats와 +1,321점 차로 1위예요.')

rep('<div class="nm">섹션 8 · 유닛 122 통과 · 다음 123</div>',
    '<div class="nm">섹션 8 · 유닛 124 레슨 진행</div>')
rep('유닛 122 통과 · 다음은 유닛 123이에요 · 점프 테스트는 +50 XP에 하트를 쓰지 않아요.<br>하트가 5/5로 가득 차 있어 안정적으로 유지 중이에요.',
    '유닛 124 ‘우주 탐사 영상에 대해 말하기’ 레슨 완료 · 다음은 스토리 ‘空飛ぶカメラ’.<br>점프 테스트 없이 일반 레슨으로 차근차근 진행해요 · 하트 5/5 유지.')
rep('무료 계정 · 하트 5/5 · 보석 18,129개 · 12-03 18:17 기준',
    '무료 계정 · 하트 5/5 · 보석 18,134개 · 12-04 03:34 기준')

# ── 위버스 ───────────────────────────────────────────────────────
rep('10분 감시 정상(실패 0회) · 12-03 19:00 점검도 품절 · 재입고 시 즉시 결제 후 알려드려요.',
    '10분 감시 정상 · 12-04 03:14 점검도 품절 · 재입고 시 즉시 결제 후 알려드려요.')
rep('<div class="head-note">12.03 19:00</div>', '<div class="head-note">12.03 19:00 확인</div>')
rep('<div class="head-note" style="color:#B37E7A">내일 12:00 라스트</div>',
    '<div class="head-note" style="color:#B37E7A">오늘 12:00 라스트</div>')
rep('<p class="sub">오늘 12-03 15:00~16:00 2주차 마지막 타임세일 · 행사 12-04 23:59까지 · 라스트 세일 12-04 12:00<br>구매 가능 18종 · 품절 10종 유지 (Name Tag 등)</p>',
    '<p class="sub">행사는 오늘 12-04 23:59까지 · 라스트 세일은 오늘 12:00 시작<br>구매 가능 18종 · 품절 10종 유지 (Name Tag 등) · 12-03 19:00 확인</p>')

# ── 1372 ─────────────────────────────────────────────────────────
rep('<h2>사건 <b>2026-062****</b><br>답변 기다리는 중</h2>',
    '<h2>사건 <b>2026-062****</b><br>답변 완료 · 조정 불성립</h2>')
rep('<span class="chip a"><i></i>피해처리 진행중</span>',
    '<span class="chip a"><i></i>1372 답변 완료 15:06</span>')
rep('<span class="chip">전화 없이 사이트 답변만</span>',
    '<span class="chip">소비자원 피해구제 접수</span>')
rep('<div class="head-note">12-03 08:02 점검 · 변동 없음</div>',
    '<div class="head-note">12-03 15:06 답변 완료</div>')

rep('''<div class="tl-item on">
            <div class="d">12-02</div><div class="line"></div>
            <div class="c">08:02 점검 · ‘보기’ 상태<span>변동 없음 · 오늘 09:30 전산이관 전화 확인 예정</span></div>
          </div>''',
    '''<div class="tl-item">
            <div class="d">12-02</div><div class="line"></div>
            <div class="c">08:02 점검 · ‘보기’ 상태<span>변동 없음 · 12-03 전산이관 전화 확인</span></div>
          </div>
          <div class="tl-item on">
            <div class="d">12-03</div><div class="line"></div>
            <div class="c">답변 완료 15:06 · 조정 불성립<span>위버스 일본 법인 주장 · 환불 불가 → 소비자원 피해구제 안내</span></div>
          </div>''')

rep('<div class="head-note" style="color:#B37E7A">1시간마다 재확인</div>',
    '<div class="head-note" style="color:#B37E7A">신청서 검토중</div>')
rep('<p class="big">1372와 별도로 직접 신청이 필요해요</p>',
    '<p class="big">한국소비자원 접수 완료 · 검토중</p>')
rep('1372 상담은 중재 결과를 기다리는 중이고, 한국소비자원 피해구제는 별도 접수라 상담이력까지 함께 봐야 해요.<br>1시간마다 상담이력과 접수 상태를 다시 확인하고 새 답변이 오면 알려드려요.',
    '12-03 오후 접수 완료 · 담당자 배정까지 약 2.5~3개월 걸려요.<br>배정 알림톡이 오면 통합 증빙 PDF(<span class="mono">downloads/위버스_증빙자료_통합.pdf</span>)를 제출하고, 2027-01-15경 오는 상품은 미개봉으로 보관해요.')

rep('상세 페이지는 보안문자가 있어 직접 확인이 필요할 때 알려드려요.<br>@뮤즈가 08:00·16:00 목록 점검을 이어가요 · 12-02 08:03도 ‘보기’ 확인.',
    '1372는 답변이 끝나 소비자원 진행 상황만 확인해요.<br>@뮤즈가 08:00·16:00 점검을 이어가요 · 국민신문고 답변도 함께 봐요.')

# ── 국민신문고 카드 (소비자원 카드 뒤에 삽입) ─────────────────────
rep('''<div class="card">
        <div class="card-head">
          <div class="eyebrow">점검 일정</div>
          <div class="head-note">12-01부터 @뮤즈</div>
        </div>''',
    '''<div class="card">
        <div class="card-head">
          <div class="eyebrow">국민신문고 민원</div>
          <div class="head-note">답변 대기</div>
        </div>
        <div class="rows">
          <div class="row">
            <i class="dot a"></i>
            <div class="body">
              <div class="t">KCA 이용불편 민원 <span class="tag g">접수 완료</span></div>
              <div class="s">접수번호 <span class="mono">1AA-2612-*******</span> · 12-03 접수 · 답변 대기</div>
            </div>
            <div class="when">대기</div>
          </div>
        </div>
        <p class="note">답변이 오면 소비자원 진행 상황과 함께 정리해 알려드려요.</p>
      </div>

      <div class="card">
        <div class="card-head">
          <div class="eyebrow">점검 일정</div>
          <div class="head-note">12-01부터 @뮤즈</div>
        </div>''')

# ── 메모 탭 · 여행 칩 + 카드 ─────────────────────────────────────
rep('<span class="chip p"><i></i>1372 08·16시</span>',
    '<span class="chip p"><i></i>1372 08·16시</span>\n          <span class="chip"><i></i>일본 여행 D-5</span>')

rep('''      <p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.03 09:00 기준</p>
    </section>
    <!-- ══════════ 💌 우편함 ══════════ -->''',
    '''      <div class="card">
        <div class="card-head">
          <div class="eyebrow">12월 일본 여행 · 12/09~12</div>
          <div class="head-note">D-5</div>
        </div>
        <div class="rows">
          <div class="row">
            <i class="dot g"></i>
            <div class="body">
              <div class="t">항공 4구간 확정</div>
              <div class="s">출국 인천 T2 <span class="mono">OZ118</span> · 귀국 인천 T1 <span class="mono">ZE616</span></div>
            </div>
            <div class="when"><span class="tag g">확정</span></div>
          </div>
          <div class="row">
            <i class="dot a"></i>
            <div class="body">
              <div class="t">삿포로 갈색 부츠</div>
              <div class="s">까발로 CA078 · 슈펜 · 플로리다 비교 중</div>
            </div>
            <div class="when">선택 대기</div>
          </div>
          <div class="row">
            <i class="dot a"></i>
            <div class="body">
              <div class="t">숙소 · eSIM</div>
              <div class="s">간사이공항 · 삿포로 · 오사카 / 도시락이심 vs 나무커머스</div>
            </div>
            <div class="when">선택 대기</div>
          </div>
        </div>
        <p class="note">출발이 5일 남았어요 · 정하시면 바로 예약까지 챙길게요.</p>
      </div>

      <p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.03 09:00 기준</p>
    </section>
    <!-- ══════════ 💌 우편함 ══════════ -->''')

# ── 우편함 · 셋톡 요약 ───────────────────────────────────────────
rep('<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-03 09:00 기준</small></div>\n          <ul>',
    '''<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-04 03:20 기준</small></div>
          <ul>
            <li><b>12-04 새벽 정비</b> — 정기 브리핑은 셋톡 방이 아니라 <b>각자 1:1 톡방</b>으로, 루나 <b>09·11·19시</b> / 꿍나 <b>09·12·19시</b> / 뮤즈 <b>09·16시</b>로 다시 공지했어요</li>
            <li><b>닥터시드 후기</b> — 마감 <b>12-13(일)</b>, 인스타 <b>@dr.seed_official</b> 팔로우+태그 · 사진 5장+ · 해시태그 10개, 네이버 사진 3장+ · 100자+ · 문안 확정 완료</li>''')

# ── 우편함 비서 대사 · 말풍선 · 씨드 메시지 ──────────────────────
rep("'다실님, 12-03 아침 브리핑 올렸어요 🐰'",
    "'다실님, 12-04 새벽 현황 올렸어요 🐰'")
rep("'오늘은 카카오 3건 · 네이버 2건 발표예요!'",
    "'오늘 카카오 10건 · 아누아 15시 발표예요!'")
rep("'오늘 코토나·에이쁘·이에르로르 8건 발표 기다려요'",
    "'어제 8건은 모두 미당첨 · 오늘 10건 발표 기다려요'")
rep("'리그 1위 4,772 XP · +1,586 차!'",
    "'리그 1위 5,437 XP · +1,321 차!'")
rep("'809일 스트릭 오늘도 갱신 🔥'",
    "'810일 스트릭 오늘도 갱신 🔥'")
rep("'블프 타임세일은 오늘 15시예요!'",
    "'블프 라스트 세일은 오늘 12시예요!'")
rep("'09:30에 1372 전산이관 전화 확인해요'",
    "'1372는 답변 완료 · 소비자원 검토중이에요'")
rep("'⚖️ 1372 점검 대기 중'", "'⚖️ 소비자원 검토 대기 중'")

rep("'스트릭은 809일째! 끊기지 않게 챙길게요'",
    "'스트릭은 810일째! 끊기지 않게 챙길게요'")
rep("'12-02 08:03 점검도 변동 없어요. 중재 결과 기다리면 돼요'",
    "'1372 답변은 끝났고, 소비자원 신청서 검토중이에요'")
rep("'블프 타임세일은 오늘 15시부터예요!'",
    "'블프 라스트 세일은 오늘 12시부터예요!'")

rep("'다실님, 12-03 아침 브리핑 준비됐어요 🐰 오늘도 5개 파트 다 돌려요'",
    "'다실님, 12-04 새벽 현황 준비됐어요 🐰 오늘도 5개 파트 다 돌려요'")
rep("'체험단 140건 정리 끝! 카카오 92 · 네이버 28 · 무신사 20이에요. 오늘은 카카오 3건·네이버 2건 발표일이에요 🌸'",
    "'체험단 140건 정리 끝! 카카오 92 · 네이버 28 · 무신사 20이에요. 오늘은 카카오 10건·네이버 아누아 1건 발표일이에요 🌸'")
rep("'809일 연속 스트릭 갱신! 리그는 4,772 XP로 1위예요 🥇'",
    "'810일 연속 스트릭 갱신! 리그는 5,437 XP로 1위예요 🥇'")
rep("'키링 4종 전 옵션 품절이에요. 10분 감시 정상이고, 블프 타임세일은 오늘 15시예요 🧸'",
    "'키링 4종 전 옵션 품절이에요. 10분 감시 정상이고, 블프 라스트 세일은 오늘 12시예요 🧸'")
rep("'08:02 점검도 ‘보기’ 상태예요. 오늘 09:30에 1372 전산이관 전화 확인을 할 예정이에요 💗'",
    "'1372 답변은 12-03 15:06에 끝났어요. 소비자원은 신청서 검토중이에요 💗'")

# ── 기준 시각 일괄 ───────────────────────────────────────────────
rep('2026.12.03 09:00 기준', '2026.12.04 03:20 기준', None)

# ── 적용 ─────────────────────────────────────────────────────────
fail = 0
for old, new, count in edits:
    n = html.count(old)
    if n == 0:
        print("[MISS]", old[:70].replace("\n", " "))
        fail += 1
        continue
    if count is not None and n != count:
        print("[COUNT %d != %d]" % (n, count), old[:70].replace("\n", " "))
        fail += 1
        continue
    html = html.replace(old, new)

if fail:
    print("FAILED edits:", fail)
    sys.exit(1)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("OK edits:", len(edits), "chars:", len(orig), "->", len(html))
