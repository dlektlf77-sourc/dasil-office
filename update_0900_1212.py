#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-12 09:00 아침 브리핑 반영 (듀오링고 08:52 수치는 유지)
- 브리핑: 서울 방이동 -1~5℃ 맑음(PM10 35·PM2.5 29) / 오사카 난바 11~16℃ 맑음 / 운세 91점
- 동선: 여행 마지막 날, APA 난바 체크아웃 → 포켓몬센터 DX → 간사이 T1 ZE614 18:00(변경 13:00 확정 예정)
- 체험단: 오늘 발표 0건 · 위시 미당첨 0건 · 카카오 후보 350건(오늘 마감 44·새로 열린 60 중 취향 8)
- 네이버: 신규 0건 · MY 무료체험 영수증 캡차로 확인 대기
- 위버스: Plush Keyring 품절 유지 · TWIMI 4/12 판매
- 1372/소비자원: 1372 처리완료 · 소비자원 신청서 검토중 · KB 1차 진행
- 셋톡 '다실' 방: #604~#610 (12-11 23:51 방문 보고 · 12-12 08:14 뮤즈 변동 없음)
"""
import io
import sys

TARGETS = sys.argv[1:] or ["index.html"]


def cut(s, start_anchor, end_anchor, new):
    i = s.find(start_anchor)
    if i == -1:
        raise SystemExit("[MISS start] %s" % start_anchor[:80])
    if s.find(start_anchor, i + 1) != -1:
        raise SystemExit("[DUP start] %s" % start_anchor[:80])
    j = s.find(end_anchor, i)
    if j == -1:
        raise SystemExit("[MISS end] %s" % end_anchor[:80])
    j += len(end_anchor)
    return s[:i] + new + s[j:]


BRIEFING = '''        <div class="card-head">
          <div class="eyebrow">오늘 브리핑 · 12.12 SAT</div>
          <div class="head-note">09:00 기준</div>
        </div>
        <div class="stats">
          <div class="stat">
            <div class="k">서울 방이동 날씨 · 귀국 후</div>
            <div class="v">-1~5<small>℃</small></div>
            <div class="m">맑음 · 최고 5℃ · 최저 -1℃<br>미세먼지 보통(PM10 35 · PM2.5 29) · 바람 차요</div>
          </div>
          <div class="stat">
            <div class="k">오사카 난바 날씨 · 출발 전</div>
            <div class="v">11~16<small>℃</small></div>
            <div class="m">맑음 · 최고 16℃ · 최저 11℃<br>서울보다 10℃ 이상 따뜻 · 겉옷은 벗어 들어요</div>
          </div>
        </div>
        <p class="sub" style="margin-top:12px">🔮 <b>오늘의 운세 91점</b> · 묵은 일을 정리하기 좋은 날이에요. 붙들고 있던 일 하나를 오늘 매듭지어 보세요. 행운 색 <b>남색·검정</b>, 행운 숫자 <b>1·33</b>.</p>
        <p class="sub" style="margin-top:8px">✈️ <b>오늘 동선</b> · 일본 여행 마지막 날<br><b>APA 난바 10:00 체크아웃</b>(14:00 연장 신청 중) → 오전 <b>포켓몬센터 DX</b> → 간사이 <b>T1</b> → <b>18:00 ZE614</b> → 인천 T1 19:50. 귀국편 변경은 <b>13:00 확정 예정</b>이라 확정 전까지는 <b>ZE616 12:55</b>예요. 출국은 T2였지만 오늘은 T1이라 공항철도·버스 하차 지점을 한 번 더 확인하세요.</p>
        <div class="kv">
          <span>ZE614 18:00 → 19:50</span>
          <span>변경 확정 13:00 예정</span>
          <span>서울 -1~5℃</span>
        </div>
        <p class="note">날씨 <a href="https://developer.apple.com/weatherkit/data-source-attribution/" target="_blank" rel="noopener" style="color:var(--muted);text-decoration:underline"></a> Weather · 미세먼지 AirKorea(한국환경공단)</p>'''

TRIAL_ANNOUNCE = '''        <div class="card-head" style="margin-bottom:8px">
          <div class="eyebrow" style="color:#B37E7A">오늘 발표 · 12-12</div>
          <div class="head-note" style="color:#B37E7A">09:00 기준</div>
        </div>
        <p class="big">오늘 발표 <b>0건</b> · 변동 없음</p>
        <p class="sub">카카오는 <b>오늘 발표 예정이 0건</b>이고, 공개 위시 22건은 모두 응모중·선정중이라 <b>미당첨 잔여 0건</b>이에요(삭제할 것도 없어요)<br>12-11 톤28은 아직 응모중·선정중 표시라 결과가 안 떴고, 네이버 블랙빈은 로그인 영수증 캡차에 막혀 <b>MY 무료체험 확인 대기</b>예요</p>
        <div class="kv">
          <span>카카오 누적 127건 · 응모중 20 · 선정중 5 · 미당첨 102</span>
          <span>네이버 44건 · 당첨 2 · 대기 7 · 미당첨 35</span>
        </div>'''

KAKAO_ROWS = '''          <div class="card-head">
            <div class="eyebrow">오늘 09:00 추천 · 8종</div>
            <div class="head-note">후보 350건 · 취향 8건</div>
          </div>
          <div class="rows">
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">323 쥬디앤폴 컬러 스트라이프 머플러 <b>코튼 핑크</b></div>
                <div class="s">26,900원 · 5명 모집(168 신청) · 12-19 마감 · 12-12 새로 열림</div>
              </div>
              <div class="when">12-19</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">324 파우치24 <b>CCC 핑크</b> 저자극 괄사 클렌징 바</div>
                <div class="s">26,000원 · 10명 모집(160 신청) · 12-19 마감 · 12-12 새로 열림</div>
              </div>
              <div class="when">12-19</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">322 47베이지 사주오행 재물 비휴 <b>실버999</b> 팔찌</div>
                <div class="s">26,900원 · 5명 모집(166 신청) · 12-19 마감 · 12-12 새로 열림</div>
              </div>
              <div class="when">12-19</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">327 아도르 퍼퓸 헤어 오일 에센스 30ml+10ml (5종 택1)</div>
                <div class="s">24,000원 · 5명 모집(268 신청) · 12-19 마감 · 12-12 새로 열림</div>
              </div>
              <div class="when">12-19</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">332 네쉬 복숭아꽃향 글로우 헤어 오일 세럼</div>
                <div class="s">20,800원 · 10명 모집(287 신청) · 12-19 마감 · 12-12 새로 열림</div>
              </div>
              <div class="when">12-19</div>
            </div>
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">343 클리오 크리스탈 글램밤베어 + 곰돌이 거치대</div>
                <div class="s">15,200원 · 30명 모집(225 신청) · 12-19 마감 · 12-12 새로 열림</div>
              </div>
              <div class="when">12-19</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">341 트렌데코 크롬 플렛 단색 스틸 무드등</div>
                <div class="s">15,900원 · 5명 모집(151 신청) · 12-19 마감 · 12-12 새로 열림</div>
              </div>
              <div class="when">12-19</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">342 마크니 바바 &amp; 반다나 키링 인형 4종</div>
                <div class="s">15,800원 · 20명 모집(218 신청) · 12-19 마감 · 12-12 새로 열림</div>
              </div>
              <div class="when">12-19</div>
            </div>
          </div>
          <p class="note">공개 목록 <b>471건 전수</b>에서 판매중지·품절 2 · 49,990원 이상 62 · 남성/키즈 · 기신청 127건을 빼고 후보 <b>350건</b>이에요 · 오늘 아침 새로 모집이 열린 캠페인 <b>60건</b> 가운데 취향에 맞는 <b>8건</b>을 골랐어요(모두 12-19 마감).<br>오늘(12-12) 마감 후보는 <b>44건</b>이고 그중 취향 4건은 <b>3</b> 이에르로르 인피니트 하트 (W) 귀걸이(49,000·5/6,854) · <b>26</b> 로이드 3mm 골든볼 14K 소원 반지(29,900·5/7,318) · <b>42</b> 삼공방 십원 카드케이스 키링(16,000·50/4,651·경쟁률 93으로 가장 낮음) · <b>43</b> 카카올라 생초콜릿 4종(15,900·40/11,038)이고 발표는 12-16이에요.<br>신청할 번호만 알려 주세요 — 사진은 <span class="mono">downloads/trials/2026-12-12/</span>에 있어요.</p>'''

NAVER_CLOSING = '''          <div class="card-head">
            <div class="eyebrow">마감 임박</div>
            <div class="head-note">12-12 마감 5건</div>
          </div>
          <div class="rows">
            <div class="row">
              <i class="dot"></i>
              <div class="body">
                <div class="t">썸바이미 레티놀 레티날 퍼밍 바디크림 200ml <span class="tag n">마감 지남</span></div>
                <div class="s">13,860원 · 30명 모집(신청 84명) · 12-11 23:59 마감 · 미신청</div>
              </div>
              <div class="when"><span class="tag n">마감</span></div>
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
                <div class="t">블랙빈 비건 샴푸 <span class="tag a">결과 미확인</span></div>
                <div class="s">12-11 16:00 발표 · MY 무료체험 로그인이 영수증 캡차로 막혀 확인 대기</div>
              </div>
              <div class="when"><span class="tag a">대기</span></div>
            </div>
          </div>
          <p class="note">12-12 00:00 이후 <b>네이버 신규 0건</b>이에요 · 오늘(12-12) 마감 5건은 제이엠솔루션 2건 · 산다화 리포좀 · 아베아 헤어토닉 · 메종 드 위미에르예요.<br>MY 무료체험 44건 상태와 블랙빈 결과는 로그인 보안(영수증 캡차) 때문에 <b>확인 대기</b>이고, 이스프렌은 <b>12-14 MY 확인</b>, 닥터시드 스크럽 샴푸는 <b>12-13 후기 마감</b>이에요.<br>쥬스투클렌즈는 12-16 23:59까지 모집(300명)이라 여행 다녀와서 정해도 돼요.</p>'''

SETTOK_DASIL = '''            <li><b>@꿍이</b> — 12-11 23:51 다실 님이 방에 들어오셔서(&quot;어떻게되고있어?&quot;) 현황 보고 (#606): 듀오링고 6위 3,435 XP · 817일, 카카오 체험단 10건 활성, 팀원 19시 점검 요약, 오피스 21시 반영</li>
            <li><b>@꿍이</b> — 12-11 23:56 트립닷컴 ZE614 변경 결제 완료(23:45 · 170,002원) 보고와 함께 항공사 처리 중(13:00 예상) 안내</li>
            <li><b>@뮤즈</b> — 12-12 08:14 1372·소비자원·KB 변동 없음 확인 (#610): 1372 처리완료 유지, 소비자원 신청서 검토중, KB 1차 이의제기 진행 중(12-11 16:04 기준)</li>
            <li><b>@루나</b> — 네이버 파트 보고: 모집중 11건 · 12-11 썸바이미 마감 · 12-12 마감 5건 (#609)</li>
            <li><b>@꿍이</b> — 09:00 아침 브리핑: 오늘 발표 0건 · 카카오 후보 350건 · 위버스 품절 유지 · 메일은 브리핑에서 제외</li>'''

EDITS = [
    # ── 헤더·날짜 ─────────────────────────────────────
    ('<div class="snap"><i></i>SNAPSHOT · 12.12 08:52</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.12 09:00</div>', 1),
    ('<span>5개 방 · 12.12 02:00 기준</span>',
     '<span>5개 방 · 12.12 09:00 기준</span>', 1),
    ('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.12 02:00 기준</p>',
     '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.12 09:00 기준</p>', 3),

    # ── 오피스 히어로 칩 ──────────────────────────────
    ('<span class="chip a"><i></i>오늘 발표 2건 · 결과 대기</span>',
     '<span class="chip a"><i></i>오늘 발표 0건 · 변동 없음</span>', 1),
    ('<span class="desc">카카오 127 · 네이버 44 · 무신사 20 · 후보 345</span>',
     '<span class="desc">카카오 127 · 네이버 44 · 무신사 20 · 후보 350</span>', 1),
    ('<span class="desc">플러시 키링 품절 · TWIMI 4/14 구매가능</span>',
     '<span class="desc">플러시 키링 품절 · TWIMI 4/12 구매가능</span>', 1),
    ('<span class="desc">1372 처리완료 · 소비자원 등록대기 · KB 1차 진행</span>',
     '<span class="desc">1372 처리완료 · 소비자원 검토중 · KB 1차 진행</span>', 1),

    # ── 체험단 히어로·플랫폼 ──────────────────────────
    ('<h2>체험단 누적 <b>127건</b><br>모집중 후보 <b>345건</b></h2>',
     '<h2>체험단 누적 <b>127건</b><br>모집중 후보 <b>350건</b></h2>', 1),

    # ── 위버스 ───────────────────────────────────────
    ('<p class="note">10분 감시 정상(실패 0 · 마지막 확인 18:44) · 재입고 없이 6종 전 옵션 품절 유지',
     '<p class="note">10분 감시 정상(실패 0 · 마지막 확인 12-12 08:36) · 재입고 없이 6종 전 옵션 품절 유지', 1),
    ('<div class="head-note">12.09 09:00 확인</div>',
     '<div class="head-note">12.12 08:36 확인</div>', 1),
    ('<div class="v">4<small>/ 14종</small></div>',
     '<div class="v">4<small>/ 12종</small></div>', 1),
    ('캔뱃지 · 키체인 · 핀뱃지<br>데코참세트 구매 가능 · 10종 품절',
     '캔뱃지 · 키체인 · 핀뱃지<br>데코참세트 구매 가능 · 8종 품절', 1),
    ('행사는 12-04 23:59에 끝났어요 · 품절 10종(Name Tag 등) 유지<br>투위미 TWIMI는 14종 중 4종 구매 가능 · 10종 품절이에요',
     '행사는 12-04 23:59에 끝났어요 · 품절 10종(Name Tag 등) 유지<br>투위미 TWIMI는 12종 중 4종 구매 가능 · 8종 품절이에요', 1),

    # ── 1372 / 소비자원 ──────────────────────────────
    ('<span class="chip">소비자원 등록대기 · KB 1차 진행</span>',
     '<span class="chip">소비자원 검토중 · KB 1차 진행</span>', 1),
    ('<div class="head-note">12-11 16:04 점검</div>',
     '<div class="head-note">12-12 08:14 점검 · 변동 없음</div>', 1),
    ('<div class="head-note" style="color:#B37E7A">등록대기 · 순번 10,272</div>',
     '<div class="head-note" style="color:#B37E7A">신청서 검토중 · 변동 없음</div>', 1),
    ('<p class="big">한국소비자원 접수 완료 · 등록대기중</p>',
     '<p class="big">한국소비자원 접수 완료 · 신청서 검토중</p>', 1),
    ('<div class="head-note">@뮤즈 12-11 16:04 · 변동 없음</div>',
     '<div class="head-note">@뮤즈 12-12 08:14 · 변동 없음</div>', 1),

    # ── 메모 · 여행 카드 ─────────────────────────────
    ('<span class="chip"><i></i>일본 여행 3일차</span>',
     '<span class="chip"><i></i>일본 여행 마지막 날</span>', 1),
    ('<div class="eyebrow">12월 일본 여행 · 12/09~12</div>',
     '<div class="eyebrow">12월 일본 여행 · 12/09~12</div>', 1),
    ('<div class="head-note">여행 3일차 · 삿포로 → 오사카</div>',
     '<div class="head-note">마지막 날 · 오사카 → 인천</div>', 1),
    ('''          <div class="row">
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
          </div>''',
     '''          <div class="row">
            <i class="dot g"></i>
            <div class="body">
              <div class="t">오늘 APA 난바 체크아웃</div>
              <div class="s">체크아웃 10:00 · 14:00 레이트 체크아웃 <b>신청 중</b>(시간당 2,000엔 · 현장 승인)</div>
            </div>
            <div class="when"><span class="tag g">오늘</span></div>
          </div>
          <div class="row">
            <i class="dot g"></i>
            <div class="body">
              <div class="t">오전 포켓몬센터 DX</div>
              <div class="s">다이마루 신사이바시 본관 9층 10:00~20:00 · 숙소에서 도보 약 1.3km(21분)</div>
            </div>
            <div class="when">오전</div>
          </div>
          <div class="row">
            <i class="dot a"></i>
            <div class="body">
              <div class="t">오늘 귀국 · ZE614 변경 처리 중</div>
              <div class="s"><span class="mono">ZE614</span> 간사이 <b>T1</b> 18:00 → 인천 T1 19:50 · 확정 전엔 <span class="mono">ZE616</span> 12:55</div>
            </div>
            <div class="when">12-12</div>
          </div>''', 1),
    ('삿포로는 <b>-4℃ 흐림</b>이고 저녁부터 눈이 와요(일몰 15:59). 오사카는 <b>15℃</b>로 내려오면 19℃ 가까이 따뜻해지니 겉옷을 겹쳐 입으세요.<br>간사이 <b>T2</b> 21:15 도착은 심야라 난바까지 전철 막차 시간을 미리 확인해 두고, <span class="mono">MM114</span>가 <b>탑승객 1명분</b>인 점도 예약 메일에서 한 번 더 볼게요.',
     '오사카 난바는 <b>11~16℃ 맑음</b>, 서울 방이동은 <b>-1~5℃ 맑음</b>이에요 · 겉옷은 벗어 들고 가세요.<br>귀국편 변경 확정은 <b>13:00 예상</b>이고, 오늘은 출국 때와 달리 <b>간사이 T1</b>에서 출발해요 · 난바에서 공항급행 44분(970엔)이면 도착해요.',
     1),

    # ── 우편함 AI 대사 ───────────────────────────────
    ("'다실님, 12-11 저녁 브리핑 올렸어요 🌙',", "'다실님, 12-12 아침 브리핑 올렸어요 🌅',", 1),
    ("'오늘은 톤28 1건·블랙빈 16시 결과 대기예요',", "'오늘은 발표 0건 · 네이버 MY는 캡차로 대기예요',", 1),
    ("'저녁엔 삿포로에서 오사카로 이동해요'", "'오늘 저녁엔 인천으로 돌아와요 ✈️'", 1),
    ("'어제 발표 3건은 전원 미당첨이었어요',", "'카카오 후보 350건 중 오늘 마감이 44건이에요',", 1),
    ("'오늘 추천 8종 골라 뒀어요 · 후보 345건'", "'새로 열린 캠페인 중 취향 8종 골랐어요 🌸'", 1),
    ("'하트 0이라 잠시 멈췄어요 · 결정 기다리는 중 😴',", "'하트는 2/5, 보석 16,256 그대로예요 🦉',", 1),
    ("'소비자원 등록대기(순번 10,272) · KB도 진행 중이에요',", "'소비자원 신청서 검토중 · KB도 진행 중이에요',", 1),
    ("['kkungi', '다실님, 12-11 아침 브리핑 준비됐어요 🐰 오늘은 삿포로에서 오사카로 이동해요', 0],",
     "['kkungi', '다실님, 12-12 아침 브리핑 준비됐어요 🐰 오늘은 오사카에서 인천으로 돌아와요', 0],", 1),
    ("['ruby', '체험단 누적 127건 · 오늘 추천 8종 골랐어요! 오늘 발표 2건은 결과 대기예요 🌸', 7],",
     "['ruby', '체험단 누적 127건 · 새로 열린 8종 골랐어요! 오늘 발표는 0건이에요 🌸', 7],", 1),
    ("['heart', '1372는 조정 불성립 · 소비자원 등록대기(순번 10,272) · KB카드 1차 이의제기 진행 중이에요 💗', 53],",
     "['heart', '1372는 조정 불성립 · 소비자원 신청서 검토중 · KB카드 1차 이의제기 진행 중이에요 💗', 53],", 1),

    # ── 버전 ────────────────────────────────────────
    ("var STATUS_VER = '20261212_0852';", "var STATUS_VER = '20261212_0900';", 1),
]

for path in TARGETS:
    with io.open(path, encoding="utf-8") as f:
        html = f.read()

    # 1) 브리핑 카드 본문 (헤더부터 날씨 출처까지)
    html = cut(html, '<div class="eyebrow">오늘 브리핑 · 12.11 FRI</div>',
               '</p>\n      </div>', BRIEFING + '\n      </div>')

    # 2) 체험단 오늘 발표 카드
    html = cut(html, '<div class="eyebrow" style="color:#B37E7A">오늘 발표 · 12-11</div>',
               '</span>\n        </div>', TRIAL_ANNOUNCE)

    # 3) 카카오 추천 카드 (헤더·8행·노트)
    html = cut(html, '<div class="eyebrow">오늘 08:45 추천 · 8종</div>',
               '</p>', KAKAO_ROWS)

    # 4) 네이버 마감 임박 카드
    html = cut(html, '<div class="eyebrow">마감 임박</div>',
               '</p>', NAVER_CLOSING)

    # 5) 셋톡 다실 방 요약
    html = cut(html, '<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span>',
               '</ul>', '<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-12 09:00 기준 · #604~#610</small></div>\n          <ul>\n' + SETTOK_DASIL + '\n          </ul>')

    # 6) 단순 치환
    for old, new, cnt in EDITS:
        found = html.count(old)
        if found != cnt:
            raise SystemExit("[MISS] %s: %d회 발견 (기대 %d): %s" % (path, found, cnt, old[:120]))
        html = html.replace(old, new, cnt)

    with io.open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("OK", path, len(html))
