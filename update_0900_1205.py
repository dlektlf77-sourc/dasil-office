#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-05 09:00 아침 브리핑 반영 — 날씨/운세·듀오링고·체험단·위버스·1372·셋톡 요약"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

orig = html
edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 스냅샷 ──
rep('<div class="snap"><i></i>SNAPSHOT · 12.05 07:48</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.05 09:00</div>')

# ── 오피스 헤더/히어로 ──
rep('          <div class="eyebrow">오늘 브리핑 · 12.04 FRI</div>\n'
    '          <div class="head-note">19:00 기준</div>',
    '          <div class="eyebrow">오늘 브리핑 · 12.05 SAT</div>\n'
    '          <div class="head-note">09:00 기준</div>')

rep('          <span class="chip a"><i></i>오늘 발표 14건 전부 미당첨</span>',
    '          <span class="chip a"><i></i>오늘 발표 0건 · 다음 12-07</span>')

# ── 날씨 · 미세먼지 (Apple Weather / AirKorea 08:00) ──
rep('            <div class="v">7<small>℃</small></div>\n'
    '            <div class="m">구름 조금 · 체감 6℃ · 일몰 17:13<br>최저 1℃ · 최고 10℃ · 강수확률 0%</div>',
    '            <div class="v">6<small>℃</small></div>\n'
    '            <div class="m">흐림 · 체감 5℃ · 일몰 17:13<br>최저 4℃ · 최고 10℃ · 11시부터 비(강수 90%+)</div>')

rep('            <div class="m">PM10 29 · PM2.5 21 µg/m³<br>18:00 송파구 측정 · 바깥 공기 괜찮아요</div>',
    '            <div class="m">PM10 34 · PM2.5 25 µg/m³<br>08:00 송파구 측정 · 보통 · 우산 챙겨요</div>')

# ── 운세 ──
rep('        <p class="sub" style="margin-top:12px">🐯 <b>오늘의 운세</b> · 1998년생 호랑이띠 · 사수자리 · <b>총운 81점</b><br>'
    '계획대로 순조롭게 풀리는 날이에요. 오후엔 집중력이 흐트러질 수 있으니 한 번씩 쉬어 가요.</p>\n'
    '        <div class="kv">\n'
    '          <span>행운색 로즈 · 짙은 파랑</span>\n'
    '          <span>행운 숫자 1 · 18</span>\n'
    '        </div>',
    '        <p class="sub" style="margin-top:12px">🐯 <b>오늘의 운세</b> · 1998년생 호랑이띠 · 사수자리<br>'
    '계획대로 차근차근 정리하면 실속이 따르는 날이에요. 10시 빗방울부터 비 소식이니 우산 챙겨요.</p>\n'
    '        <div class="kv">\n'
    '          <span>행운색 남색</span>\n'
    '          <span>행운 숫자 1</span>\n'
    '        </div>')

# ── 오피스 지도 범례 · 방별 현황 ──
rep('          <span>5개 방 · 12.04 저녁 기준</span>',
    '          <span>5개 방 · 12.05 09:00 기준</span>')

rep('              <span class="desc">카카오 96 · 네이버 35 · 무신사 20 확인</span>',
    '              <span class="desc">카카오 96 · 네이버 35 · 무신사 20 · 후보 355</span>')

rep('              <span class="desc">키링 4종 품절 · 블프 12-04 23:59까지</span>',
    '              <span class="desc">키링 4종 품절 · TWIMI 4종 구매가능</span>')

# ── 체험단 히어로 ──
rep('        <h2>체험단 <b>151건</b>을<br>플랫폼별로 나눠 뒀어요</h2>',
    '        <h2>체험단 누적 <b>151건</b><br>모집중 후보 <b>355건</b></h2>')

# ── 플랫폼 요약 (카카오 응모 16 · 선정중 7) ──
rep('          <span class="pm">응모 18 · 선정중 5<br>미당첨 73 · 당첨 0</span>',
    '          <span class="pm">응모 16 · 선정중 7<br>미당첨 73 · 당첨 0</span>')

# ── 오늘 발표 결과 카드 ──
rep('          <div class="eyebrow" style="color:#B37E7A">오늘 발표 결과 · 12-04</div>\n'
    '          <div class="head-note" style="color:#B37E7A">14건 전원 미당첨</div>',
    '          <div class="eyebrow" style="color:#B37E7A">오늘 발표 결과 · 12-05</div>\n'
    '          <div class="head-note" style="color:#B37E7A">발표 0건</div>')

rep('        <p class="big">카카오 13건 · 네이버 아누아 1건</p>\n'
    '        <p class="sub">카카오 13건 모두 미당첨 · 네이버 아누아도 미당첨<br>내일(12-05)은 카카오·네이버 발표 0건 · 다음은 12-07(월) 카카오 9건이에요</p>\n'
    '        <div class="kv">\n'
    '          <span>당첨 0 유지 · 96건 중 73건 미당첨</span>\n'
    '          <span>무신사는 오늘 마감 1건</span>\n'
    '        </div>',
    '        <p class="big">오늘은 카카오 · 네이버 발표 0건</p>\n'
    '        <p class="sub">오늘은 발표가 없어요 · 다음은 <b>12-07(월) 카카오 9건 · 네이버 5건</b><br>카카오 73건 미당첨 · 당첨 0 유지 · 네이버는 대기 12건이에요</p>\n'
    '        <div class="kv">\n'
    '          <span>카카오 누적 96건 · 응모 16 · 선정중 7</span>\n'
    '          <span>무신사 12-05 신규 0건</span>\n'
    '        </div>')

# ── 카카오 상세 ──
rep('누적 96건 · 오늘 13건 미당첨 · 응모 18 · 선정중 5 · 당첨 0 유지',
    '누적 96건 · 응모 16 · 선정중 7 · 미당첨 73 · 당첨 0')

rep('            <div><b>18</b><span>응모중</span></div>\n'
    '            <div><b>5</b><span>선정중</span></div>',
    '            <div><b>16</b><span>응모중</span></div>\n'
    '            <div><b>7</b><span>선정중</span></div>')

rep('            <div class="eyebrow">오늘 08:00 신규 개시</div>\n'
    '            <div class="head-note">48건 · 후보 380</div>',
    '            <div class="eyebrow">모집중 후보 · 대표 13종</div>\n'
    '            <div class="head-note">355건</div>')

rep('<div class="s">08:00 개시 · 선물하기 응모 가능</div>',
    '<div class="s">모집중 · 선물하기 응모 가능</div>')
rep('<div class="s">08:00 개시 · 분홍 계열</div>',
    '<div class="s">모집중 · 분홍 계열</div>')
rep('<div class="s">08:00 개시 · 헤어케어</div>',
    '<div class="s">모집중 · 헤어케어</div>')

rep('          <p class="note">08:00에 신규 48건이 한꺼번에 열려 후보가 총 380건이 됐어요.<br>고르신 건만 접수할게요 · 5만 원 미만 · 남성 타깃 제외 기준 그대로예요.</p>',
    '          <p class="note">오늘 신규분까지 모집중 후보가 총 355건이에요 · 대표 13종은 브리핑에 정리했어요.<br>고르신 건만 접수할게요 · 5만 원 미만 · 남성 타깃 제외 기준 그대로예요.</p>')

rep('오늘 13건은 전부 미당첨이었어요 · 다음 발표는 12-07(월) 9건이에요.',
    '12-04 13건은 전부 미당첨이었어요 · 다음 발표는 12-07(월) 9건이에요.')

# ── 카카오 타임라인: 12-05 오늘 삽입 ──
rep('            <div class="tl-item on">\n'
    '              <div class="d">12-04</div><div class="line"></div>\n'
    '              <div class="c">카카오 13건 모두 미당첨<span>오늘 발표 13건 전원 미당첨 · 당첨 0 유지</span></div>\n'
    '            </div>',
    '            <div class="tl-item">\n'
    '              <div class="d">12-04</div><div class="line"></div>\n'
    '              <div class="c">카카오 13건 모두 미당첨<span>12-04 발표 13건 전원 미당첨 · 당첨 0 유지</span></div>\n'
    '            </div>\n'
    '            <div class="tl-item on">\n'
    '              <div class="d">12-05</div><div class="line"></div>\n'
    '              <div class="c">오늘 발표 0건<span>카카오·네이버 발표 없음 · 다음은 12-07(월)</span></div>\n'
    '            </div>')

# ── 네이버 ──
rep('남성용 제외 · 고유 31건(화면 35행 중복 4) · 오늘 신규 0건 · 아누아 15:00 미당첨',
    '남성용 제외 · MY 35행(고유 31건) · 오늘 신규 0건 · 아누아 미당첨')

rep('<div class="dday">D-9</div>', '<div class="dday">D-8</div>')

rep('            <div class="tl-item on">\n'
    '              <div class="d">12-04</div><div class="line"></div>\n'
    '              <div class="c">아누아 다크스팟 세럼 마스크 미당첨<span>오늘 15:00 발표 · 네이버 오늘 발표는 이 1건</span></div>\n'
    '            </div>',
    '            <div class="tl-item">\n'
    '              <div class="d">12-04</div><div class="line"></div>\n'
    '              <div class="c">아누아 다크스팟 세럼 마스크 미당첨<span>12-04 15:00 발표 · 네이버 발표는 이 1건</span></div>\n'
    '            </div>\n'
    '            <div class="tl-item on">\n'
    '              <div class="d">12-05</div><div class="line"></div>\n'
    '              <div class="c">오늘 발표 0건<span>다음은 12-07(월) 5건이에요</span></div>\n'
    '            </div>')

rep('            <div class="head-note">12-05 · 12-08</div>',
    '            <div class="head-note">오늘 · 12-08</div>')
rep('<div class="when"><span class="tag a">D-3</span></div>',
    '<div class="when"><span class="tag a">D-0</span></div>')
rep('<div class="when"><span class="tag">D-7</span></div>',
    '<div class="when"><span class="tag">D-3</span></div>')
rep('          <p class="note">마이녹셀 앰플은 11-30 23:59 마감으로 끝났어요 · 남은 건 피호두 · 도품란 순서예요.</p>',
    '          <p class="note">피호두는 오늘 12-05 23:59 마감이에요 · 그다음은 도품란(12-08) 순서예요.</p>')

# ── 무신사 ──
rep('@꿍나 담당(09·12·19시) · 12:01 새 건 0 · 19:00 확인 예정 · 웹 403 계속',
    '@꿍나 담당(09·12·19시) · 신규 0건 유지 · 09:00 확인 · 웹 403 계속')

rep('            <div class="eyebrow">마감 임박</div>\n'
    '            <div class="head-note">오늘 12-04 마감</div>',
    '            <div class="eyebrow">마감</div>\n'
    '            <div class="head-note">12-04 23:59 종료</div>')

rep('                <div class="t">오 블러 크림 블러시 5종</div>\n'
    '                <div class="s">12-04 23:59 마감 · 오늘 하루 남았어요</div>\n'
    '              </div>\n'
    '              <div class="when"><span class="tag a">D-0</span></div>',
    '                <div class="t">오 블러 크림 블러시 5종</div>\n'
    '                <div class="s">12-04 23:59 마감 종료</div>\n'
    '              </div>\n'
    '              <div class="when"><span class="tag">종료</span></div>')

rep('          <p class="note">오늘 마감은 이 1건이에요 · 마감 전에 한 번 확인해 주세요.</p>',
    '          <p class="note">12-04 마감분은 종료됐어요 · 새 마감 건은 확인되는 대로 알려드려요.</p>')

# ── 위버스 ──
rep('          <div class="head-note">12.04 19:00 확인</div>',
    '          <div class="head-note">12.05 09:00 확인</div>')

rep('            <div class="m">캔뱃지 · 키체인 · 핀뱃지<br>데코참세트 구매 가능</div>',
    '            <div class="m">캔뱃지 · 키체인 · 핀뱃지<br>데코참세트 구매 가능 · 10종 품절</div>')

rep('            <div class="k">블랙프라이데이</div>\n'
    '            <div class="v">18<small>/ 28종</small></div>\n'
    '            <div class="m">품절 10종 · Blanket Blue 등<br>오늘 23:59 판매 종료</div>',
    '            <div class="k">블랙프라이데이</div>\n'
    '            <div class="v">종료</div>\n'
    '            <div class="m">12-04 23:59 종료<br>품절 10종(Blanket Blue 등) 유지</div>')

rep('          <div class="eyebrow" style="color:#B37E7A">블프 타임세일</div>\n'
    '          <div class="head-note" style="color:#B37E7A">오늘 23:59 종료</div>',
    '          <div class="eyebrow" style="color:#B37E7A">블프 타임세일</div>\n'
    '          <div class="head-note" style="color:#B37E7A">12-04 23:59 종료</div>')

rep('        <p class="big">18종 구매 가능 · 12-04 23:59까지</p>\n'
    '        <p class="sub">행사는 오늘 12-04 23:59 종료 · 12:00 라스트 세일 추가 인하 없음<br>구매 가능 18종 · 품절 10종 유지 (Name Tag 등) · 19:00 확인</p>',
    '        <p class="big">블랙프라이데이 12-04 종료</p>\n'
    '        <p class="sub">행사는 12-04 23:59에 끝났어요 · 품절 10종(Name Tag 등) 유지<br>투위미 TWIMI는 14종 중 4종 구매 가능 · 10종 품절이에요</p>')

rep('10분 감시 정상(실패 0) · 19:00 점검도 4종 전 옵션 품절 · 재입고 시 즉시 결제 후 알려드려요.',
    '10분 감시 정상(실패 0) · 09:00 점검도 4종 전 옵션 품절 · 재입고 시 즉시 결제 후 알려드려요.')

# ── 1372 점검 시각 ──
rep('          <div class="head-note">12-04 19:00 점검 · 변동 없음</div>',
    '          <div class="head-note">12-05 09:00 점검 · 변동 없음</div>')
rep('          <div class="head-note">12-04 19:00 점검</div>',
    '          <div class="head-note">12-05 09:00 점검</div>')

# ── 메모 · 여행 D-4 ──
rep('          <span class="chip"><i></i>일본 여행 D-5</span>',
    '          <span class="chip"><i></i>일본 여행 D-4</span>')
rep('          <div class="head-note">D-5</div>',
    '          <div class="head-note">D-4</div>')
rep('        <p class="note">출발이 5일 남았어요 · 정하시면 바로 예약까지 챙길게요.</p>',
    '        <p class="note">출발이 4일 남았어요 · 정하시면 바로 예약까지 챙길게요.</p>')

# ── 셋톡 요약 ──
rep('          <div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-04 19:00 기준</small></div>\n'
    '          <ul>\n'
    '            <li><b>@all 1:1 브리핑</b> — 각자 1:1 대화창 브리핑 갱신 확인 · <b>@루나 · @꿍나 · @뮤즈 · @꿍이</b> 모두 응답했어요</li>\n'
    '            <li><b>@루나</b> — 닥터시드 인스타·스마트스토어 후기 조건 정리, 다실 님 등록 완료 확인(<b>12-13</b>까지 유지) · 네이버 모집 중 16건(내일 마감 5건)</li>\n'
    '            <li><b>@꿍나</b> — 무신사 12:01 확인 새 건 0개 · 19:00 확인 예정</li>\n'
    '            <li><b>@뮤즈</b> — 1372·소비자원·KB카드 1차 이의제기 진행 중 공유 · 듀오링고 영어 Unit 20 진행 중</li>\n'
    '            <li><b>@꿍이</b> — 오전 카카오 4건 신청 완료 · 듀오링고 18시 5,698 → 21시 <b>5,728 XP</b> · 19시 브리핑·오피스 반영</li>\n'
    '          </ul>',
    '          <div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-05 09:00 기준</small></div>\n'
    '          <ul>\n'
    '            <li><b>@all 1:1 브리핑</b> — 12-04 저녁 <b>@루나 · @꿍나 · @뮤즈 · @제미나이</b> 1:1 톡방 브리핑 갱신 확인 · 오늘 09시 통합 브리핑 준비 완료</li>\n'
    '            <li><b>@루나</b> — 닥터시드 후기 완료 반영(인스타·스마트스토어, <b>12-13</b>까지 유지) · 네이버 발표 대기 12건</li>\n'
    '            <li><b>@꿍나</b> — 무신사 신규 0건 유지 · 09시 확인 · 웹 403 계속</li>\n'
    '            <li><b>@뮤즈</b> — 1372 처리완료 · 소비자원 검토중 · 국민신문고 답변 대기 · KB카드 1차 이의제기 진행 공유</li>\n'
    '            <li><b>@꿍이</b> — 카카오 누적 96건·오늘 발표 0건 · 듀오링고 <b>811일 · 6,030 XP</b> 1위 · 09시 브리핑·오피스 반영</li>\n'
    '          </ul>')

# ── 우편함 캐릭터 대사 ──
rep("        '다실님, 12-04 저녁 브리핑 올렸어요 🐰',\n"
    "        '카카오 13건 · 아누아 모두 미당첨이었어요',\n"
    "        '브리핑은 1:1 톡방으로 09·12·19시에 챙겨요'",
    "        '다실님, 12-05 아침 브리핑 올렸어요 🐰',\n"
    "        '오늘은 발표 0건 · 다음은 12-07(월)이에요',\n"
    "        '브리핑은 1:1 톡방으로 09·12·19시에 챙겨요'")

rep("        '오늘 발표 14건 전부 미당첨 · 내일은 0건이에요',\n"
    "        '카카오 96 · 네이버 35 · 무신사 20 🌸',\n"
    "        '08:00 신규 48건 · 후보 380건 정리했어요'",
    "        '오늘 발표 0건 · 다음은 12-07 카카오 9 · 네이버 5',\n"
    "        '카카오 96 · 네이버 35 · 무신사 20 🌸',\n"
    "        '모집중 후보 355건 · 대표 13종 정리했어요'")

rep("        '블프는 오늘 23:59에 끝나요!',",
    "        '블프는 12-04에 끝났어요!',")

# ── 우편함 첫 대화(seed) ──
rep("        ['kkungi', '다실님, 12-04 저녁 브리핑 준비됐어요 🐰 오늘도 5개 파트 다 돌았어요', 0],\n"
    "        ['ruby', '체험단 151건 정리 끝! 카카오 96 · 네이버 35 · 무신사 20이에요. 오늘 발표 14건은 전부 미당첨이었어요 🌸', 7],\n"
    "        ['owl', '811일 연속 스트릭 갱신! 리그는 6,030 XP로 1위예요 🥇', 42],\n"
    "        ['toomi', '키링 4종 전 옵션 품절이에요. 10분 감시 정상이고, 블프는 오늘 23:59에 끝나요 🧸', 47],\n"
    "        ['heart', '1372는 조정 불성립 · 소비자원 검토중 · KB카드 1차 이의제기 진행 중이에요 💗', 53],",
    "        ['kkungi', '다실님, 12-05 아침 브리핑 준비됐어요 🐰 오늘은 비 소식 있어요', 0],\n"
    "        ['ruby', '체험단 누적 151건 · 모집중 후보 355건 정리 끝! 오늘은 발표 0건이에요 🌸', 7],\n"
    "        ['owl', '811일 연속 스트릭! 리그는 6,030 XP로 1위, 2위와 +262점 차예요 🥇', 42],\n"
    "        ['toomi', '키링 4종은 아직 품절이에요. 10분 감시 정상, 블프는 12-04에 끝났어요 🧸', 47],\n"
    "        ['heart', '1372는 조정 불성립 · 소비자원 검토중 · KB카드 1차 이의제기 진행 중이에요 💗', 53],")

# ── 꿍이 상태 버전 ──
rep("      var STATUS_VER = '20261205_0748';",
    "      var STATUS_VER = '20261205_0900';")

# ── 발자국 시각 ──
count_foot = html.count('2026.12.04 19:00 기준')
rep('2026.12.04 19:00 기준', '2026.12.05 09:00 기준', count_foot)

# ── 듀오링고 노트: 09:00 브리핑 기준 다음 차례 정리 ──
rep('        <p class="note">막대 길이는 1위 XP 기준 비율 · 12-05 07:47 리더보드에서 2위 jaclin vats(5,768)와 <b>+262점</b> 차(3위 onur -932, 4위 Pon5 3,870)로 1위예요. 07:30 회차에서 <b>Practice 레슨(+15 XP)</b>을 완주해 6,015 → <b>6,030 XP</b>가 됐어요(격차 247 → 262). 회차 직후 07:44~07:46 <b>duolingo.com이 502</b>여서 잠깐 확인이 막혔는데, 복구 뒤 07:47 리더보드로 확인했어요. 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>',
    '        <p class="note">09:00 리더보드 기준 1위 <b>6,030 XP</b> · 2위 jaclin vats(5,768)와 <b>+262점</b> 차(3위 onur -932, 4위 Pon5 3,870)예요. 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>')

rep('        <p class="note">07:30 회차는 <b>유닛 127 라디오를 ‘나중에 하기’로 넘기고 Practice(맞춤형 연습)를 완주</b>해 <b>+15 XP</b>를 얻었어요. 16문제 중 1문제(좋아하는 전문 분야)만 틀리고 이후 <b>15문제 연속 정답</b>이었고, 하트는 <b>3/5 → 2/5</b>, 보석은 18,194개 그대로예요.<br><b>유닛 복습은 잠겨 있어요</b> — 라디오와 Practice를 마쳐야 열리는데 라디오는 ‘나중에 하기’로 미뤄 둔 상태예요. 하트가 2/5라 다음 회차는 <b>하트 연습(/practice) 1회</b>로 하트를 먼저 채운 뒤 진행하는 게 좋아요. 점프 테스트는 쓰지 않고 차근차근 진행해요.</p>',
    '        <p class="note"><b>다음 차례는 유닛 127 라디오 → Practice → 유닛 복습</b> 순서예요. 07:30 회차에서 Practice까지 마쳐 <b>+15 XP</b>(6,015 → 6,030)를 얻었고, 하트는 <b>2/5</b>, 보석은 18,194개예요.<br>라디오를 ‘나중에 하기’로 미뤄 둬서 <b>유닛 복습이 아직 잠겨 있어요</b>. 하트가 2/5라 다음 회차는 <b>하트 연습(/practice)</b>으로 채운 뒤 라디오로 넘어가요. 오늘은 주말이라 <b>30분 간격 정시</b>로 돌고, 점프 테스트 없이 차근차근 진행해요.</p>')

rep('<div class="nm">섹션 8 · 유닛 127 Practice 완료 · 유닛 복습 잠김</div>',
    '<div class="nm">섹션 8 · 유닛 127 라디오 → Practice → 복습</div>')

rep('<p class="foot">무료 계정 · 하트 2/5 · 보석 18,194개 · 12-05 07:48 기준</p>',
    '<p class="foot">무료 계정 · 하트 2/5 · 보석 18,194개 · 12-05 09:00 기준</p>')

for old, new, count in edits:
    if html.count(old) < 1:
        raise SystemExit("NOT FOUND: " + old[:100])
    html = html.replace(old, new, count)

if html == orig:
    raise SystemExit("NO CHANGE")

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("OK updated")
