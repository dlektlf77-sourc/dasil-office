# 다실 오피스 동기화 — 2026-12-21 12:00 낮 점검 (카카오 체험단 신규 0 · 발표 13건 미당첨 · 위시 15건 정리)
import re, sys
p='index.html'
s=open(p, encoding='utf-8').read()
def rep(old,new,label=None):
    global s
    n=s.count(old)
    if n==0:
        print('MISS', label or old[:70]); return
    s=s.replace(old,new)
    print('ok',n,label or old[:40],'LEN',len(s))
def resub(pat,new,label=None,flags=re.S):
    global s
    s2,n=re.subn(pat,lambda m:new,s,flags=flags)
    s=s2; print('re',n,label or pat[:40],'LEN',len(s))

rep("var STATUS_VER = '20261221_0900';","var STATUS_VER = '20261221_1200';",'STATUS_VER')
rep('SNAPSHOT · 12.21 09:00','SNAPSHOT · 12.21 12:00','snap')
rep('<div class="head-note">09:00 아침 기준</div>','<div class="head-note">12:00 낮 기준</div>','headnote')
rep('<span class="chip a"><i></i>카카오 오늘 발표 12건 대기</span>','<span class="chip a"><i></i>카카오 발표 13건 미당첨 · 위시 15건 정리</span>','chip')

resub(r'<p class="sub" style="margin-top:8px">🌸 <b>체험단</b>.*?</p>',
 '<p class="sub" style="margin-top:8px">🌸 <b>체험단</b> · 카카오 「신청한 체험단」 <b>229행</b>(응모 65 · 선정중 25 · 미당첨 139 · 당첨 0) · <b>오늘(12-21) 발표 예정 12건 전원 미당첨</b>(조기 게시) + <b>조기 미당첨 1건</b>(마스마룰즈 홀리데이 파우치) · 오전 <b>7건 접수</b>(통산 252건) · 공개 위시 미당첨 <b>15건 삭제</b>(활성 103건) · 09:00 이후 신규 캠페인 <b>0건</b> · 후보 <b>268건</b> · 다음 발표 12-22 14건 · 12-23 10건 · 12-24 1건 · 네이버 MY 52건(당첨 3 · 오늘 발표 4건: 리쥬란 2·쥬스투클렌즈 17시·로이어 23시)</p>','체험단')

resub(r'<p class="sub" style="margin-top:8px">☀️ <b>오늘의 점검</b>.*?</p>',
 '<p class="sub" style="margin-top:8px">☀️ <b>오늘의 점검</b> · 12-21 11:50~12:00 <b>낮 점검</b> — 전체 캠페인 <b>475건</b> 전수(09:00과 동일 · 신규 0 · 사라진 0) → 후보 <b>268건</b> · D-0 30 · D-1 30 · D-2 33 · D-3 24 · D-4 37 · D-5 37 · D-6 34 · D-7 43 · <b>낮 12시 신규 0건</b> · 「신청한 체험단」 <b>229행</b>(3페이지 전수: 응모 65 · 선정중 25 · 미당첨 139 · 당첨 0) · <b>12-21 발표 12건 전원 미당첨</b> + <b>조기 1건</b>(마스마룰즈 · 12-23 예정 → LOSE) · <b>공개 위시 118건 전수 → 미당첨 15건 삭제</b>(신규 13 + 기존 누락 2) → 활성 <b>103건</b> · 다음 발표 12-22 14건 · 12-23 10건 · 12-24 1건 · 자동 신청 0건</p>','오늘의점검')

rep('🧾 <b>오늘 정리된 것</b> · 카카오 오늘 발표 <b>12건</b> 대기 · 후보 <b>275건</b>·추천 <b>7종</b> · 듀오링고 준결승 <b>12위 28 XP</b> · 위버스샵 TWS 키링 4종 품절 유지·신유 키트 구매 가능·TWIMI 3/14 판매',
    '🧾 <b>오늘 정리된 것</b> · 카카오 오늘 발표 <b>12건 + 조기 1건 전원 미당첨</b> · 위시 미당첨 <b>15건 삭제</b>(활성 103건) · 오전 <b>7건 접수</b>(통산 252건) · 09:00 이후 신규 0건 · 후보 <b>268건</b> · 듀오링고 준결승 <b>12위 28 XP</b> · 위버스샵 TWS 키링 4종 품절 유지·신유 키트 구매 가능·TWIMI 3/14 판매','오늘정리')
rep('⚠️ <b>남은 확인</b> · 오늘 23:59 카카오 발표 12건 · 네이버 12-21 발표 4건(17시·23시)·마감 4건 ·',
    '⚠️ <b>남은 확인</b> · 다음 카카오 발표 12-22 14건·12-23 10건·12-24 1건 · 네이버 12-21 발표 4건(17시·23시)·마감 4건 ·','남은확인')

rep('<small>12.21 09:00 아침 갱신 · 준결승 12위 28 XP · 827일 · 카카오 오늘 발표 12건</small>',
    '<small>12.21 12:00 낮 갱신 · 준결승 12위 28 XP · 827일 · 카카오 발표 13건 미당첨·위시 15건 정리</small>','chk small')
rep('<h3><span class="n">1</span>발표 결과<small>오늘(12-21) 12건 예정</small></h3>',
    '<h3><span class="n">1</span>발표 결과<small>오늘 12건 + 조기 1건 전원 미당첨</small></h3>','sec1 h3')

a=s.find('<div class="bt">카카오 선물하기 · 「신청한 체험단」 <b>222행 전수 확인</b> (3페이지 · 12-21 08:45 기준)</div>')
end_marker='</p>\n            </div>\n            <div class="chk-box">\n              <div class="bt">네이버 MY'
e=s.find(end_marker, a)
print('DBG kakao box', a, e)
if a>0 and e>a:
    new_k = '''              <div class="bt">카카오 선물하기 · 「신청한 체험단」 <b>229행 전수 확인</b> (3페이지 · 12-21 12:00 기준)</div>
              <div class="chk-num"><b>응모 65</b><b>선정중 25</b><b>미당첨 139</b><b>당첨 0</b></div>
              <p class="chk-li">신청 API 상태 집계: <b>응모 진행중 65</b> · <b>선정중 25</b> · <b>미당첨 139</b>(SHIPPING 21 · REVIEW_WRITING 80 · COMPLETED 38) · <b>WIN 0</b></p>
              <p class="chk-li"><b>12-21 발표 예정 12건 → 전원 미당첨</b>(조기 게시 · LOSE/SHIPPING) — 코코도르 그라데이션 디퓨저 · 코코도르 레터디퓨저 · 애니버디즈 빵빵이 무선 미니가습기 · 라브아 대용량 퍼퓸 실내 탈취제 · 은율 PDRN 버블 코어 액티브 세럼 · 블루지 핸드 스크럽 · 아도르 퍼퓸 큐티클 오일 · 로이체 마시멜로우 손난로 · 나무팩토리 손시림 ZERO 온열 데스크 매트 · 바다대로 캐나다 자숙 랍스터 · 단미 온풍기 PTC 미니히터 · 카프 무선 EMS 저주파 발마사지기 패드</p>
              <p class="chk-li"><b>조기 미당첨 1건 추가</b> — 마스마룰즈 홀리데이 파우치 2종 &amp; 진주리본 키링(12-13 신청 · 발표 예정 12-23 → LOSE/SHIPPING) · 09:00 대비 선정중 38→25 · 미당첨 126→139 · <b>오전 7건 접수</b>(입생로랑 · 미학 · 얼라인랩 · 닥터엘시아 클렌징밤 · 코스알엑스 2건 · 베베데코) 반영 통산 <b>252건</b> · 다음 발표 <b>12-22 14건 · 12-23 10건 · 12-24 1건</b></p>
              <p class="chk-li"><b>공개 위시</b> — 친구공개 <b>118건</b> 전수(더보기 끝까지) 대조 → 미당첨 <b>15건 삭제</b>(신규 13 + 기존 누락 2: 안나수이 링루즈 · 리바이포유 핸드크림 · 토글 사용안함 전환) → 활성 <b>103건</b> · 남은 미당첨 0건</p>
              <p class="chk-li"><b>09:00 이후 신규 캠페인 0건</b> — 전체 캠페인 API 475건 그대로(신규 0 · 사라진 0) · 후보 268건 · 낮 12시 신규 안내 없음</p>
              <p class="chk-li"><span class="mu">로그인 간편로그인 세션 유지 · 캡차 없음 · UA Chrome/156 Linux 확인 · 12-21 11:50~12:00 점검</span></p>
'''
    s=s[:a]+new_k+s[e+len('</p>\n'):]
    print('ok kakao box replaced, len', len(s))
else:
    print('MISS kakao box')

rep('<h3><span class="n">2</span>신규 후보<small>카카오 275건</small></h3>',
    '<h3><span class="n">2</span>신규 후보<small>카카오 268건</small></h3>','sec2 h3')
rep('전체 캠페인 API <b>475건</b> 전수 조회 → 판매중지·품절 <b>10</b> · 49,990원 초과 <b>74</b> · 남성용 <b>18</b> · 출산·유아·키즈 <b>34</b> · 반려동물 <b>6</b> · 골프 <b>1</b> · 기신청 <b>57</b>(신청 API 222건 ID 전수 대조) 제외 = <b>후보 275건</b>',
    '전체 캠페인 API <b>475건</b> 전수 조회 → 판매중지·품절 <b>10</b> · 49,990원 초과 <b>74</b> · 남성용 <b>18</b> · 출산·유아·키즈 <b>34</b> · 반려동물 <b>6</b> · 골프 <b>1</b> · 기신청 <b>64</b>(신청 API 229건 ID 전수 대조) 제외 = <b>후보 268건</b>','sec2 line')

old_dd='''            <div class="chk-dd">
              <span class="hot"><i>D-0</i>30</span>
              <span><i>D-1</i>30</span>
              <span><i>D-2</i>34</span>
              <span><i>D-3</i>24</span>
              <span><i>D-4</i>39</span>
              <span><i>D-5</i>37</span>
              <span><i>D-6</i>34</span>
              <span class="new"><i>D-7</i>47</span>
            </div>'''
new_dd='''            <div class="chk-dd">
              <span class="hot"><i>D-0</i>30</span>
              <span><i>D-1</i>30</span>
              <span><i>D-2</i>33</span>
              <span><i>D-3</i>24</span>
              <span><i>D-4</i>37</span>
              <span><i>D-5</i>37</span>
              <span><i>D-6</i>34</span>
              <span class="new"><i>D-7</i>43</span>
            </div>'''
rep(old_dd,new_dd,'chk-dd')

rep('체험단 누적 <b>245건</b><br>모집중 후보 <b>275건</b><span style="font-size:13px;color:var(--muted)"> (12-21 09:00 스캔)</span>',
    '체험단 누적 <b>252건</b><br>모집중 후보 <b>268건</b><span style="font-size:13px;color:var(--muted)"> (12-21 12:00 점검)</span>','hero')
rep('<span class="chip a"><i></i>카카오 222행 · 오늘 7건 접수</span>',
    '<span class="chip a"><i></i>카카오 229행 · 오늘 7건 접수 · 위시 15건 정리</span>','hero chip')
rep('<span class="pn"><i></i>카카오</span>\n          <span class="pv">222<small>건</small></span>\n          <span class="pm">오늘 7건 접수 · 222행<br>오늘 발표 0건 · 다음 12-21</span>',
    '<span class="pn"><i></i>카카오</span>\n          <span class="pv">229<small>건</small></span>\n          <span class="pm">오늘 7건 접수 · 229행<br>12-21 발표 12건 + 조기 1건 미당첨</span>','plat k')

rep('<div class="head-note" style="color:#B37E7A">09:00 기준</div>','<div class="head-note" style="color:#B37E7A">12:00 기준</div>','today headnote')
rep('<p class="big">오늘 발표 0건 · <b>오늘 7건 접수 완료</b></p>','<p class="big">오늘 발표 12건 전원 미당첨 · <b>오늘 7건 접수 완료</b></p>','today big')
rep('<p class="sub"><b>오늘(12-21)</b> 발표 예정 <b>12건</b>(23:59)이에요. 어제(12-20)는 0건이었어요. · 「신청한 체험단」 <b>222행</b>(응모 58 · 선정중 38 · 미당첨 126 · <b>당첨 0</b> · 통산 245건) · 공개 위시 삭제 대상 <b>0건</b>(111건 유지) · 네이버 MY <b>52건</b> 변동 없음(당첨 3 · 발표 대기 8 · 미당첨 49) · 오늘 발표 4건(17시 리쥬란 2·쥬스투클렌즈 / 23시 로이어) · 카카오 후보 <b>275건</b> · 새로 열린 D-7 <b>47건</b> · 추천 <b>7종</b> 선택 대기</p>',
    '<p class="sub"><b>오늘(12-21)</b> 발표 예정 <b>12건</b>은 조기 게시로 <b>전원 미당첨</b>이에요 · <b>조기 미당첨 1건</b>(마스마룰즈 홀리데이 파우치 · 12-23 예정)도 확인했어요. · 「신청한 체험단」 <b>229행</b>(응모 65 · 선정중 25 · 미당첨 139 · <b>당첨 0</b> · 통산 252건) · 공개 위시 미당첨 <b>15건 삭제</b>(활성 103건) · 09:00 이후 신규 캠페인 <b>0건</b> · 카카오 후보 <b>268건</b> · 다음 발표 12-22 14건·12-23 10건·12-24 1건 · 네이버 MY <b>52건</b> 변동 없음(당첨 3 · 발표 대기 8 · 미당첨 49) · 오늘 발표 4건(17시 리쥬란 2·쥬스투클렌즈 / 23시 로이어)</p>','today sub')
rep('<span>카카오 누적 245건 · 신청 내역 222행 · 응모 63 · 선정중 33</span>',
    '<span>카카오 누적 252건 · 신청 내역 229행 · 응모 65 · 선정중 25</span>','today kv')

rep('<div class="head-note">누적 245건 · 오늘 신규 0건</div>','<div class="head-note">누적 252건 · 오늘 신규 0건</div>','phead headnote')
rep('누적 <b>245건</b> · 신청 내역 <b>222행</b> · 모집중 후보 <b>275건</b> · 오늘 신규 <b>0건</b><br><b>오늘(12-21) 발표 12건</b> · 응모 <b>58</b> · 선정중 <b>38</b> · 미당첨 <b>126</b> · <b>당첨 0</b>',
    '누적 <b>252건</b> · 신청 내역 <b>229행</b> · 모집중 후보 <b>268건</b> · 오늘 신규 <b>0건</b><br><b>오늘(12-21) 발표 12건 + 조기 1건 전원 미당첨</b> · 응모 <b>65</b> · 선정중 <b>25</b> · 미당첨 <b>139</b> · <b>당첨 0</b>','phead crit')
rep('<div><b>245</b><span>누적 신청</span></div>\n            <div><b>126</b><span>미당첨</span></div>',
    '<div><b>252</b><span>누적 신청</span></div>\n            <div><b>139</b><span>미당첨</span></div>','mini3')

rep('전체 캠페인 API <b>475건 전수</b>에서 판매중지·품절 10 · 49,990원 초과 74 · 남성용 18 · 출산·유아·키즈 34 · 반려동물 6 · 골프 1 · 기신청 57건을 빼고 후보 <b>275건</b>이에요. <b>오늘 마감 30건</b>이고, 오늘 새로 모집이 열린 캠페인이 <b>47건</b>(모두 12-28 23:59 마감)이에요.<br>09:00 추천 7종(모던맨션 · 노에트 · 무지개맨션 · 입생로랑 · 아닐로 · 미학 · 카카올라)은 모두 미신청이에요.',
    '전체 캠페인 API <b>475건 전수</b>에서 판매중지·품절 10 · 49,990원 초과 74 · 남성용 18 · 출산·유아·키즈 34 · 반려동물 6 · 골프 1 · 기신청 64건을 빼고 후보 <b>268건</b>이에요(12-21 12:00 점검 · 09:00 이후 신규 0건). <b>오늘 마감 30건</b>이고, 오늘 08:00 새로 열린 47건(모두 12-28 23:59 마감) 중 오전에 7건을 접수했어요.<br>09:00 추천 7종 중 4번 입생로랑·6번 미학은 접수 완료, 나머지 5종(모던맨션 · 노에트 · 무지개맨션 · 아닐로 · 카카올라)은 미신청이에요.','tab note')

rep('<div class="eyebrow">최근 접수 완료 · 12-20 7건 + 12-19 3건 + 12-16 14건</div>\n            <div class="head-note">12-20 7건이 맨 위 · 12-17·12-18은 노트 참고</div>',
    '<div class="eyebrow">최근 접수 완료 · 12-21 7건 + 12-20 7건 + 12-19 3건 + 12-16 14건</div>\n            <div class="head-note">12-21 7건이 맨 위 · 12-17·12-18은 노트 참고</div>','recent head')

new_rows = '''          <div class="rows">
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">베베데코 1+1 똑딱이 극세사 양털 무릎 망토 미니 담요 <span class="tag p">아이보리</span></div>
                <div class="s">12-21 접수 · 19,800원 · 발표 12-29 · 응모 진행중</div>
              </div>
              <div class="when">12-29</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">코스알엑스 레드 라이스 이노시톨 워시오프 필링 세럼 80ml <span class="tag p">옵션 없음</span></div>
                <div class="s">12-21 접수 · 발표 12-30 · 응모 진행중</div>
              </div>
              <div class="when">12-30</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">코스알엑스 레드 라이스 이노시톨 모공 딥 클렌저 150ml <span class="tag p">옵션 없음</span></div>
                <div class="s">12-21 접수 · 발표 12-30 · 응모 진행중</div>
              </div>
              <div class="when">12-30</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">닥터엘시아 [인플PICK!] 퓨어 그라인딩 저자극 클렌징 밤 <span class="tag p">옵션 없음</span></div>
                <div class="s">12-21 접수 · 17,500원 · 발표 2027-01-01 · 응모 진행중</div>
              </div>
              <div class="when">01-01</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">얼라인랩 리프핏브이 EMS 얼굴 마사지기 <span class="tag p">리프핏 브이</span></div>
                <div class="s">12-21 접수 · 39,800원 · 발표 12-29 · 응모 진행중</div>
              </div>
              <div class="when">12-29</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">미학 [쉘거울 증정/선물포장] 퍼퓸스틱 고체향수 <span class="tag p">바이닐우드 #포근한 우드 / THANK YOU</span></div>
                <div class="s">12-21 접수 · 39,000원 · 발표 12-29 · 응모 진행중</div>
              </div>
              <div class="when">12-29</div>
            </div>
            <div class="row">
              <i class="dot g"></i>
              <div class="body">
                <div class="t">입생로랑 캔디글로우 립밤 <span class="tag p">44B 누드 라발리에 [BEST] / 없음</span></div>
                <div class="s">12-21 접수 · 49,000원 · 발표 12-29 · 응모 진행중</div>
              </div>
              <div class="when">12-29</div>
            </div>
'''
i = s.find('<div class="eyebrow">최근 접수 완료 · 12-21 7건')
j = s.find('          <div class="rows">\n', i)
if i>0 and j>i:
    s = s[:j] + new_rows + s[j+len('          <div class="rows">\n'):]
    print('ok recent rows inserted')
else:
    print('MISS recent rows anchor', i, j)

rep('<div class="t">코코도르 그라데이션 디퓨저 500ml <span class="tag p">단일 옵션</span></div>\n                <div class="s">12-20 접수 · 발표 12-21 · 응모 진행중</div>',
    '<div class="t">코코도르 그라데이션 디퓨저 500ml <span class="tag p">단일 옵션</span></div>\n                <div class="s">12-20 접수 · 발표 12-21 · 미당첨</div>','cocodur lose')

old_tl = '''            <div class="tl-item on">
              <div class="d">12-20</div><div class="line"></div>
              <div class="c">카카오 <b>7건 접수 완료</b> (통산 245건) · 위시 미당첨 8건 삭제<span>265 먼슬리121 · 8 코코도르 · 41 오아 가습기 · 54 슬로우라운지 · 200 바이오던스 · 209 리필드 속눈썹 세럼 · 248 마르시끄 — 전부 응모 진행중 · 「신청한 체험단」 222행(응모 63 · 선정중 33 · 미당첨 126 · 당첨 0) · 친구공개 위시 111건 유지</span></div>
            </div>'''
new_tl = old_tl + '''
            <div class="tl-item on">
              <div class="d">12-21</div><div class="line"></div>
              <div class="c">오전 <b>7건 접수</b> (통산 252건)<span>4번 입생로랑 캔디글로우 · 6번 미학 퍼퓸스틱 · 75 베베데코 담요(아이보리) · 120 코스알엑스 필링 세럼 · 121 코스알엑스 모공 딥 클렌저 · 233 닥터엘시아 클렌징 밤 · 274 얼라인랩 리프핏브이 — 전부 응모 진행중</span></div>
            </div>
            <div class="tl-item on">
              <div class="d">12-21</div><div class="line"></div>
              <div class="c">낮 12시 점검 · <b>발표 12건 + 조기 1건 전원 미당첨</b> · 위시 15건 삭제<span>「신청한 체험단」 229행(응모 65 · 선정중 25 · 미당첨 139 · 당첨 0) · 09:00 이후 신규 캠페인 0건 · 후보 268건 · 친구공개 위시 118건 → 미당첨 15건 삭제(신규 13 + 기존 누락 2: 안나수이 링루즈 · 리바이포유 핸드크림) → 활성 103건 · 다음 발표 12-22 14건 · 12-23 10건 · 12-24 1건</span></div>
            </div>'''
rep(old_tl,new_tl,'timeline')

rep('<li><b>@꿍이</b> — 12-21 08:40~09:00 아침 점검: 카카오 「신청한 체험단」 <b>222행</b>(응모 58 · 선정중 38 · 미당첨 126 · 당첨 0) · <b>오늘(12-21) 발표 12건</b> · 후보 <b>275건</b>·추천 <b>7종</b> · 네이버 12-21 발표 4건·마감 4건</li>',
    '<li><b>@꿍이</b> — 12-21 12:00 낮 점검: 카카오 「신청한 체험단」 <b>229행</b>(응모 65 · 선정중 25 · 미당첨 139 · 당첨 0) · <b>오늘(12-21) 발표 12건 + 조기 1건 전원 미당첨</b> · 공개 위시 미당첨 15건 삭제(활성 103건) · 09:00 이후 신규 0건 · 오전 7건 접수(통산 252건) · 후보 268건 · 네이버 12-21 발표 4건·마감 4건</li>','settok sum')

open(p,'w',encoding='utf-8').write(s)
print('written', len(s))
