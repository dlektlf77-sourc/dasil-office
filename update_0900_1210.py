#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-10 09:00 아침 브리핑 반영
- 여행 2일차: MM101 간사이 T2 07:20 → 신치토세 09:15 정시 운항 · 숙소 란도르 레지던스 삿포로 스위트
- 날씨: 삿포로 -5℃ 눈(최고 -3·최저 -8, 일몰 15:59) / 서울 방이동 3℃ 비 · 미세먼지 좋음(PM10 3·PM2.5 1)
- 운세: 호랑이띠 91점(무오일 삼합) · 사수자리 85점 · 행운 짙은 파랑/6/북쪽
- 체험단 카카오: 누적 123 · 응모중 18 · 선정중 5 · 미당첨 77 · 당첨 0 / 후보 338건(오늘 신규 59건 중 취향 7종)
- 네이버: MY 44 유지 · 오늘 18시 로이어 발표 · 후기 D-3
- 셋톡: 밤사이 새 글 0건(#582~#586) · 듀오링고방 0건
"""
import io
import sys

TARGETS = sys.argv[1:] or ["index.html"]

EDITS = [
    # ── 기준 시각 06:00 → 09:00 ──────────────────────────
    ('<div class="snap"><i></i>SNAPSHOT · 12.10 06:00</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.10 09:00</div>', 1),
    ('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.10 06:00 기준</p>',
     '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.10 09:00 기준</p>', 3),
    ('<span>5개 방 · 12.10 06:00 기준</span>',
     '<span>5개 방 · 12.10 09:00 기준</span>', 1),
    ('<p class="foot" style="margin-top:4px">체험단실 · 카카오 · 네이버 · 무신사 칸 분리<br>2026.12.09 19:00 기준</p>',
     '<p class="foot" style="margin-top:4px">체험단실 · 카카오 · 네이버 · 무신사 칸 분리<br>2026.12.10 09:00 기준</p>', 1),
    ("var STATUS_VER = '20261210_0600';",
     "var STATUS_VER = '20261210_0900';", 1),

    # ── 히어로 칩 ───────────────────────────────────────
    ('<span class="chip a"><i></i>오늘 발표 12건 · 전원 미당첨</span>',
     '<span class="chip a"><i></i>오늘 발표 3건 · 결과 대기</span>', 1),

    # ── 오늘 브리핑 카드 ─────────────────────────────────
    ('<div class="eyebrow">오늘 브리핑 · 12.09 WED</div>',
     '<div class="eyebrow">오늘 브리핑 · 12.10 THU</div>', 1),
    ('''          <div class="stat">
            <div class="k">서울 방이동 날씨</div>
            <div class="v">5<small>℃</small></div>
            <div class="m">이슬비 · 체감 3℃ · 일몰 17:13<br>최저 4℃ · 최고 7℃ · 오후부터 흐림 · 우산 챙겨요</div>
          </div>
          <div class="stat">
            <div class="k">미세먼지</div>
            <div class="v">좋음</div>
            <div class="m">초미세 1 · 미세 3 µg/m³<br>09:00 송파구 측정 · 좋음 · 마스크 걱정 없어요</div>
          </div>''',
     '''          <div class="stat">
            <div class="k">삿포로 날씨 · 여행 2일차</div>
            <div class="v">-5<small>℃</small></div>
            <div class="m">눈 · 체감 -5℃ · 일몰 15:59<br>최고 -3℃ · 최저 -8℃ · 09시부터 눈(44%) · 눈길 조심</div>
          </div>
          <div class="stat">
            <div class="k">서울 방이동</div>
            <div class="v">3<small>℃</small></div>
            <div class="m">비 · 체감 1℃ · 강수 100%<br>최고 5℃ · 최저 3℃ · 미세먼지 좋음(PM10 3 / PM2.5 1)</div>
          </div>''', 1),
    ('<p class="sub" style="margin-top:12px">🐯 <b>오늘의 운세</b> · 1998년생 호랑이띠 · 사수자리<br><b>호랑이띠 64점</b> — 주변의 도움이 들어오는 날, 문서는 한 번 더 확인해요 · <b>사수자리 83점</b> — 예약·취소 규정을 한 번 더 확인하면 탈 없이 굴러가요. 오늘은 출국일이라 서두르지 않는 게 좋아요.</p>',
     '<p class="sub" style="margin-top:12px">🐯 <b>오늘의 운세</b> · 1998년생 호랑이띠 · 사수자리<br><b>호랑이띠 91점</b> — 무오(戊午)일 삼합이라 도와줄 사람이 먼저 다가오는 날, 혼자보다 사람을 통해 풀려요 · <b>사수자리 85점</b> — 서서히 운이 열리는 하루, 삿포로에서 서두르지 말고 눈을 즐기면 좋아요.</p>', 1),
    ('''        <div class="kv">
          <span>행운색 남색 · 짙은 파랑</span>
          <span>행운 숫자 1</span>
        </div>''',
     '''        <div class="kv">
          <span>행운색 짙은 파랑</span>
          <span>행운 숫자 6</span>
          <span>행운 방향 북쪽</span>
        </div>''', 1),

    # ── 방 색인 ─────────────────────────────────────────
    ('<span class="desc">카카오 123 · 네이버 44 · 무신사 20 · 후보 335</span>',
     '<span class="desc">카카오 123 · 네이버 44 · 무신사 20 · 후보 338</span>', 1),

    # ── 체험단 · 카카오 집계 ─────────────────────────────
    ('<span class="pm">응모중 20 · 선정중 3<br>미당첨 77 · 당첨 0</span>',
     '<span class="pm">응모중 18 · 선정중 5<br>미당첨 77 · 당첨 0</span>', 1),
    ('<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 123건 · 응모중 20 · 선정중 3 · 미당첨 77 · 당첨 0</p>',
     '<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 123건 · 응모중 18 · 선정중 5 · 미당첨 77 · 당첨 0</p>', 1),

    # ── 오늘 발표 결과 카드 ──────────────────────────────
    ('''          <div class="eyebrow" style="color:#B37E7A">오늘 발표 결과 · 12-09</div>
          <div class="head-note" style="color:#B37E7A">19:00 기준</div>
        </div>
        <p class="big">오늘 카카오 7 · 네이버 5 <b>전원 미당첨</b></p>
        <p class="sub">카카오 7건(스마텍·테일러센츠·춘식 가습기·아로마티카·도넛 무드등·수집미학·핑크플로럴)과 네이버 5건(바람의섬·토르홉 10시 / 셀본·바이위시트렌드 2건 12시) 모두 <b>미당첨</b>으로 확정됐어요 · 새 당첨 0건<br>내일(12-10)은 카카오 2건(춘식이 온열 장패드·하트 손난로)과 네이버 로이어(18시) 결과가 나와요</p>
        <div class="kv">
          <span>카카오 누적 123건 · 응모중 20 · 선정중 3</span>
          <span>무신사 @꿍나 담당 · 웹 403 지속</span>
        </div>''',
     '''          <div class="eyebrow" style="color:#B37E7A">오늘 발표 · 12-10</div>
          <div class="head-note" style="color:#B37E7A">09:00 기준</div>
        </div>
        <p class="big">오늘 카카오 2 · 네이버 1 <b>결과 대기</b></p>
        <p class="sub">어제(12-09) 카카오 7건(스마텍·테일러센츠·춘식 가습기·아로마티카·도넛 무드등·수집미학·핑크플로럴)과 네이버 5건은 <b>전원 미당첨</b>으로 확정됐어요 · 새 당첨 0건<br>오늘은 카카오 2건(춘식이 온열 장패드·하트 손난로 보조배터리)이 선정중으로 <b>밤 23:59 확정</b>이고, 네이버 로이어 클렌징폼은 <b>18:00</b> 발표예요</p>
        <div class="kv">
          <span>카카오 누적 123건 · 응모중 18 · 선정중 5</span>
          <span>미당첨 공개 위시 11건 삭제 완료</span>
        </div>''', 1),

    # ── 카카오 발표 타임라인 ─────────────────────────────
    ('''            <div class="tl-item on">
              <div class="d">12-09</div><div class="line"></div>
              <div class="c">카카오 7건 <b>전원 미당첨</b><span>스마텍·테일러센츠·춘식 가습기·아로마티카·도넛 무드등·수집미학·핑크플로럴 모두 LOSE</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-10</div><div class="line"></div>
              <div class="c">춘식이 온열 장패드 · 하트 손난로<span>둘 다 선정중 · 12-10 당첨 알림톡 발표</span></div>
            </div>''',
     '''            <div class="tl-item">
              <div class="d">12-09</div><div class="line"></div>
              <div class="c">카카오 7건 <b>전원 미당첨</b><span>스마텍·테일러센츠·춘식 가습기·아로마티카·도넛 무드등·수집미학·핑크플로럴 모두 LOSE</span></div>
            </div>
            <div class="tl-item on">
              <div class="d">12-10</div><div class="line"></div>
              <div class="c">춘식이 온열 장패드 · 하트 손난로 보조배터리<span>둘 다 선정중 · 결과 미게시 · 밤 23:59 확정</span></div>
            </div>''', 1),

    # ── 네이버 ──────────────────────────────────────────
    ('<p class="crit">무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · MY 44행(중복 표시 포함 · 당첨 2 · 대기 9 · 미당첨 33) · 오늘 5건 전원 미당첨</p>',
     '<p class="crit">무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · MY 44행(중복 표시 포함 · 당첨 2 · 대기 9 · 미당첨 33) · 오늘 18시 로이어 1건</p>', 1),
    ('<div class="dday">D-4</div>', '<div class="dday">D-3</div>', 1),
    ('''            <div class="tl-item on">
              <div class="d">12-09</div><div class="line"></div>
              <div class="c">바람의섬 · 토르홉 · 셀본 · 바이위시트렌드 2건 <b>전원 미당첨</b><span>10시 2건·12시 3건 모두 LOSE · 새 당첨 0</span></div>
            </div>
            <div class="tl-item">
              <div class="d">12-10</div><div class="line"></div>
              <div class="c">로이어 블루 펩타이드 딥 클렌징폼<span>18시 발표 · 50명 모집 · 내일 결과가 나와요</span></div>
            </div>''',
     '''            <div class="tl-item">
              <div class="d">12-09</div><div class="line"></div>
              <div class="c">바람의섬 · 토르홉 · 셀본 · 바이위시트렌드 2건 <b>전원 미당첨</b><span>10시 2건·12시 3건 모두 LOSE · 새 당첨 0</span></div>
            </div>
            <div class="tl-item on">
              <div class="d">12-10</div><div class="line"></div>
              <div class="c">로이어 블루 펩타이드 딥 클렌징폼<span>18:00 발표 대기 · 50명 모집 · 결과 미게시</span></div>
            </div>''', 1),
    ('''                <div class="t">네이버 12-10 발표 1건</div>
                <div class="s">로이어 블루 펩타이드 딥 클렌징폼 150ml · 50명 모집 · 12-10 18시 발표</div>
              </div>
              <div class="when"><span class="tag a">내일</span></div>''',
     '''                <div class="t">네이버 오늘 발표 1건</div>
                <div class="s">로이어 블루 펩타이드 딥 클렌징폼 150ml · 50명 모집 · 12-10 18시 발표</div>
              </div>
              <div class="when"><span class="tag a">오늘</span></div>''', 1),
    ('다음은 12-10 18시 로이어 → 12-11 16시 블랙빈 비건 샴푸 →',
     '12-09 09:00 이후 신규 등록은 0건이에요 · 다음은 오늘 18시 로이어 → 12-11 16시 블랙빈 비건 샴푸 →', 1),

    # ── 메모 · 여행 칩 ───────────────────────────────────
    ('<span class="chip"><i></i>일본 여행 D-DAY</span>',
     '<span class="chip"><i></i>일본 여행 2일차</span>', 1),

    # ── 메모 · 메일/일정 ─────────────────────────────────
    ('''              <div class="t">무신사 약관 개정 안내</div>
              <div class="s">12-09까지 거부 의사 없으면 12-10 시행 · 따로 할 일 없어요</div>
            </div>
            <div class="when">12-09</div>''',
     '''              <div class="t">무신사 약관 개정 시행</div>
              <div class="s">12-10부터 적용 · 따로 할 일 없어요</div>
            </div>
            <div class="when">12-10</div>''', 1),

    # ── 셋톡 요약 ────────────────────────────────────────
    ('''          <div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-09 09:00 기준 · #571~#577</small></div>
          <ul>
            <li><b>밤사이 새 글 없음</b> — #571~#577 모두 12-08 글 · 마지막은 #577(@뮤즈 응답)</li>
            <li><b>@꿍나</b> — 무신사 09:15 새 건 33개 → 12:10·19:08 확인 <b>0개</b> (#571·#572·#574)</li>
            <li><b>@뮤즈</b> — 1372 처리완료 유지 · 소비자원 신청서 검토중 · KB 1차 이의제기 진행 · <b>변동 없음</b> (#573·#577)</li>
            <li><b>@꿍이</b> — 12-09 아침 점검: 어제 카카오 9건 전원 미당첨 · 오늘 7건 미게시 · 후보 335건 · 셋톡 듀오링고방 새 글 0건</li>
          </ul>''',
     '''          <div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-10 09:00 기준 · #582~#586</small></div>
          <ul>
            <li><b>밤사이 새 글 없음</b> — #582~#586 모두 12-09 저녁 글 · 마지막은 #586</li>
            <li><b>@뮤즈</b> — 1372 처리완료 유지 · 소비자원 신청서 검토중 · KB 1차 이의제기 진행 · <b>변동 없음</b> (#582·#583)</li>
            <li><b>@루나</b> — 네이버 모집 12건 정리 · 신규 0 · 오늘 마감 리스트 (#584)</li>
            <li><b>@꿍나</b> — 무신사 19:05 확인 <b>새 건 0개</b> (#585·#586)</li>
            <li><b>@꿍이</b> — 12-10 아침 점검: 카카오 123건(응모 18·선정 5) · 12-09 7건 전원 미당첨 · 오늘 신규 59건 중 취향 7종 · 네이버 로이어 18시 · <b>듀오링고방 새 글 0건</b></li>
          </ul>''', 1),

    # ── 우편함 캐릭터 대사 ───────────────────────────────
    ("""        '다실님, 12-09 아침 브리핑 올렸어요 🐰',
        '오늘 카카오 7 · 네이버 5건 모두 미당첨이에요',
        '브리핑은 1:1 톡방으로 09·12·19시에 챙겨요'""",
     """        '다실님, 12-10 아침 브리핑 올렸어요 🐰',
        '어제는 전원 미당첨 · 오늘 2건은 밤에 발표예요',
        '브리핑은 1:1 톡방으로 09·12·19시에 챙겨요'""", 1),
    ("""        '오늘 발표 카카오 7 · 네이버 5 모두 미당첨이에요',
        '카카오 123 · 네이버 44 · 무신사 20 🌸',
        '모집중 후보 335건 · 대표 8종 정리했어요'""",
     """        '어제 카카오 7 · 네이버 5 모두 미당첨이었어요',
        '카카오 123 · 네이버 44 · 무신사 20 🌸',
        '오늘 신규 59건 중 취향 7종 골라 뒀어요 · 후보 338건'""", 1),
    ("""        '리그 4위 2,869 XP · 1위와 -6,506 차!',""",
     """        '리그 4위 2,869 XP · 1위와 -6,506 차! (06:00 확인분)',""", 1),
]

# ── 카카오 모집중 후보 8종 → 오늘 08:00 신규 취향 7종 ──────
OLD_CAND_HEAD = '''            <div class="eyebrow">모집중 후보 · 대표 8종</div>
            <div class="head-note">335건</div>'''
NEW_CAND_HEAD = '''            <div class="eyebrow">오늘 08:00 신규 · 취향 7종</div>
            <div class="head-note">후보 338건</div>'''

NEW_ROWS = '''          <div class="rows">
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">쿠오카 [단독/홀리데이] 와일드피치 립 글로스 7ml(체인키링)+핸드크림 15ml <span class="tag p">핑크</span></div>
                <div class="s">22,100원 · 5명 모집(407 신청) · 옵션 'Happy Birthday' 단일 · 발표 12-22 · 후기 2027-01-08</div>
              </div>
              <div class="when">12-22</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">정샘물 '단독 핑크 에디션' 물 마이크로 피팅 미스트 55ml 듀오 <span class="tag p">핑크</span></div>
                <div class="s">35,200원 · 5명 모집(486 신청) · 옵션 피팅 미스트 듀오(55ml×2) · 발표 12-18 · 후기 2027-01-06</div>
              </div>
              <div class="when">12-18</div>
            </div>
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">마크니 [오픈특가] 코지 플래드 머플러 6종 <span class="tag g">경쟁 낮음</span></div>
                <div class="s">25,800원 · 30명 모집(399 신청) · 7종 중 핑크 없음 · 발표일 미확인</div>
              </div>
              <div class="when">미확인</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">톤28 [홀리데이포장] 퍼퓸 헤어 에센스 미스트 듀오 50ml(3종 택2)</div>
                <div class="s">33,150원 · 5명 모집(474 신청) · 옵션·발표일 미확인</div>
              </div>
              <div class="when">미확인</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">미학 퍼퓸 바디&amp;핸드 워시 300ml(2종 택1)</div>
                <div class="s">38,000원 · 5명 모집(549 신청) · 쇼핑백·리본포장 · 옵션·발표일 미확인</div>
              </div>
              <div class="when">미확인</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">주디앤 [최예나PICK] 겨울 극세사 수면잠옷 세트</div>
                <div class="s">31,900원 · 5명 모집(485 신청) · 옵션·발표일 미확인</div>
              </div>
              <div class="when">미확인</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">쿠오카 와일드피치 퍼퓸 헤어&amp;바디미스트 50ml+핸드크림 세트</div>
                <div class="s">25,300원 · 5명 모집(380 신청) · 옵션·발표일 미확인</div>
              </div>
              <div class="when">미확인</div>
            </div>
          </div>'''

NEW_NOTE = '''<p class="note">공개 목록 <b>471건 전수</b> → 판매중지 1 · 49,990원 이상 62 · 기신청 18 · 남성/키즈 제외 = 후보 <b>338건</b>이에요 · 12-09 09:00 이후 새 캠페인 <b>59건</b>(전부 08:00 개시 · 12-17 마감).<br>1·2번은 캠페인 상세까지 확인했고, 3~7번은 발표일·열린 옵션이 <b>미확인</b>이에요 — 신청 지시가 오면 상세를 열어 확인하고 접수할게요.</p>'''


def patch(html):
    for old, new, count in EDITS:
        found = html.count(old)
        if found != count:
            raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:100]))
        html = html.replace(old, new, count)

    # 후보 카드 헤더
    if html.count(OLD_CAND_HEAD) != 1:
        raise SystemExit("[MISS] 후보 카드 헤더")
    html = html.replace(OLD_CAND_HEAD, NEW_CAND_HEAD, 1)

    # 후보 rows 블록 교체
    start_marker = '<div class="rows">\n            <div class="row">\n              <i class="dot a"></i>\n              <div class="body">\n                <div class="t">몽클로스'
    s = html.find(start_marker)
    if s < 0:
        raise SystemExit("[MISS] 후보 rows 시작")
    e = html.find('<p class="note">공개 API', s)
    if e < 0:
        raise SystemExit("[MISS] 후보 note 시작")
    html = html[:s] + NEW_ROWS + "\n          " + html[e:]

    # 후보 note 문단 교체
    s = html.find('<p class="note">공개 API')
    e = html.find('</p>', s) + len('</p>')
    html = html[:s] + NEW_NOTE + html[e:]

    # 메모 · 여행 카드 통째 교체
    idx = html.find('<div class="eyebrow">12월 일본 여행 · 12/09~12</div>')
    if idx < 0:
        raise SystemExit("[MISS] 여행 카드")
    card_start = html.rindex('<div class="card">', 0, idx)
    section_end = html.find('</section>', card_start)
    NEW_TRIP = '''<div class="card">
        <div class="card-head">
          <div class="eyebrow">12월 일본 여행 · 12/09~12</div>
          <div class="head-note">여행 2일차 · 삿포로</div>
        </div>
        <div class="rows">
          <div class="row">
            <i class="dot g"></i>
            <div class="body">
              <div class="t">오늘 이동 완료</div>
              <div class="s">간사이 T2 <span class="mono">MM101</span> 07:20 → 신치토세 09:15 · 피치 · 정시 운항</div>
            </div>
            <div class="when"><span class="tag g">도착</span></div>
          </div>
          <div class="row">
            <i class="dot g"></i>
            <div class="body">
              <div class="t">삿포로 숙소</div>
              <div class="s">란도르 레지던스 삿포로 스위트 · 12/10~11 1박 87,000원(환불불가) 결제 완료</div>
            </div>
            <div class="when"><span class="tag g">확정</span></div>
          </div>
          <div class="row">
            <i class="dot a"></i>
            <div class="body">
              <div class="t">내일 신치토세 → 간사이</div>
              <div class="s"><span class="mono">MM114</span> 18:50 → 21:15 · 예약 <span class="mono">RTCF32</span> · 탑승객 1명분</div>
            </div>
            <div class="when">12-11</div>
          </div>
          <div class="row">
            <i class="dot g"></i>
            <div class="body">
              <div class="t">귀국 · 오사카 숙소</div>
              <div class="s">APA 난바 에키마에 타워(12/11~12) · <span class="mono">ZE616</span> 간사이 T1 12:55 → 인천 T1 14:55</div>
            </div>
            <div class="when">12-12</div>
          </div>
        </div>
        <p class="note">삿포로는 <b>-5℃ 눈</b>이고 <b>일몰이 15:59</b>라 해가 아주 일찍 져요 — 장갑·목도리·미끄럼 방지 신발 챙기고, 체크인 전까지 짐 보관처를 한 번 확인해 두세요.<br><span class="mono">MM114</span>가 <b>탑승객 1명분</b>으로 잡혀 있어요 — 같이 가는 분 표가 따로인지 예약 메일에서 확인해 볼게요.</p>
      </div>

      '''
    html = html[:card_start] + NEW_TRIP + html[section_end:]
    return html


for path in TARGETS:
    with io.open(path, encoding="utf-8") as f:
        html = f.read()
    html = patch(html)
    with io.open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("OK", path)
