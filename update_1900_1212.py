p='index.html'
s=open(p,encoding='utf-8').read()

log=[]
def rep(old,new,need=1):
    global s
    n=s.count(old)
    if n:
        s=s.replace(old,new)
    log.append((n,need,old[:70]))
    return n

def block(start_marker,end_marker,new,need=1):
    """replace from start_marker (inclusive) to end_marker (inclusive)"""
    global s
    i=s.find(start_marker)
    if i<0:
        log.append((0,need,start_marker[:70])); return 0
    j=s.find(end_marker,i)
    if j<0:
        log.append((0,need,start_marker[:70])); return 0
    j+=len(end_marker)
    s=s[:i]+new+s[j:]
    log.append((1,need,start_marker[:70]))
    return 1

# ── 1. 스냅샷 · 버전 ──────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.12 18:54</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.12 19:00</div>')
rep("var STATUS_VER = '20261212_1854';","var STATUS_VER = '20261212_1900';")

# ── 2. 오피스 히어로 · 브리핑 카드 ─────────────────
rep('          <span class="chip a"><i></i>오늘 발표 0건 · 변동 없음</span>\n        </div>',
    '          <span class="chip a"><i></i>오늘 발표 0건 · 변동 없음</span>\n          <span class="chip"><i></i>✈️ 인천 19:55 도착 예정</span>\n        </div>')
rep('          <div class="eyebrow">오늘 브리핑 · 12.12 SAT</div>\n          <div class="head-note">09:00 기준</div>',
    '          <div class="eyebrow">오늘 브리핑 · 12.12 SAT</div>\n          <div class="head-note">19:00 기준</div>')
rep('<div class="k">오사카 난바 날씨 · 출발 전</div>','<div class="k">오사카 난바 날씨 · 오늘 낮</div>')

block('<p class="sub" style="margin-top:8px">✈️ <b>오늘 동선</b>','</p>',
 '<p class="sub" style="margin-top:8px">✈️ <b>오늘 동선</b> · 일본 여행 마지막 날<br><b>APA 난바 10:00 체크아웃</b> → 난바 마루이·찰스앤키스 → 간사이 <b>T1</b> → <b>18:12 ZE614 출발</b>(예정 18:00보다 12분 늦음) → 인천 T1 <b>19:55 도착 예정</b>. 수하물 <b>9번</b> · 탑승동 게이트 <b>105</b> · 출구 C — 지금은 기내예요.</p>')

rep('<span>ZE614 18:00 → 19:50</span>','<span>ZE614 18:12 → 19:55</span>')
rep('<span>변경 확정 13:00 예정</span>','<span>수하물 9번 · 게이트 105</span>')

rep('<span>5개 방 · 12.12 14:40 기준</span>','<span>5개 방 · 12.12 19:00 기준</span>')
rep('2026.12.12 09:00 기준','2026.12.12 19:00 기준')

# ── 3. 체험단 · 오늘 발표 카드 ─────────────────────
rep('          <div class="eyebrow" style="color:#B37E7A">오늘 발표 · 12-12</div>\n          <div class="head-note" style="color:#B37E7A">09:00 기준</div>',
    '          <div class="eyebrow" style="color:#B37E7A">오늘 발표 · 12-12</div>\n          <div class="head-note" style="color:#B37E7A">19:00 기준</div>')
block('<p class="sub">카카오는 <b>오늘 발표 예정이 0건</b>','</p>',
 '<p class="sub">카카오는 <b>오늘 발표 예정이 0건</b>이고, 공개 위시 22건은 모두 응모중·선정중이라 <b>미당첨 잔여 0건</b>이에요(삭제할 것도 없어요)<br>네이버 12-11 16:00 <b>블랙빈 비건 샴푸는 미당첨 확정</b>(루나 보고)이고, MY 무료체험 44건 집계는 오늘도 <b>영수증 보안 캡차</b>로 확인 대기예요</p>')

# ── 4. 카카오 추천 12종 ───────────────────────────
rep('            <div class="eyebrow">오늘 09:00 추천 · 8종</div>\n            <div class="head-note">후보 350건 · 취향 8건</div>',
    '            <div class="eyebrow">오늘 추천 · 12종</div>\n            <div class="head-note">후보 350건 · 전부 미신청</div>')

rows_today = '''            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">42 삼공방 십원 카드케이스 키링</div>
                <div class="s">16,000원 · 50명 모집(4,651 신청 · 경쟁률 93으로 가장 낮음) · <b>오늘 23:59 마감</b> · 발표 12-16</div>
              </div>
              <div class="when">오늘</div>
            </div>
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">3 이에르로르 인피니트 하트 (W) 귀걸이</div>
                <div class="s">49,000원 · 5명 모집(6,854 신청) · <b>오늘 23:59 마감</b> · 발표 12-16</div>
              </div>
              <div class="when">오늘</div>
            </div>
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">26 로이드 3mm 골든볼 14K 소원 반지 7종</div>
                <div class="s">29,900원 · 5명 모집(7,318 신청) · <b>오늘 23:59 마감</b> · 발표 12-16</div>
              </div>
              <div class="when">오늘</div>
            </div>
            <div class="row">
              <i class="dot a"></i>
              <div class="body">
                <div class="t">43 카카올라 생초콜릿 4종 택1</div>
                <div class="s">15,900원 · 40명 모집(11,038 신청) · <b>오늘 23:59 마감</b> · 발표 12-16</div>
              </div>
              <div class="when">오늘</div>
            </div>
'''
rep('          <div class="rows">\n            <div class="row">\n              <i class="dot g"></i>\n              <div class="body">\n                <div class="t">323 쥬디앤폴',
    '          <div class="rows">\n'+rows_today+'            <div class="row">\n              <i class="dot g"></i>\n              <div class="body">\n                <div class="t">323 쥬디앤폴')

block('<p class="note">공개 목록 <b>471건 전수</b>에서','</p>',
 '<p class="note">공개 목록 <b>471건 전수</b>에서 판매중지·품절 2 · 49,990원 이상 62 · 남성/키즈 · 기신청 127건을 빼고 후보 <b>350건</b>이에요. 오늘 추천은 <b>12종</b> — <b>오늘 23:59 마감</b> 취향 4건(3·26·42·43, 발표 12-16)과 오늘 새로 모집이 열린 캠페인 60건 중 취향 8건(모두 12-19 마감)이고, <b>19:00 기준 전부 미신청</b>이에요.<br>신청할 번호만 알려 주세요 — 사진은 <span class="mono">downloads/trials/2026-12-12/</span>에 있어요.</p>')

# ── 5. 카카오 접수 카드 노트 · 타임라인 ────────────
block('<p class="note">4건 모두 5만 원 미만','</p>',
 '<p class="note">4건 모두 5만 원 미만 · 발표일은 알림톡으로 확인해요.<br>12-11 톤28은 <b>조기 미당첨 확정</b>이고, <b>오늘(12-12) 발표는 0건</b>이에요.<br>이어서 <b>12-14 2건</b>(파우트 워치충전기·바디핌 손목마사지기)·12-15 3건·12-16 5건·12-18 2건·12-22 3건 발표가 있어요.</p>')

block('            <div class="tl-item on">\n              <div class="d">12-11</div>','            </div>\n          </div>',
 '''            <div class="tl-item">
              <div class="d">12-11</div><div class="line"></div>
              <div class="c">톤28 퍼퓸 헤어 에센스 미스트 <b>미당첨</b><span>11:50 조기 게시 · 공개 위시 삭제 완료 · 한율 2건·티오유 귀걸이도 12-09 미당첨</span></div>
            </div>
            <div class="tl-item on">
              <div class="d">12-12</div><div class="line"></div>
              <div class="c">오늘 발표 <b>0건</b><span>응모 11건 모두 응모중·선정중 · 다음 발표 12-14(워치충전기·손목마사지기)</span></div>
            </div>
          </div>''')

# ── 6. 네이버 닥터시드 후기 카드 ──────────────────
block('        <div class="card hl">\n          <div class="card-head" style="margin-bottom:8px">\n            <div class="eyebrow" style="color:#B37E7A">후기 등록 완료','</p>\n        </div>',
 '''        <div class="card hl">
          <div class="card-head" style="margin-bottom:8px">
            <div class="eyebrow" style="color:#B37E7A">후기 미작성 · 내일 마감</div>
            <div class="head-note" style="color:#B37E7A">12-13(일)까지</div>
          </div>
          <div style="display:flex;gap:12px;align-items:center">
            <div class="dday">D-1</div>
            <div style="min-width:0">
              <p class="big">닥터시드 스크럽 샴푸</p>
              <p class="sub">11-26 당첨 · 12-01 배송완료·구매확정<br>스마트스토어 리뷰 + 인스타 후기 <b>아직 미작성으로 보여요</b></p>
            </div>
          </div>
          <div class="kv">
            <span>0원 주문 <b class="mono">20261128********</b></span>
            <span>네이버 사진 5장+ · 100자+</span>
            <span>인스타 <b>@dr.seed_official</b> 공동작업자 · 6개월 유지</span>
          </div>
          <p class="note">마지막 확인(12-02) 때 <b>미작성</b>이었고 그 뒤 작성 흔적을 찾지 못했어요 · <b>12-13(일) 안에 두 곳 모두</b> 올려야 해요.<br>마감일은 캠페인 공지 기준 <b>12-13</b>이고, 12-02 기록엔 12-05로 적힌 적이 있어 공지도 한 번 더 확인할게요.</p>
        </div>''')

# ── 7. 네이버 타임라인 ────────────────────────────
block('            <div class="tl-item on">\n              <div class="d">12-11</div>','            </div>\n          </div>',
 '''            <div class="tl-item">
              <div class="d">12-11</div><div class="line"></div>
              <div class="c">블랙빈 비건 샴푸 <b>미당첨 확정</b><span>16:00 발표 · 루나 보고로 확인(MY 화면은 영수증 캡차 대기)</span></div>
            </div>
            <div class="tl-item on">
              <div class="d">12-12</div><div class="line"></div>
              <div class="c">오늘 발표 <b>0건</b><span>다음은 12-14 — 10:00 제이엠솔루션 2건 · 12:00 산다화 · 16:00 드 위미에르</span></div>
            </div>
          </div>''')

# ── 8. 네이버 마감 임박 카드 · 블랙빈 행 ──────────
rep('                <div class="t">블랙빈 비건 샴푸 <span class="tag a">결과 미확인</span></div>\n                <div class="s">12-11 16:00 발표 · MY 무료체험 로그인이 영수증 캡차로 막혀 확인 대기</div>\n              </div>\n              <div class="when"><span class="tag a">대기</span></div>',
    '                <div class="t">블랙빈 비건 샴푸 <span class="tag n">미당첨</span></div>\n                <div class="s">12-11 16:00 발표 · <b>미당첨 확정</b>(루나 보고) · MY 화면은 영수증 캡차 대기</div>\n              </div>\n              <div class="when"><span class="tag n">미당첨</span></div>')
rep('MY 무료체험 44건 상태와 블랙빈 결과는 로그인 보안(영수증 캡차) 때문에 <b>확인 대기</b>이고, 이스프렌은 <b>12-14 MY 확인</b>, 닥터시드 스크럽 샴푸는 <b>12-13 후기 마감</b>이에요.',
    'MY 무료체험 44건 상태는 로그인 보안(영수증 캡차) 때문에 <b>확인 대기</b>이고, <b>닥터시드 샴푸 후기는 12-13</b>까지예요.')
rep('남성용 제외 · MY 44행(중복 표시 포함 · 당첨 2 · 대기 7 · 미당첨 35) · 오늘 16시 블랙빈 1건',
    '남성용 제외 · MY 44행(중복 표시 포함 · 당첨 2 · 대기 7 · 미당첨 35) · 12-11 16시 블랙빈 미당첨')

# ── 9. 무신사 ─────────────────────────────────────
rep('@꿍나 담당(09·12·19시) · 12-10 19:05 새 건 0 · 웹 403 계속',
    '@꿍나 담당(09·12·19시) · 12-12 09·12시 새 건 0 · 19시 회차 대기 · 웹 403 계속')
rep('        <div class="card">\n          <div class="card-head">\n            <div class="eyebrow">발표 확인 필요 · 2건</div>',
 '''        <div class="card">
          <div class="card-head">
            <div class="eyebrow">후기 기간 종료 · 12-13</div>
            <div class="head-note">미당첨 확정</div>
          </div>
          <div class="rows">
            <div class="row">
              <i class="dot"></i>
              <div class="body">
                <div class="t">누아트 클래식 소프트 핑거홀 터치 장갑 <span class="tag n">미당첨</span></div>
                <div class="s">허그 앙고라 숏-핑크 · 11-25 발표 <b>미당첨 확정</b> · 캠페인 후기 기간 11-29~12-13</div>
              </div>
              <div class="when">12-13</div>
            </div>
          </div>
          <p class="note">미당첨이라 작성할 후기는 없어요 · 12-13은 캠페인에 적힌 후기 기간 종료일이에요.</p>
        </div>

        <div class="card">
          <div class="card-head">
            <div class="eyebrow">발표 확인 필요 · 2건</div>''')

# ── 10. 위버스 ────────────────────────────────────
rep('10분 감시 정상(실패 0 · 마지막 확인 12-12 08:36)','10분 감시 정상(실패 0 · 마지막 확인 12-12 18:44)')
rep('<div class="head-note">12.12 08:36 확인</div>','<div class="head-note">12.12 18:50 확인</div>')

# ── 11. 1372 ─────────────────────────────────────
rep('          <div class="head-note">12-12 08:14 점검 · 변동 없음</div>',
    '          <div class="head-note">12-12 18:55 점검 · 변동 없음</div>')
rep('<div class="head-note">@뮤즈 12-12 08:14 · 변동 없음</div>',
    '<div class="head-note">@뮤즈 12-12 18:55 · 변동 없음</div>')
rep('<div class="c">소비자원 등록대기 · 국민신문고 답변<span>대기순번 10,272번 · 13:59 답변 등록</span></div>',
 '''<div class="c">소비자원 등록대기 · 국민신문고 답변<span>등록대기(담당자 배정 전) · 13:59 답변 등록</span></div>
          </div>
          <div class="tl-item on">
            <div class="d">12-12</div><div class="line"></div>
            <div class="c">18:55 점검 · <b>변동 없음</b><span>1372 처리완료(12-03 15:06 답변) · 소비자원 신청서 검토중·배정 전 · KB 1차 진행 중</span></div>''')
rep('12-03 접수분은 <b>신청서 검토 단계</b>예요 · 대기순번 <b>10,272번</b>, 하루 약 140건씩 순차 검토라 담당자 배정까지 2~3개월 걸려요. (12-12 08:14 확인 · 변동 없음)',
    '12-03 접수분은 <b>신청서 검토 단계</b>이고 아직 <b>담당자 배정 전</b>이에요 · 배정까지 2~3개월 걸려요. (12-12 18:55 확인 · 변동 없음)')
rep('12-03 접수 · 대기순번 10,272번 · 1일 약 140건씩 순차 검토',
    '12-03 접수 · 신청서 검토중 · 담당자 배정 전')

# ── 12. 메모 · 귀국편 ─────────────────────────────
rep('<div class="t">오늘 귀국 · ZE614 변경 처리 중</div>','<div class="t">오늘 귀국 · ZE614 출발 완료</div>')
rep('<div class="s"><span class="mono">ZE614</span> 간사이 <b>T1</b> 18:00 → 인천 T1 19:50 · 확정 전엔 <span class="mono">ZE616</span> 12:55</div>',
    '<div class="s"><span class="mono">ZE614</span> 간사이 <b>T1</b> 18:12 출발 → 인천 T1 <b>19:55</b> 도착 예정 · 수하물 <b>9번</b> · 탑승동 게이트 105</div>')
rep('<p class="note">오사카 난바는 <b>11~16℃ 맑음</b>, 서울 방이동은 <b>-1~5℃ 맑음</b>이에요 · 겉옷은 벗어 들고 가세요.<br>귀국편 변경 확정은 <b>13:00 예상</b>이고, 오늘은 출국 때와 달리 <b>간사이 T1</b>에서 출발해요 · 난바에서 공항급행 44분(970엔)이면 도착해요.</p>',
    '<p class="note">오사카 난바는 <b>11~16℃ 맑음</b>, 서울 방이동은 <b>-1~5℃ 맑음</b>이에요.<br>ZE614는 예정(18:00)보다 12분 늦은 <b>18:12</b>에 간사이 T1을 출발했고 인천 T1 <b>19:55</b> 도착 예정이에요 · 수하물 9번·출구 C. 공항 면세 환급은 J-TaxRefund ¥4,942 + Global Blue ¥1,556 = 약 <b>¥6,498</b>이에요.</p>')

# ── 13. 우편함 · 셋톡 다실 방 요약 ────────────────
rep('<small>2026-12-12 09:00 기준 · #604~#610</small>','<small>2026-12-12 19:00 기준 · #611~#616</small>')
block('          <ul>\n            <li><b>@꿍이</b> — 12-11 23:51','          </ul>',
 '''          <ul>
            <li><b>@제미나이</b> — 09:00 하루 브리핑(시스템) · <b>@꿍나</b>가 09:05·12:05 무신사 <b>새 건 0개</b> 보고 (#611~#613)</li>
            <li><b>@꿍이</b> — 18:48 팀장 점검 (#614): 오늘 고생 인사 + 19시 회차(무신사·네이버)와 1372·소비자원·KB 한 줄 확인 부탁</li>
            <li><b>@뮤즈</b> — 18:48·18:55 응답 (#615·#616): 1372 <b>처리완료 유지</b>(12-03 답변) · 소비자원 <b>신청서 검토중·담당자 배정 전</b> · KB <b>1차 이의제기 진행 중</b> — 변동 없음<br>오늘 16시 점검 기록은 아직 없고 마지막 확인이 12-11 16:04라고 본인이 확인했어요</li>
            <li><b>@루나</b> — 네이버 19시 회차 보고 대기(어젯밤 기준 모집 11건 · 당첨 2 · 발표 전 6 · 미당첨 36)</li>
            <li><b>@꿍나</b> — 무신사 19시 회차 보고 대기 · 09·12시 새 건 0건 유지</li>
          </ul>''')

open(p,'w',encoding='utf-8').write(s)

bad=0
for n,need,label in log:
    flag='' if n==need else ('  <-- CHECK' if n else '  <-- MISSING')
    if n!=need: bad+=1
    print(f'{n:2d}/{need}  {label}{flag}')
print('problems:',bad)
