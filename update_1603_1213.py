p='index.html'
src=open(p,encoding='utf-8').read()
lines=src.split('\n')

core=('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 저녁 <b>19:00 리그 마감</b>까지 약 3시간 10분이에요. 3위 <b>7,824 XP</b>로 4위 Холерик(7,465)에 <b>+359</b>, 5위 LACRO-POLE(7,192)에 <b>+632</b> 앞서 있어요. '
 '15:30 회차에 <b>문제형 레전드 2회</b>(유닛 183·182)를 돌려 <b>+80 XP</b>를 더했어요. '
 '직전 실행이 183을 시작만 하고 끊겨 보석 100이 날아갔는데, 이번에 183을 <b>오답 0으로 완주</b>해 그 몫을 살렸어요. '
 '4위가 25분에 +68씩 따라붙고 있어 <b>마감까지 계속 벌려야</b> 해요.</p>')

note=('<p class="note">12-13 <b>15:30 회차</b>(15:51 확인)는 하트 3/5 · 보석 2,469 · 3위 7,744 XP(4위 +347)에서 시작했어요. '
 '직전 실행이 <code>/lesson/unit/183/legendary/1</code>을 시작만 하다 타임아웃으로 끊겨 <b>보석 100만 차감되고 XP는 없던 상태</b>였어요. '
 '이번에 183을 처음부터 다시 돌려 <b>오답 0 · 완벽한 레슨(+40 XP, 보석 100)</b>으로 완주했고, 이어 <code>/lesson/unit/182/legendary/1</code>도 <b>+40 XP</b>(보석 100)로 마쳤어요. '
 '182에서 «오늘 아침에 재미있는 게시물을…» 문제에 «오늘»을 빠뜨려 <b>오답 1</b>(하트 2/5)이 있었어요. '
 '회차 합계 <b>+80 XP</b>로 <b>3위 7,824 XP</b>가 됐고, 4위 Холерик 7,397 → <b>7,465</b>(<b>+359</b>), 5위 LACRO-POLE 7,192(+632), 6위 Надя <b>6,041</b>(+1,783), 1위 Khao Zeus 10,020(-2,196) · 2위 Keith G10 9,456 · 7위 Simon 5,465. '
 '보석 <b>2,269</b>(레전드 2회분 200) · <b>819일 연속</b> · 하트 <b>2/5</b>, 마감(19:00)까지 <b>약 3시간</b>이에요.</p>')

chat='<li><b>@꿍이</b> — 15:51 기준 <b>3위 7,824 XP</b> · 4위 +359 · 5위 +632 · 하트 2/5 · 보석 2,269 · 819일 · 문제형 레전드 2회(183 완벽한 레슨 · 182 +40) +80 XP · 직전 끊긴 183 재완주로 보석 100 손실 만회 · 리그 마감 오늘 19:00</li>'

done=[]
for i,l in enumerate(lines):
    if len(l)>6000: continue
    if 'SNAPSHOT · 12.13 15:33' in l:
        lines[i]=l.replace('15:33','15:51'); done.append('snap')
    elif '<span class="chip p"><i></i>리그 3위 · 7,744 XP</span>' in l:
        lines[i]=l.replace('7,744','7,824'); done.append('chip')
    elif '<div class="m">7,744 XP · 4위 +362 · 5위 +552' in l:
        lines[i]='            <div class="m">7,824 XP · 4위 +359 · 5위 +632<br>하트 2/5 · 보석 2,269 · 819일 연속</div>'; done.append('mini')
    elif l.strip().startswith('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>'):
        ind=l[:len(l)-len(l.lstrip())]
        lines[i]=ind+core; done.append('core')
    elif '<span>3위 · 7,744 XP</span>' in l:
        lines[i]=l.replace('7,744','7,824'); done.append('kv1')
    elif '<span>819일 연속 · 보석 2,569</span>' in l:
        lines[i]=l.replace('2,569','2,269'); done.append('kv2')
    elif '🦉 듀오링고 3위 · 4위 +362' in l:
        lines[i]=l.replace('+362','+359'); done.append('tag')
    elif '<span class="desc">819일 연속 · 리그 3위 7,744 XP (-2,276)</span>' in l:
        lines[i]=l.replace('7,744','7,824').replace('-2,276','-2,196'); done.append('desc')
    elif '연속 스트릭 · 12-13 15:33 확인' in l:
        lines[i]=l.replace('15:33','15:51'); done.append('cap')
    elif '<span class="chip p"><i></i>하트 4/5</span>' in l:
        lines[i]=l.replace('4/5','2/5'); done.append('heart')
    elif '<span class="chip g"><i></i>보석 2,569</span>' in l:
        lines[i]=l.replace('2,569','2,269'); done.append('gem')
    elif '<div class="xp">7744<small>-2,276</small></div>' in l:
        lines[i]=l.replace('7744','7824').replace('-2,276','-2,196'); done.append('lb3')
    elif '<div class="xp">7382<small>+362</small></div>' in l:
        lines[i]=l.replace('7382','7465').replace('+362','+359'); done.append('lb4')
    elif '<div class="xp">7192<small>+552</small></div>' in l:
        lines[i]=l.replace('+552','+632'); done.append('lb5')
    elif '<div class="xp">5879<small>+1,430</small></div>' in l:
        lines[i]=l.replace('5879','6041').replace('+1,430','+1,783'); done.append('lb6')
    elif '<div class="xp">5465<small>+2,189</small></div>' in l:
        lines[i]=l.replace('+2,189','+2,359'); done.append('lb7')
    elif '3위 · 1위 -2,276 · 4위 +362' in l:
        lines[i]=l.replace('-2,276','-2,196').replace('+362','+359'); done.append('timer')
    elif '<p class="foot">무료 계정 · 하트 4/5 · 보석 2,569개' in l:
        lines[i]='      <p class="foot">무료 계정 · 하트 2/5 · 보석 2,269개 · 오늘 128 XP(표시값) · 12-13 15:51 기준</p>'; done.append('foot')
    elif '15:33 기준 <b>3위 7,744 XP</b> · 4위 +362' in l:
        ind=l[:len(l)-len(l.lstrip())]
        lines[i]=ind+chat; done.append('settok')
    elif "리그 3위 7,744 XP · 4위에 +362 앞서요! (15:33 확인분)" in l:
        lines[i]=l.replace('7,744','7,824').replace('+362','+359').replace('15:33','15:51'); done.append('chat1')
    elif '리그는 7,744 XP로 3위예요. 4위와 362점 차로 앞서 있어요' in l:
        lines[i]=l.replace('7,744','7,824').replace('362점 차로','359점 차로'); done.append('chat2')
    elif "var STATUS_VER = '20261213_1533';" in l:
        lines[i]=l.replace('20261213_1533','20261213_1551'); done.append('ver')
    elif '12-13 <b>15:00 회차</b>(15:33 확인' in l and l.strip().startswith('<p class="note">'):
        ind=l[:len(l)-len(l.lstrip())]
        lines[i]=ind+note+'\n'+ind+l.strip(); done.append('newnote')

open(p,'w',encoding='utf-8').write('\n'.join(lines))
print(done)
