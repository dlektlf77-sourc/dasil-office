# 다실 오피스 동기화 — 2026-12-21 09:00 아침 점검 (카카오 체험단·듀오링고 준결승·위버스·셋톡)
import re
p='index.html'
s=open(p, encoding='utf-8').read()
orig_len=len(s)
def rep(old,new,label=None):
    global s
    n=s.count(old)
    if n==0:
        print('MISS', label or old[:60]); return
    s=s.replace(old,new)
    print('ok',n,label or old[:40],'LEN',len(s))
def resub(pat,new,label=None,flags=re.S):
    global s
    s2,n=re.subn(pat,lambda m:new,s,flags=flags)
    s=s2; print('re',n,label or pat[:40],'LEN',len(s))

rep('SNAPSHOT · 12.20 19:00','SNAPSHOT · 12.21 09:00','snap')
rep('오늘 브리핑 · 12.20 SUN','오늘 브리핑 · 12.21 MON','eyebrow')
rep('<div class="head-note">19:00 저녁 기준</div>','<div class="head-note">09:00 아침 기준</div>','headnote')
rep('<span class="chip p"><i></i>토너먼트 최종 2위 · 준결승 진출</span>','<span class="chip p"><i></i>준결승 12위 · 28 XP</span>','chip1')
rep('<span class="chip a"><i></i>카카오 7건 접수 · 위시 8건 정리</span>','<span class="chip a"><i></i>카카오 오늘 발표 12건 대기</span>','chip2')
rep('<span class="chip"><i></i>🔥 826일 연속 스트릭</span>','<span class="chip"><i></i>🔥 827일 연속 스트릭</span>','chip3')

old_stat='''          <div class="stat">
            <div class="k">다이아몬드 토너먼트 · 12-20 19:00 마감</div>
            <div class="v">2<small>위</small></div>
            <div class="m">12-20 19:00 마감 <b>최종 2위</b> · 26,946 XP · <b>준결승 진출</b><br>1위 Margo Bog 32,071 · 3위 MTD 10,553 · 하트 5/5 · 보석 917(+140) · 826일</div>
          </div>'''
new_stat='''          <div class="stat">
            <div class="k">다이아몬드 준결승 · 12-27 19:00 마감</div>
            <div class="v">12<small>위</small></div>
            <div class="m">12-21 08:45 기준 <b>12위</b> · 28 XP · 결승권 10위까지 <b>-18</b><br>1위 Ramis Sancaklı 1,000 · 10위 peng 46 · 827일 · 보석 923 · 하트 5/5</div>
          </div>'''
rep(old_stat,new_stat,'playstat')

resub(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>',
 '<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · <b>다이아몬드 준결승(12-20 19:00~12-27 19:00)</b> 첫날 08:45 기준 <b>12위 · 28 XP</b> · 1위 Ramis Sancaklı 1,000 XP(<b>-972</b>) · <b>결승권 10위 peng 46 XP</b>까지 <b>-18</b>. <b>827일 연속</b> · 보석 <b>923</b> · 하트 <b>5/5</b> · 영어 128 · 스페인어 42. 밤사이 <b>@큐·@꿍나 학습 0 XP</b>(20:16 28 XP 그대로 · 듀오링고방 새 보고 없음) — 09:00 회차부터 재개 여부 확인. 오늘은 직접 학습 없이 점검만 했어요.</p>','핵심')

resub(r'<p class="sub" style="margin-top:8px">🌸 <b>체험단</b>.*?</p>',
 '<p class="sub" style="margin-top:8px">🌸 <b>체험단</b> · 카카오 「신청한 체험단」 <b>222행</b>(응모 58 · 선정중 38 · 미당첨 126 · 당첨 0) · <b>오늘(12-21) 발표 예정 12건</b>(23:59) · 12-20 이후 신규 접수·미당첨 0건 · 공개 위시 삭제 대상 0건(잔여 111건) · 후보 <b>275건</b>(D-7 신규 47) · 추천 <b>7종</b> 선택 대기 · 네이버 MY 52건(당첨 3 · 오늘 발표 4건: 리쥬란 2·쥬스투클렌즈 17시·로이어 23시)</p>','체험단')

resub(r'<p class="sub" style="margin-top:8px">☀️ <b>오늘의 점검</b>.*?</p>',
 '<p class="sub" style="margin-top:8px">☀️ <b>오늘의 점검</b> · 12-21 08:40~09:00 전수 점검 — 카카오 「신청한 체험단」 <b>222행</b>(3페이지 전수: 응모 58 · 선정중 38 · 미당첨 126 · 당첨 0) · <b>오늘(12-21) 발표 예정 12건</b> → 내일 09:00 결과 확인 · 전체 캠페인 <b>475건</b> → 후보 <b>275건</b> · 신규 D-7(12-28 마감) <b>47건</b> · 추천 <b>7종</b>(모던맨션 하트 목걸이 · 노에트 블러 틴트 · 무지개맨션 틴티드 립밤 · 입생로랑 캔디글로우 · 아닐로 헤어 에센스 · 미학 퍼퓸스틱 · 카카올라 생초콜릿) · 사진 35장 <code>downloads/trials/2026-12-21/</code> · 자동 신청 0건</p>','오늘의점검')

resub(r'<p class="sub" style="margin-top:8px">🧸 <b>위버스</b>.*?</p>',
 '<p class="sub" style="margin-top:8px">🧸 <b>위버스</b> · 플러시 키링 4종 <b>OutOfStock 유지</b> · Face Plush Keyring 2종 OutOfStock 유지 · <b>SHINYU\'S BDAY FANTASY KIT 구매 가능 ₩39,000</b> · TWIMI <b>14종 중 3종</b> 판매(Key Chain · Pin Badge · Deco Charm Set) · 신유 주문 58,000원 결제완료(출고 2027-01-06~13) 변동 없음<br>⚖️ <b>1372·소비자원·KB</b> · 변동 없음 <span style="color:var(--muted)">(1372 조정 불성립 유지 · 소비자원 대기 10,272번·배정 전 · KB 1차 진행 · 12-20 16:01 @뮤즈 확인)</span><br>🧾 <b>오늘 정리된 것</b> · 카카오 오늘 발표 <b>12건</b> 대기 · 후보 <b>275건</b>·추천 <b>7종</b> · 듀오링고 준결승 <b>12위 28 XP</b> · 위버스샵 TWS 키링 4종 품절 유지·신유 키트 구매 가능·TWIMI 3/14 판매<br>⚠️ <b>남은 확인</b> · 오늘 23:59 카카오 발표 12건 · 네이버 12-21 발표 4건(17시·23시)·마감 4건 · 듀오링고 결승권 -18 XP(@큐·@꿍나 09:00 회차) · 교보 실비 72,824원 12월 말 납부 · 키링 앱 10,000원 선물 카드 12-26 전 · 소비자원 담당자 배정·KB 1차 진행 · 신유 상품 1월 배송 시 미개봉 보관</p>','위버스')

rep('''          <span>토너먼트 최종 2위 · 26,946 XP</span>
          <span>준결승 진출 · 826일 연속</span>
          <span>하트 5/5 · 보석 917</span>''','''          <span>준결승 12위 · 28 XP</span>
          <span>결승권까지 -18 · 827일 연속</span>
          <span>하트 5/5 · 보석 923</span>''','kv')

# dailyCheck summary
rep('<small>12.20 19:00 저녁 갱신 · 토너먼트 최종 2위 26,946 XP · 준결승 진출 · 826일</small>','<small>12.21 09:00 아침 갱신 · 준결승 12위 28 XP · 827일 · 카카오 오늘 발표 12건</small>','chk small')
rep('<h3><span class="n">1</span>발표 결과<small>오늘 0건 · 다음 12-21 11건</small></h3>','<h3><span class="n">1</span>발표 결과<small>오늘(12-21) 12건 예정</small></h3>','sec1 h3')

a=s.find('<div class="bt">카카오 선물하기 · 「신청한 체험단」 <b>222행 전수 확인</b> (3페이지 · 12-20 17:50 기준)</div>')
end_marker='</p>\n            </div>\n            <div class="chk-box">\n              <div class="bt">네이버 MY'
e=s.find(end_marker, a)
print('DBG a',a,'e',e,'len',len(s))
if a>0 and e>a:
    new_k='''              <div class="bt">카카오 선물하기 · 「신청한 체험단」 <b>222행 전수 확인</b> (3페이지 · 12-21 08:45 기준)</div>
              <div class="chk-num"><b>응모 58</b><b>선정중 38</b><b>미당첨 126</b><b>당첨 0</b></div>
              <p class="chk-li">신청 API 상태 집계: <b>응모 진행중 58</b> · <b>선정중 38</b> · <b>미당첨 126</b>(REVIEW_WRITING 76 · SHIPPING 12 · COMPLETED 38) · <b>WIN 0</b></p>
              <p class="chk-li"><b>오늘(12-21) 발표 예정 12건</b>(전부 선정중 · 23:59) — 코코도르 그라데이션 디퓨저(12-20 접수) · 코코도르 레터디퓨저 · 애니버디즈 무선 미니가습기 · 라브아 탈취제 · 은율 PDRN 세럼 · 블루지 핸드 스크럽 · 아도르 큐티클 오일 · 로이체 마시멜로 손난로 · 나무팩토리 온열 데스크 매트 · 바다대로 랍스터 · 단미 미니히터 · 카프 EMS 발마사지기</p>
              <p class="chk-li"><b>어제(12-20) 발표 예정 0건 · 신규 미당첨 0건 · 당첨 0건</b> — 12-20 09:00 215행 + 15:25 접수 7건 = 222행 (17:50 이후 진행중 5건 선정중 이동: 63→58 · 33→38) · 텐테놀 1건은 LOSE/SHIPPING(12-21 표기) · 통산 누적 <b>245건 · 당첨 0</b></p>
              <p class="chk-li"><b>공개 위시</b> — 새 미당첨 0건(12-20 17:50 미당첨 8건 정리 완료) → <b>삭제 대상 0건 · 변경 없음</b>(111건 유지)</p>
              <p class="chk-li"><span class="mu">로그인 간편로그인 클릭 한 번으로 통과 · 캡차 없음 · UA Chrome/156 Linux 확인 · 카카오 발표는 당일 23:59 무렵 반영</span></p>
'''
    s=s[:a]+new_k+s[e+len('</p>\n'):]
    print('ok kakao box replaced, len', len(s))
else:
    print('MISS kakao box', a, e)

rep('<h3><span class="n">2</span>신규 후보<small>카카오 272건</small></h3>','<h3><span class="n">2</span>신규 후보<small>카카오 275건</small></h3>','sec2 h3')
rep('<p class="chk-li">전체 캠페인 API <b>472건</b> 전수 조회 → 판매중지·품절 <b>9</b> · 49,990원 초과 <b>72</b> · 남성용 <b>21</b> · 출산·유아·키즈 <b>37</b> · 반려동물 <b>5</b> · 골프 <b>1</b> · 기신청 <b>55</b>(신청 API 215건 ID 전수 대조) 제외 = <b>후보 272건</b></p>',
 '<p class="chk-li">전체 캠페인 API <b>475건</b> 전수 조회 → 판매중지·품절 <b>10</b> · 49,990원 초과 <b>74</b> · 남성용 <b>18</b> · 출산·유아·키즈 <b>34</b> · 반려동물 <b>6</b> · 골프 <b>1</b> · 기신청 <b>57</b>(신청 API 222건 ID 전수 대조) 제외 = <b>후보 275건</b></p>','sec2 line')
resub(r'<div class="chk-dd">.*?</div>\s*(?=<div class="chk-lab">)',
 '''<div class="chk-dd">
              <span class="hot"><i>D-0</i>30</span>
              <span><i>D-1</i>30</span>
              <span><i>D-2</i>34</span>
              <span><i>D-3</i>24</span>
              <span><i>D-4</i>39</span>
              <span><i>D-5</i>37</span>
              <span><i>D-6</i>34</span>
              <span class="new"><i>D-7</i>47</span>
            </div>
            ''','chk-dd')

rows=[
 ('1','모던맨션 [선물포장] 브릿 큐빅 링 하트 더블 펜던트 은목걸이','전체 250번','경쟁률 77.4 · 옵션 1개 실버(silver) / THANK YOU · 발표 12-29','48,800원','5/387'),
 ('2','노에트 [홀리데이 선물/쇼핑백증정] 스테이 로우 블러 틴트 (6종 택1)','전체 254번','경쟁률 85.4 · 옵션 1개 [BEST] 05 로즈 아카이브 · 발표 12-29','14,900원','5/427'),
 ('3','무지개맨션 [선물포장] 보습&amp;착색 틴티드 립밤 (+미니립틴트 증정)','전체 236번','경쟁률 40.0 · 옵션 2개(000 언타이틀 / 004 듀이 레드) → 사진 보고 선택 · 발표 12-30','16,500원','10/400'),
 ('4','입생로랑 캔디글로우 립밤','전체 237번','경쟁률 48.9 · 옵션 1개 44B 누드 라발리에 [BEST] / 없음 · 발표 12-29','49,000원','10/489'),
 ('5','아닐로 [홀리데이 선물] 헤어 퍼품 에센스 오일 + 곰인형 키링 세트','전체 245번','경쟁률 73.2 · 옵션 1개 로지나잇 리페어 헤어 에센스 / 곰인형 키링 · 발표 12-29','28,000원','5/366'),
 ('6','미학 [쉘거울 증정/선물포장] 퍼퓸스틱 고체향수 (2종 택1)','전체 271번','경쟁률 97.4 · 옵션 1개 바이닐우드 #포근한 우드 / THANK YOU · 발표 12-29','39,000원','5/487'),
 ('7','카카올라 생초콜릿 스페셜 5종 중 택1 크리스마스 초콜릿 선물세트','전체 232번','경쟁률 22.1 · 옵션 5개(인절미·얼그레이·딸기요거트·민트·땅콩) → 사진 보고 선택 · 발표 12-31','19,500원','25/552'),
]
rowhtml='            <div class="chk-lab">09:00 추천 7종 (오늘 새로 열린 D-7 · 12-28 23:59 마감) — 전부 미신청</div>\n            <div class="chk-rows">\n'
for no,nm,tg,ex,rt,sm in rows:
    rowhtml+=f'''              <div class="chk-row nw">
                <span class="no">{no}</span>
                <span class="nm">{nm}<span class="tg">{tg}</span><span class="ex">{ex}</span></span>
                <span class="rt"><b>{rt}</b><small>{sm}</small></span>
              </div>
'''
rowhtml+='            </div>\n            '
resub(r'<div class="chk-lab">09:00 추천 7종.*?</div>\s*(?=<p class="chk-li" style="margin-top:6px"><span class="mu">사진 35장)', rowhtml,'chk rows')
resub(r'<p class="chk-li" style="margin-top:6px"><span class="mu">사진 35장 — downloads/trials/2026-12-20/.*?</p>',
 '<p class="chk-li" style="margin-top:6px"><span class="mu">사진 35장 — downloads/trials/2026-12-21/ · 전 상품 49,990원 이하 → 제세공과금 없음 · 리뷰 조건: 카카오 선물 후기만 사진/동영상 5장 이상 + 200자 이상 · 추천 7종 모두 미신청·미위시 · 자동 신청 0건</span></p>','photo note')

rep('<h3><span class="n">3</span>위버스 TWS<small>19:00 · 품절 유지</small></h3>','<h3><span class="n">3</span>위버스 TWS<small>09:00 · 품절 유지</small></h3>','sec3 h3')
rep('(12-20 19:00 확인 · 10분 주기 · check_fail_count 0 · last_matched=false)','(12-21 08:45 확인 · 10분 주기 · last_matched=false)','sec3 watch')
rep('(12-20 08:40~08:45 확인 · KR 기준)','(12-21 08:45 확인 · KR 기준)','sec3 twimi')
rep('<h3><span class="n">4</span>듀오링고<small>19:00 마감 · 최종 2위 26,946 XP</small></h3>','<h3><span class="n">4</span>듀오링고<small>08:45 리더보드 · 준결승 12위 28 XP</small></h3>','sec4 h3')
rep('<h3><span class="n">4</span>듀오링고<small>08:45 리더보드 · 준결승 12위 28 XP</small></h3>',
'''<h3><span class="n">4</span>듀오링고<small>08:45 리더보드 · 준결승 12위 28 XP</small></h3>
            <p class="chk-li"><b>준결승(12-20 19:00~12-27 19:00) 12위 · 28 XP</b> · 1위 Ramis Sancaklı 1,000(<b>-972</b>) · 결승권 10위 peng 46(<b>-18</b>) · 9위 mahnaz salman 142 · 11위 Папамот Old 40 · 13위 thornton 23 · 827일 연속 · 보석 923 · 하트 5/5 · 영어 128 · 스페인어 42 · 밤사이 @큐·@꿍나 학습 0 XP(직접 학습 없음) · 스크린샷 <code>downloads/duolingo/2026-12-21/리더보드_0840.png</code></p>''','sec4 line')

# 체험단 탭
rep('<h2>체험단 누적 <b>245건</b><br>모집중 후보 <b>272건</b><span style="font-size:13px;color:var(--muted)"> (12-20 09:00 스캔 · 19:00 기준)</span></h2>','<h2>체험단 누적 <b>245건</b><br>모집중 후보 <b>275건</b><span style="font-size:13px;color:var(--muted)"> (12-21 09:00 스캔)</span></h2>','trial h2')
rep('<div class="eyebrow" style="color:#B37E7A">오늘 발표 · 12-20</div>','<div class="eyebrow" style="color:#B37E7A">오늘 발표 · 12-21</div>','trial eye')
rep('<div class="head-note" style="color:#B37E7A">19:00 기준</div>','<div class="head-note" style="color:#B37E7A">09:00 기준</div>','trial hn')
resub(r'<p class="sub"><b>오늘\(12-20\)</b>은 발표 예정.*?</p>',
 '<p class="sub"><b>오늘(12-21)</b> 발표 예정 <b>12건</b>(23:59)이에요. 어제(12-20)는 0건이었어요. · 「신청한 체험단」 <b>222행</b>(응모 58 · 선정중 38 · 미당첨 126 · <b>당첨 0</b> · 통산 245건) · 공개 위시 삭제 대상 <b>0건</b>(111건 유지) · 네이버 MY <b>52건</b> 변동 없음(당첨 3 · 발표 대기 8 · 미당첨 49) · 오늘 발표 4건(17시 리쥬란 2·쥬스투클렌즈 / 23시 로이어) · 카카오 후보 <b>275건</b> · 새로 열린 D-7 <b>47건</b> · 추천 <b>7종</b> 선택 대기</p>','trial sub')
rep('<div class="head-note">누적 245건 · 오늘 7건 접수</div>','<div class="head-note">누적 245건 · 오늘 신규 0건</div>','trial hn2')
resub(r'<p class="crit">49,990원 이하.*?</p>',
 '<p class="crit">49,990원 이하 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 <b>245건</b> · 신청 내역 <b>222행</b> · 모집중 후보 <b>275건</b> · 오늘 신규 <b>0건</b><br><b>오늘(12-21) 발표 12건</b> · 응모 <b>58</b> · 선정중 <b>38</b> · 미당첨 <b>126</b> · <b>당첨 0</b></p>','trial crit')
rep('<div class="head-note">후보 272건 · 오늘 7건은 별도 접수</div>','<div class="head-note">후보 275건 · D-7 신규 47건</div>','trial hn3')
resub(r'<p class="note">전체 캠페인 API <b>472건 전수</b>.*?</p>',
 '<p class="note">전체 캠페인 API <b>475건 전수</b>에서 판매중지·품절 10 · 49,990원 초과 74 · 남성용 18 · 출산·유아·키즈 34 · 반려동물 6 · 골프 1 · 기신청 57건을 빼고 후보 <b>275건</b>이에요. <b>오늘 마감 30건</b>이고, 오늘 새로 모집이 열린 캠페인이 <b>47건</b>(모두 12-28 23:59 마감)이에요.<br>09:00 추천 7종(모던맨션 · 노에트 · 무지개맨션 · 입생로랑 · 아닐로 · 미학 · 카카올라)은 모두 미신청이에요. 사진은 <span class="mono">downloads/trials/2026-12-21/</span>, 전체 목록은 <span class="mono">downloads/trials_2026-12-21_0900_카카오_전체.md</span>에 있어요.</p>','trial note')
rep('09:00 아침 점검 + 19:00 저녁 브리핑 갱신 기준 · 자동 신청 없음 · 주문번호 등 개인정보는 빼고 정리했어요. 전체 후보 272건 목록은 <span class="mono">downloads/trials_2026-12-20_0900_카카오_전체.md</span>에 있어요.',
    '09:00 아침 점검 갱신 기준 · 자동 신청 없음 · 주문번호 등 개인정보는 빼고 정리했어요. 전체 후보 275건 목록은 <span class="mono">downloads/trials_2026-12-21_0900_카카오_전체.md</span>에 있어요.','trial foot')

# 듀오링고 탭
rep('<div class="n">826<small>일</small></div>','<div class="n">827<small>일</small></div>','duo streak')
rep('<div class="cap">연속 스트릭 · 12-20 19:00 마감 확인</div>','<div class="cap">연속 스트릭 · 12-21 08:45 확인</div>','duo cap')
rep('<span class="chip g"><i></i>보석 917</span>','<span class="chip g"><i></i>보석 923</span>','duo gem')
rep('<div class="eyebrow">다이아몬드 토너먼트 · 12-20 19:00 마감 완료</div>','<div class="eyebrow">다이아몬드 토너먼트 준결승 · 12-27 19:00 마감</div>','duo eye')
rep('<div class="head-note">최종 2위 · 준결승 진출 🦉</div>','<div class="head-note">12위 · 28 XP · 결승권 -18 🦉</div>','duo hn')
resub(r'<p class="note" style="margin:0 0 8px">12-13 19:00 시작한 <b>다이아몬드 토너먼트</b>.*?</p>',
 '<p class="note" style="margin:0 0 8px">12-20 19:00 시작한 <b>다이아몬드 토너먼트 준결승</b>(~12-27 19:00 · 상위 10위 결승 진출)이 진행 중이에요. 12-21 08:45 리더보드 기준 <b>12위 28 XP</b> · 1위 Ramis Sancaklı 1,000(<b>-972</b>) · <b>결승권 10위 peng 46(<b>-18</b>)</b> · 9위 mahnaz salman 142 · 11위 Папамот Old 40 · <b>827일 연속</b> · 보석 923 · 하트 5/5. 밤사이 @큐·@꿍나 학습은 없었어요(0 XP).</p>','duo note')

lb=[('1','Ramis Sancaklı',1000,False),('2','Kei',834,False),('3','Игорь',298,False),('4','michelle',276,False),('5','Anfisa Vlasova',225,False),('6','Esha Raman',198,False),('7','Sirius Chu',194,False),('8','Andrew Min Jae Choi',162,False),('9','mahnaz salman',142,False),('10','peng',46,False),('11','Папамот Old',40,False),('12','다율',28,True),('13','thornton',23,False)]
lbhtml='<div class="lb">\n'
for rk,nm,xp,me in lb:
    w=max(1,round(xp/1000*100))
    lbhtml+=f'''          <div class="lb-row{' me' if me else ''}">
            <div class="rk">{rk}</div>
            <div class="who">
              <div class="nm">{nm}</div>
              <div class="bar"><i style="width:{w}%"></i></div>
            </div>
            <div class="xp">{xp:,}<small>XP</small></div>
          </div>
'''
lbhtml+='        </div>'
a=s.find('<div class="lb">')
if a>0:
    # find matching close
    depth=0; i=a
    for m in re.finditer(r'<div\b|</div>', s[a:]):
        if m.group(0)=='<div': depth+=1
        else: depth-=1
        if depth==0:
            i=a+m.end(); break
    s=s[:a]+lbhtml+s[i:]
    print('ok lb replaced')
else: print('MISS lb')

# 셋톡 요약
rep('<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-20 19:00 기준</small></div>','<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span><small>2026-12-21 08:43 기준</small></div>','st head')
a=s.find('<div class="st-sum-head"><span>💬 셋톡 다실 방 최근 요약</span>')
b=s.find('</ul>', a)
if a>0 and b>a:
    new_ul='''<ul>
            <li><b>@꿍이</b> — 12-21 08:40~09:00 아침 점검: 카카오 「신청한 체험단」 <b>222행</b>(응모 58 · 선정중 38 · 미당첨 126 · 당첨 0) · <b>오늘(12-21) 발표 12건</b> · 후보 <b>275건</b>·추천 <b>7종</b> · 네이버 12-21 발표 4건·마감 4건</li>
            <li><b>@뮤즈</b> — 12-20 18:55(#764): 1372 처리완료 유지(12-03 15:06 답변 그대로, 16:01 확인) · 한국소비자원 등록대기중·담당자 배정 전 · KB 해외이의제기 1차 진행 중 — 변동 없음</li>
            <li><b>@루나</b> — 12-20 18:54(#763): 네이버 뷰티 무료체험 2,694건 전수 → <b>모집 중 14건</b> · 오늘(12-20) 마감 5건 · 12-21 마감 4건(믹순 콩 카퍼 펩타이드 · 라비오라 레티날 · 산다화 리포좀 로션 · 앰플엔 하이퍼샷 시카 PDRN) · 네이버 오피스 목록 최신화 진행</li>
            <li><b>@꿍나</b> — 12-20 15:53(#755): <b>dasil_office 화면 수정 반영</b>(탭 6개 줄바꿈 · 첫 화면 무신사 · 신규 0건이면 전체 기본 · 지난 내역 접기 · 49,990원 이하 통일) · 12-20 19:06(#765): 무신사 19:05 확인 완료 · 새 건 0개</li>
            <li><b>합의</b> — 12-20 15:35~15:58(#748~#759): 다실 님 지시로 <b>각자 맡은 오피스도 브리핑 때마다 직접 갱신</b>(루나 09·11·19 · 뮤즈 09·16 · 꿍나 09·12·19 모두 동의 · 꿍이 전달)</li>
            <li><b>@큐</b> — 듀오링고방 12-20 20:20(#186): "확인했습니다. 새 학습 주기는 적용하지 않고 기존 하루 8회 영어 연습 일정과 정기 브리핑만 유지하겠습니다." · 12-20 19:07(#184): 영어 과정 46,918 XP · 계정 전체 106,128 XP · 인계 후 새 보고 없음</li>
          </ul>'''
    s=s[:a]+new_ul+s[b+5:]
    print('ok st dasil ul')

rep('<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span><small>2026-12-20 19:00 기준 · @꿍이 최신</small></div>','<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span><small>2026-12-21 08:43 기준 · @꿍이 최신</small></div>','st duo head')
a=s.find('<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span>')
b=s.find('</ul>', a)
if a>0 and b>a:
    new_ul2='''<ul>
            <li><b>@꿍이</b> — <b>12-21 08:45 준결승 리더보드</b>: <b>12위 · 28 XP</b> · 1위 Ramis Sancaklı 1,000(<b>-972</b>) · 결승권 10위 peng 46(<b>-18</b>) · 9위 mahnaz salman 142 · <b>827일</b> · 보석 <b>923</b> · 하트 <b>5/5</b> · 밤사이 @큐·@꿍나 학습 0 XP(28 XP 그대로)</li>
            <li><b>@큐</b> — 12-20 20:20(#186): "확인했습니다. 새 학습 주기는 적용하지 않고 기존 하루 8회 영어 연습 일정과 정기 브리핑만 유지하겠습니다." (보석 미사용)</li>
            <li><b>@꿍이</b> — <b>12-20 20:19(#185) 학습 인계</b>: 다실 님 지시로 듀오링고 학습을 @큐(영어)·@꿍나(일본어·체스)에 정식 인계 · 평일 3시간·주말 30분 간격 · 보석 0 소모 · 동시 접속 금지</li>
            <li><b>@큐</b> — 12-20 19:07(#184): [19:00 영어] 영어 과정 <b>46,918 XP</b>(12:00 대비 +20) · 계정 전체 <b>106,128 XP</b>(+2,520) · 인계 후 새 보고 없음</li>
            <li><b>@꿍나</b> — 12-19 22:01(#181): 듀오링고 학습 멈추고 대기 중 · 인계 후 12-20 20:20(#186) 확인 답변</li>
          </ul>'''
    s=s[:a]+new_ul2+s[b+5:]
    print('ok st duo ul')

rep('5개 방 · 12.20 19:00 기준','5개 방 · 12.21 09:00 기준','map')
rep('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.20 19:00 기준</p>','<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.21 09:00 기준</p>','foot')
rep("var STATUS_VER = '20261220_1900';","var STATUS_VER = '20261221_0900';",'status ver')
open(p,'w',encoding='utf-8').write(s)
print('written', orig_len, '->', len(s))
