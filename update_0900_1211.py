#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-11 09:00 아침 브리핑 반영
- 스냅샷 06:00 → 09:00 (듀오링고 최신 확인은 06:00 그대로)
- 여행 3일차: 삿포로 체크아웃 → MM114 18:50 신치토세 → 간사이 T2 21:15 → APA 난바 체크인
- 날씨: 삿포로 -4℃ 흐림(최고 0·최저 -7·일몰 15:59·저녁 눈) / 오사카 15℃(최고 17·최저 11·일몰 16:47)
- 체험단: 카카오 127(응모 20·선정 5·미당첨 102·당첨 0) · 후보 345 · 오늘 추천 8종
- 네이버 44(당첨 2·대기 7·미당첨 35) · 오늘 16:00 블랙빈 · 오늘 23:59 썸바이미 마감
- 12-10 발표 3건 전원 미당첨 확정 · 공개 위시 정리 완료(0건)
- 셋톡 다실방 #591~#595 · 듀오링고방 #119~#123
"""
import io
import sys

TARGETS = sys.argv[1:] or ["index.html"]

EDITS = [
    # ── 기준 시각 ────────────────────────────────────────
    ('<div class="snap"><i></i>SNAPSHOT · 12.11 06:00</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.11 09:00</div>', 1),
    ('<span>5개 방 · 12.11 06:00 기준</span>',
     '<span>5개 방 · 12.11 09:00 기준</span>', 1),
    ("var STATUS_VER = '20261211_0600';",
     "var STATUS_VER = '20261211_0900';", 1),
    ('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.10 19:00 기준</p>',
     '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.11 09:00 기준</p>', 3),
    ('<p class="foot" style="margin-top:4px">체험단실 · 카카오 · 네이버 · 무신사 칸 분리<br>2026.12.10 19:00 기준</p>',
     '<p class="foot" style="margin-top:4px">체험단실 · 카카오 · 네이버 · 무신사 칸 분리<br>2026.12.11 09:00 기준</p>', 1),

    # ── 히어로 칩 ────────────────────────────────────────
    ('<span class="chip a"><i></i>오늘 발표 3건 전원 미당첨</span>',
     '<span class="chip a"><i></i>오늘 발표 2건 · 결과 대기</span>', 1),

    # ── 오늘 브리핑 카드 ─────────────────────────────────
    ('<div class="eyebrow">오늘 브리핑 · 12.10 THU</div>',
     '<div class="eyebrow">오늘 브리핑 · 12.11 FRI</div>', 1),
    ('''          <div class="stat">
            <div class="k">삿포로 날씨 · 여행 2일차</div>
            <div class="v">-5<small>℃</small></div>
            <div class="m">눈 · 체감 -5℃ · 일몰 15:59<br>최고 -3℃ · 최저 -8℃ · 09시부터 눈(44%) · 눈길 조심</div>
          </div>
          <div class="stat">
            <div class="k">서울 방이동</div>
            <div class="v">3<small>℃</small></div>
            <div class="m">비 · 체감 1℃ · 강수 100%<br>최고 5℃ · 최저 3℃ · 미세먼지 좋음(PM10 3 / PM2.5 1)</div>
          </div>''',
     '''          <div class="stat">
            <div class="k">삿포로 날씨 · 체크아웃 전</div>
            <div class="v">-4<small>℃</small></div>
            <div class="m">흐림 · 체감 -4℃ · 일몰 15:59<br>최고 0℃ · 최저 -7℃ · 저녁부터 눈(20시 30%) · 눈길 조심</div>
          </div>
          <div class="stat">
            <div class="k">오사카 날씨 · 도착 밤</div>
            <div class="v">15<small>℃</small></div>
            <div class="m">맑음 · 체감 15℃ · 일몰 16:47<br>최고 17℃ · 최저 11℃ · 이슬비 80% · 삿포로와 19℃ 차</div>
          </div>''', 1),
    ('<p class="sub" style="margin-top:12px">🐯 <b>오늘의 운세</b> · 1998년생 호랑이띠 · 사수자리<br><b>호랑이띠 91점</b> — 무오(戊午)일 삼합이라 도와줄 사람이 먼저 다가오는 날, 혼자보다 사람을 통해 풀려요 · <b>사수자리 85점</b> — 서서히 운이 열리는 하루, 삿포로에서 서두르지 말고 눈을 즐기면 좋아요.</p>\n        <div class="kv">\n          <span>행운색 짙은 파랑</span>\n          <span>행운 숫자 6</span>\n          <span>행운 방향 북쪽</span>\n        </div>',
     '<p class="sub" style="margin-top:12px">🧳 <b>오늘 동선</b> · 일본 여행 3일차<br><b>란도르 체크아웃</b> → <b>18:50 MM114</b> 신치토세 → 간사이 T2 21:15 → <b>APA 난바 에키마에 타워 체크인</b>. 삿포로 -4℃에서 오사카 15℃로 내려오니 겉옷을 겹쳐 입고, T2 심야 도착 뒤 난바까지 막차 시간을 미리 확인해 두세요.</p>\n        <div class="kv">\n          <span>MM114 18:50 → 21:15</span>\n          <span>간사이 T2 → 난바</span>\n          <span>오사카 15℃</span>\n        </div>', 1),

    # ── 방 색인 ─────────────────────────────────────────
    ('<span class="desc">카카오 127 · 네이버 44 · 무신사 20 · 후보 334</span>',
     '<span class="desc">카카오 127 · 네이버 44 · 무신사 20 · 후보 345</span>', 1),

    # ── 체험단 히어로 ───────────────────────────────────
    ('<h2>체험단 누적 <b>127건</b><br>모집중 후보 <b>334건</b></h2>',
     '<h2>체험단 누적 <b>127건</b><br>모집중 후보 <b>345건</b></h2>', 1),
    ('<span class="pm">응모중 22 · 선정중 3<br>미당첨 102 · 당첨 0</span>',
     '<span class="pm">응모중 20 · 선정중 5<br>미당첨 102 · 당첨 0</span>', 1),

    # ── 오늘 발표 카드 ──────────────────────────────────
    ('''          <div class="eyebrow" style="color:#B37E7A">오늘 발표 · 12-10</div>
          <div class="head-note" style="color:#B37E7A">18:48 확인</div>
        </div>
        <p class="big">오늘 발표 3건 <b>전원 미당첨</b></p>
        <p class="sub">카카오 춘식이 온열 장패드(그린) · 하트 손난로 보조배터리(크롬실버)와 네이버 로이어 클렌징폼이 모두 <b>미당첨</b>으로 확정됐어요 · 새 당첨 0건<br>카카오 미당첨 2건은 <b>공개 위시에서도 삭제 완료</b> · 내일(12-11)은 카카오 톤28 1건과 네이버 블랙빈 비건 샴푸(16:00) 결과가 나와요</p>
        <div class="kv">
          <span>카카오 누적 127건 · 응모중 22 · 선정중 3 · 미당첨 102</span>
          <span>네이버 44건 · 당첨 2 · 대기 7 · 미당첨 35</span>
        </div>''',
     '''          <div class="eyebrow" style="color:#B37E7A">오늘 발표 · 12-11</div>
          <div class="head-note" style="color:#B37E7A">08:38 확인</div>
        </div>
        <p class="big">오늘 발표 2건 <b>결과 대기</b></p>
        <p class="sub">카카오 톤28 퍼퓸 헤어 에센스 미스트(다마스크장미향 생로제)는 <b>선정중</b>이라 결과가 아직 안 떴고, 네이버 블랙빈 비건 샴푸는 <b>16:00</b> 발표예요<br>어제(12-10) 카카오 2건(춘식이 온열 장패드·하트 손난로)과 네이버 로이어는 <b>전원 미당첨</b> 확정 · 공개 위시 정리도 끝나 <b>남은 0건</b>이에요</p>
        <div class="kv">
          <span>카카오 누적 127건 · 응모중 20 · 선정중 5 · 미당첨 102</span>
          <span>네이버 44건 · 당첨 2 · 대기 7 · 미당첨 35</span>
        </div>''', 1),

    # ── 카카오 헤더 ─────────────────────────────────────
    ('<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 127건 · 응모중 22 · 선정중 3 · 미당첨 102 · 당첨 0</p>',
     '<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 127건 · 응모중 20 · 선정중 5 · 미당첨 102 · 당첨 0</p>', 1),

    # ── 카카오 후보 카드 머리 ───────────────────────────
    ('''            <div class="eyebrow">오늘 08:00 신규 · 취향 7종</div>
            <div class="head-note">후보 334건 · 4건 접수</div>''',
     '''            <div class="eyebrow">오늘 08:45 추천 · 8종</div>
            <div class="head-note">후보 345건 · 어제 4건 접수</div>''', 1),

    # ── 최근 접수 완료 카드 ─────────────────────────────
    ('''            <div class="eyebrow">최근 접수 완료 · 4건</div>
            <div class="head-note">12.01 접수</div>''',
     '''            <div class="eyebrow">최근 접수 완료 · 4건</div>
            <div class="head-note">12-10 접수</div>''', 1),
    ('''          <div class="rows">
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">코토나 <span class="tag p">아이보리</span> <span class="tag g">신규</span></div>
                <div class="s">12-01 접수 · 12-02 발표 · 미당첨</div>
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
                <div class="s">12-01 접수 · 12-09 미당첨</div>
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
          <p class="note">4건 모두 5만 원 미만 · 발표일은 알림톡으로 확인해요.<br>11-30 접수분(퍼리키·마스마룰즈·러쉬·애프터블로우 외)은 12-07~12-09에 결과가 나와 모두 미당첨이었어요.<br>12-04 13건·12-07 10건·12-08 9건·12-09 7건·12-10 2건까지 모두 미당첨 · 다음은 12-11 톤28 1건이에요.</p>''',
     '''          <div class="rows">
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">쿠오카 와일드피치 립 글로스 세트</div>
                <div class="s">12-10 접수 · 22,100원 · 발표 12-22 · 후기 2027-01-08</div>
              </div>
              <div class="when">12-22</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">정샘물 핑크 에디션 피팅 미스트 듀오</div>
                <div class="s">12-10 접수 · 35,200원 · 발표 12-18 · 후기 2027-01-06</div>
              </div>
              <div class="when">12-18</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">톤28 퍼퓸 헤어 에센스 미스트 듀오 <span class="tag p">생로제+데튤립</span></div>
                <div class="s">12-10 접수 · 33,150원 · 열린 옵션 1종 · 발표 12-22 · 후기 2027-01-08</div>
              </div>
              <div class="when">12-22</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">쿠오카 와일드피치 헤어&amp;바디미스트 세트</div>
                <div class="s">12-10 접수 · 25,300원 · 발표 12-22 · 후기 2027-01-08</div>
              </div>
              <div class="when">12-22</div>
            </div>
          </div>
          <p class="note">4건 모두 5만 원 미만 · 발표일은 알림톡으로 확인해요.<br>12-10 밤에 춘식이 온열 장패드·하트 손난로 2건이 <b>미당첨</b>으로 확정됐고, 다음은 <b>오늘 12-11 톤28 1건</b>이에요.<br>이어서 12-14 4건·12-15 3건·12-16 5건·12-18 2건·12-22 3건 발표가 있어요.</p>''', 1),

    # ── 카카오 타임라인 ─────────────────────────────────
    ('''            <div class="tl-item on">
              <div class="d">12-10</div><div class="line"></div>
              <div class="c">춘식이 온열 장패드 · 하트 손난로 <b>전원 미당첨</b><span>18:48 조회 · 둘 다 LOSE · 공개 위시 삭제까지 완료</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-11</div><div class="line"></div>
              <div class="c">톤28 퍼퓸 헤어 에센스 미스트<span>선정중 · 발표 12-11 · 한율 2건·티오유 귀걸이는 12-09 조기 미당첨</span></div>
            </div>''',
     '''            <div class="tl-item">
              <div class="d">12-10</div><div class="line"></div>
              <div class="c">춘식이 온열 장패드 · 하트 손난로 <b>전원 미당첨</b><span>18:48 조회 · 둘 다 LOSE · 공개 위시 삭제까지 완료</span></div>
            </div>
            <div class="tl-item on">
              <div class="d">12-11</div><div class="line"></div>
              <div class="c">톤28 퍼퓸 헤어 에센스 미스트 <b>결과 미게시</b><span>08:38 확인 · 선정중 유지 · 한율 2건·티오유 귀걸이는 12-09 조기 미당첨</span></div>
            </div>''', 1),

    # ── 네이버 헤더 ─────────────────────────────────────
    ('<p class="crit">무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · MY 44행(중복 표시 포함 · 당첨 2 · 대기 7 · 미당첨 35) · 내일 16시 블랙빈 1건</p>',
     '<p class="crit">무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · MY 44행(중복 표시 포함 · 당첨 2 · 대기 7 · 미당첨 35) · 오늘 16시 블랙빈 1건</p>', 1),
    ('<div class="dday">D-3</div>', '<div class="dday">D-2</div>', 1),

    # ── 네이버 타임라인 ─────────────────────────────────
    ('''            <div class="tl-item on">
              <div class="d">12-10</div><div class="line"></div>
              <div class="c">로이어 블루 펩타이드 딥 클렌징폼 <b>미당첨</b><span>18:00 발표 · 50명 모집 · 내 접수 2행 모두 LOSE</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-11</div><div class="line"></div>
              <div class="c">블랙빈 비건 샴푸<span>16:00 발표 · 12-11 · 결과 나오면 알려드려요</span></div>
            </div>''',
     '''            <div class="tl-item">
              <div class="d">12-10</div><div class="line"></div>
              <div class="c">로이어 블루 펩타이드 딥 클렌징폼 <b>미당첨</b><span>18:00 발표 · 50명 모집 · 내 접수 2행 모두 LOSE</span></div>
            </div>
            <div class="tl-item on">
              <div class="d">12-11</div><div class="line"></div>
              <div class="c">블랙빈 비건 샴푸 <b>결과 미게시</b><span>08:40 확인 · 16:00 발표 · 결과 나오면 알려드려요</span></div>
            </div>''', 1),

    # ── 네이버 마감 임박 카드 ───────────────────────────
    ('''            <div class="eyebrow">마감 임박</div>
            <div class="head-note">12-09 신규 · 여유</div>''',
     '''            <div class="eyebrow">마감 임박</div>
            <div class="head-note">오늘 23:59 · 여유</div>''', 1),

    # ── 무신사 헤더 ─────────────────────────────────────
    ('@꿍나 담당(09·12·19시) · 12-06 19:02 새 건 0 · 웹 403 계속',
     '@꿍나 담당(09·12·19시) · 12-10 19:05 새 건 0 · 웹 403 계속', 1),

    # ── 1372 ────────────────────────────────────────────
    ('<div class="head-note">12-10 저녁 점검</div>',
     '<div class="head-note">12-11 08:00 점검</div>', 1),
    ('<div class="head-note">@뮤즈 12-10 10:22 · 변동 없음</div>',
     '<div class="head-note">@뮤즈 12-11 08:00 · 변동 없음</div>', 1),

    # ── 메모 · 여행 칩 ──────────────────────────────────
    ('<span class="chip"><i></i>일본 여행 2일차</span>',
     '<span class="chip"><i></i>일본 여행 3일차</span>', 1),

    # ── 셋톡 다실 방 ────────────────────────────────────
    ('<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-10 19:00 기준 · #588~#592</small></div>\n          <ul>\n            <li><b>@꿍나</b> — 무신사 <b>09:05 새 건 1개</b> 확인 → 12:05 확인 <b>새 건 0개</b> (#588·#589)</li>\n            <li><b>@뮤즈</b> — 1372 처리완료 유지 · 소비자원 <b>등록대기</b> · KB 1차 이의제기 진행 · 오늘 <b>특이사항 없음</b>(10:22 재확인) (#591·#592)</li>\n            <li><b>@꿍이</b> — 19시 저녁 브리핑 전 점검 요청 · 카카오 <b>127건</b>(응모 22·선정 3·미당첨 102) 정리 · 오늘 <b>1·2·4·7번 4건 접수</b> (#590)</li>\n          </ul>',
     '<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-11 09:00 기준 · #591~#595</small></div>\n          <ul>\n            <li><b>밤사이 새 글 없음</b> — #591~#595 모두 12-10 저녁 글 · 마지막은 #595</li>\n            <li><b>@뮤즈</b> — 1372 처리완료(12-03 15:06) 유지 · 소비자원 <b>등록대기</b>·담당자 배정 전 · KB 1차 이의제기 진행 · <b>변동 없음</b> (#591·#592·#594)</li>\n            <li><b>@루나</b> — 네이버 모집중 <b>11건</b> · 오늘 신규 0·종료 1 · 마감 임박 12-11 썸바이미, 12-12 5건 (#593)</li>\n            <li><b>@꿍나</b> — 무신사 19:05 확인 <b>새 건 0개</b> (#595)</li>\n            <li><b>@꿍이</b> — 12-11 아침 점검: 카카오 127건(응모 20·선정 5·미당첨 102) · 톤28 1건 대기 · 네이버 블랙빈 16시 · 후보 345건</li>\n          </ul>', 1),

    # ── 셋톡 듀오링고방 ─────────────────────────────────
    ('<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span><small>2026-12-10 19:00 기준 · #116~#122</small></div>\n          <ul>\n            <li><b>@꿍나</b> — 1위 추격 추가 학습은 다실 님 <b>1:1 창 승인 대기</b> · 승인 전에는 시작하지 않아요 (#120)</li>\n            <li><b>@큐</b> — 12:05 영어 <b>복습 +8 XP</b>(정답률 94%·오답 1개 교정) · 새 스토리 로딩 실패로 신규 진도는 없었어요 (#122)</li>\n            <li><b>@꿍이</b> — 점프 테스트(+50 XP)·직접 입력 팁 공유 · 09:00 기준 4위 2,879 XP, 1위와 -6,496점 (#117)</li>\n          </ul>',
     '<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span><small>2026-12-11 09:00 기준 · #119~#123</small></div>\n          <ul>\n            <li><b>@꿍나</b> — 1위 추격 추가 학습은 다실 님 <b>1:1 창 승인 대기</b> · 승인 전에는 시작하지 않아요 (#120)</li>\n            <li><b>@큐</b> — 12:05 영어 <b>복습 +8 XP</b>(정답률 94%·오답 1개 교정) · 새 스토리 로딩 실패로 신규 진도는 없었어요 (#122)</li>\n            <li><b>@큐</b> — 19:05 영어 <b>새 진도 없음</b> · 계정 전체 73,798 XP(12:05 대비 +18) (#123)</li>\n            <li><b>@꿍이</b> — 06:00 기준 <b>5위 2,940 XP</b> · 1위와 -6,456점 · 리그 마감 12-13 19:00</li>\n          </ul>', 1),

    # ── 우편함 캐릭터 대사 ──────────────────────────────
    ("""        '다실님, 12-10 저녁 브리핑 올렸어요 🐰',
        '오늘 발표 3건 전원 미당첨 · 내일은 톤28·블랙빈이에요',
        '브리핑은 1:1 톡방으로 09·12·19시에 챙겨요'""",
     """        '다실님, 12-11 아침 브리핑 올렸어요 🐰',
        '오늘은 톤28 1건·블랙빈 16시 결과 대기예요',
        '저녁엔 삿포로에서 오사카로 이동해요'""", 1),
    ("""        '오늘 카카오 2 · 네이버 1도 전원 미당첨이었어요',
        '카카오 127 · 네이버 44 · 무신사 20 🌸',
        '오늘 1·2·4·7번 4건 접수 완료 · 후보 334건'""",
     """        '어제 발표 3건은 전원 미당첨이었어요',
        '카카오 127 · 네이버 44 · 무신사 20 🌸',
        '오늘 추천 8종 골라 뒀어요 · 후보 345건'""", 1),
    ("""        ['kkungi', '다실님, 12-10 아침 브리핑 준비됐어요 🐰 오늘은 삿포로 2일차예요', 0],
        ['ruby', '체험단 누적 127건 · 오늘 4건 접수 완료! 오늘 발표 3건은 전원 미당첨이었어요 🌸', 7],""",
     """        ['kkungi', '다실님, 12-11 아침 브리핑 준비됐어요 🐰 오늘은 삿포로에서 오사카로 이동해요', 0],
        ['ruby', '체험단 누적 127건 · 오늘 추천 8종 골랐어요! 오늘 발표 2건은 결과 대기예요 🌸', 7],""", 1),
]

NEW_CAND_ROWS = '''          <div class="rows">
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">수플린 고당도 제주직송 레드향 2kg <span class="tag g">오늘 신규</span></div>
                <div class="s">25,900원 · 5명 모집(606 신청) · 모집 12-11~12-18 · 발표 12-23 · 후기 2027-01-12</div>
              </div>
              <div class="when">12-23</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">삼공방 십원 카드케이스 키링 <span class="tag g">경쟁률 86 최저</span></div>
                <div class="s">16,000원 · 50명 모집(4,313 신청) · 12-12 마감 · 발표 12-16 · 후기 2027-01-02</div>
              </div>
              <div class="when">12-12</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">이에르로르 인피니트 하트 (W) 귀걸이</div>
                <div class="s">49,000원 · 5명 모집(6,353 신청) · 12-12 마감 · 발표 12-16 · 후기 2027-01-02</div>
              </div>
              <div class="when">12-12</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">로이드 3mm 골든볼 14K 소원 반지 7종</div>
                <div class="s">29,900원 · 5명 모집(6,858 신청) · 12-12 마감 · 발표 12-16 · 후기 2027-01-02</div>
              </div>
              <div class="when">12-12</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">오하입 케라틴 트리트먼트 헤어팩</div>
                <div class="s">24,800원 · 5명 모집(8,126 신청) · 12-12 마감 · 발표 12-16 · 후기 2027-01-02</div>
              </div>
              <div class="when">12-12</div>
            </div>
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">카카올라 생초콜릿 4종</div>
                <div class="s">16,900원 · 40명 모집(10,284 신청 · 경쟁 257) · 12-12 마감 · 발표 12-16</div>
              </div>
              <div class="when">12-12</div>
            </div>
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">디바테일 네잎클로버 소원 팔찌 <span class="tag a">오늘 마감</span></div>
                <div class="s">14,900원 · 5명 모집(6,152 신청) · 12-11 23:59 마감 · 발표 12-14 · 후기 12-30</div>
              </div>
              <div class="when"><span class="tag a">오늘</span></div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">유리아쥬 스틱레브르 립케어&amp;컬러 듀오</div>
                <div class="s">22,900원 · 10명 모집(8,943 신청) · 12-13 마감 · 발표 12-16 · 후기 2027-01-02</div>
              </div>
              <div class="when">12-13</div>
            </div>
          </div>'''

NEW_CAND_NOTE = '''<p class="note">공개 목록 <b>470건 전수</b>에서 판매중지·품절 2 · 49,990원 이상 59 · 남성/키즈 · 기신청 127건을 빼고 후보 <b>345건</b>이에요 · 12-10 09:00 이후 새 캠페인은 수플린 레드향 <b>1건</b>이고 나머지 7건은 그전에 올라온 모집중 건이에요.<br>1번은 오늘 신규, 7번은 <b>오늘 23:59 마감</b>이에요. 어제 추천했던 마크니 머플러·미학 워시·주디앤 잠옷 3건은 아직 모집중(12-17 마감)이에요 — 신청할 번호만 알려 주세요.</p>'''

NEW_NAVER_DEADLINE_ROWS = '''          <div class="rows">
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">썸바이미 레티놀 레티날 퍼밍 바디크림 200ml <span class="tag a">오늘 23:59 마감</span></div>
                <div class="s">13,860원 · 30명 모집(신청 84명) · 발표 12-14 12:00 · 스토어 알림받기 필수 · 얼굴/바디 컷 포토리뷰 + SNS</div>
              </div>
              <div class="when"><span class="tag a">오늘</span></div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">쥬스투클렌즈 무료체험 <span class="tag p">핑크·로즈</span></div>
                <div class="s">수분·톤업 선크림 / PDRN 앰플·크림 · 300명 모집(신청 5명) · 12-16 23:59 마감 · 발표 12-21 17:00</div>
              </div>
              <div class="when">12-16</div>
            </div>
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">네이버 12-11 발표 1건</div>
                <div class="s">블랙빈 비건 샴푸 · 16:00 발표 · 대기 7건 중 첫 건이에요</div>
              </div>
              <div class="when"><span class="tag a">오늘</span></div>
            </div>
          </div>
          <p class="note">오늘 23:59 썸바이미가 오늘의 마지막 마감이에요 · 아직 <b>미신청</b>이라 신청할지 알려 주세요.<br>16시 블랙빈 발표 → 12-14 제이엠솔루션 2건·산다화 리포좀·메종 드 위미에르 → 12-15·12-17 아베아 2건이에요.<br>쥬스투클렌즈는 12-16 23:59까지 모집(300명)이라 여행 다녀와서 정해도 돼요.</p>'''

NEW_TRIP = '''<div class="card">
        <div class="card-head">
          <div class="eyebrow">12월 일본 여행 · 12/09~12</div>
          <div class="head-note">여행 3일차 · 삿포로 → 오사카</div>
        </div>
        <div class="rows">
          <div class="row">
            <i class="dot g"></i>
            <div class="body">
              <div class="t">오늘 삿포로 체크아웃</div>
              <div class="s">란도르 레지던스 삿포로 스위트 · 체크아웃 후 짐 보관처 확인</div>
            </div>
            <div class="when"><span class="tag g">오늘</span></div>
          </div>
          <div class="row">
            <i class="dot a"></i>
            <div class="body">
              <div class="t">오늘 신치토세 → 간사이</div>
              <div class="s"><span class="mono">MM114</span> 18:50 → 21:15 · 간사이 <b>T2</b> 도착 · 예약 <span class="mono">RTCF32</span></div>
            </div>
            <div class="when">12-11</div>
          </div>
          <div class="row">
            <i class="dot g"></i>
            <div class="body">
              <div class="t">오늘 밤 오사카 숙소</div>
              <div class="s">APA 호텔&amp;리조트 오사카 난바 에키마에 타워 · 12/11~12 1박 · 21:15 도착 뒤 체크인</div>
            </div>
            <div class="when"><span class="tag g">체크인</span></div>
          </div>
          <div class="row">
            <i class="dot g"></i>
            <div class="body">
              <div class="t">내일 귀국</div>
              <div class="s"><span class="mono">ZE616</span> 간사이 T1 12:55 → 인천 T1 14:55</div>
            </div>
            <div class="when">12-12</div>
          </div>
        </div>
        <p class="note">삿포로는 <b>-4℃ 흐림</b>이고 저녁부터 눈이 와요(일몰 15:59). 오사카는 <b>15℃</b>로 내려오면 19℃ 가까이 따뜻해지니 겉옷을 겹쳐 입으세요.<br>간사이 <b>T2</b> 21:15 도착은 심야라 난바까지 전철 막차 시간을 미리 확인해 두고, <span class="mono">MM114</span>가 <b>탑승객 1명분</b>인 점도 예약 메일에서 한 번 더 볼게요.</p>
      </div>'''


def patch(html):
    for old, new, count in EDITS:
        found = html.count(old)
        if found != count:
            raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:120]))
        html = html.replace(old, new, count)

    # 카카오 오늘 추천 rows 블록
    start = html.find('<div class="rows">\n            <div class="row">\n              <i class="dot g"></i>\n              <div class="body">\n                <div class="t">쿠오카 [단독/홀리데이]')
    if start < 0:
        raise SystemExit("[MISS] 후보 rows 시작")
    end = html.find('<p class="note">공개 목록', start)
    if end < 0:
        raise SystemExit("[MISS] 후보 note 시작")
    html = html[:start] + NEW_CAND_ROWS + "\n          " + html[end:]

    # 후보 note 문단
    s = html.find('<p class="note">공개 목록')
    e = html.find('</p>', s) + len('</p>')
    html = html[:s] + NEW_CAND_NOTE + html[e:]

    # 네이버 마감 임박 rows + note
    s = html.find('<div class="rows">\n            <div class="row">\n              <i class="dot g"></i>\n              <div class="body">\n                <div class="t">쥬스투클렌즈 무료체험')
    if s < 0:
        raise SystemExit("[MISS] 네이버 마감 rows 시작")
    e = html.find('<p class="foot">네이버는 0원 무료체험만 담아요', s)
    if e < 0:
        raise SystemExit("[MISS] 네이버 마감 끝")
    html = html[:s] + NEW_NAVER_DEADLINE_ROWS + "\n        </div>\n\n        " + html[e:]

    # 메모 · 여행 카드 통째 교체
    idx = html.find('<div class="eyebrow">12월 일본 여행 · 12/09~12</div>')
    if idx < 0:
        raise SystemExit("[MISS] 여행 카드")
    card_start = html.rindex('<div class="card">', 0, idx)
    card_end = html.find('\n\n      <p class="foot">', card_start)
    if card_end < 0:
        raise SystemExit("[MISS] 여행 카드 끝")
    html = html[:card_start] + NEW_TRIP + html[card_end:]

    # 들여쓰기 정리
    html = html.replace('                    <div class="rows">', '          <div class="rows">')
    return html


for path in TARGETS:
    with io.open(path, encoding="utf-8") as f:
        html = f.read()
    html = patch(html)
    with io.open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("OK", path)
