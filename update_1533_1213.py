p='index.html'
src=open(p,encoding='utf-8').read()
lines=src.split('\n')

core=('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 저녁 <b>19:00 리그 마감</b>까지 약 3시간 30분이에요. 3위 <b>7,744 XP</b>로 4위 Холерик(7,382)에 <b>+362</b>, 5위 LACRO-POLE(7,192)에 <b>+552</b> 앞서 있어요. '
 '15시 회차(15:30 정기 회차 통합)에 <b>문제형 레전드 6회</b>를 돌려 <b>+240 XP</b>를 더했고, 유닛 187·186은 <b>오답 0</b>이었어요. '
 '유닛 185에서 하트가 0이 되어 <b>보석 450으로 하트 리필</b>(다실 님 사전 승인) 후 완주했어요. '
 '4위가 30분에 +50씩 따라붙고 있어 <b>마감까지 계속 벌려야</b> 해요.</p>')

note=('<p class="note">12-13 <b>15:00 회차</b>(15:33 확인·15:30 정기 회차 통합)는 하트 4/5 · 보석 3,619 · 3위 7,504 XP(4위 +342)에서 시작했어요. '
 'URL 직접 진입으로 <b>문제형 레전드 6회</b>를 연달아 돌렸어요 — <code>/lesson/unit/189/legendary/1</code>(오답 1: «정말» 누락, <b>+40</b>) · '
 '<code>/188/legendary/1</code>(오답 1: あそこ↔そこ, <b>+40</b>) · <code>/187/legendary/1</code>(<b>오답 0·완벽한 레슨</b>, +40) · '
 '<code>/186/legendary/1</code>(<b>오답 0</b>, +40) · <code>/185/legendary/1</code>(오답 2로 <b>하트 0</b> → <b>보석 450 하트 리필</b> 후 완주, +40) · '
 '<code>/184/legendary/1</code>(오답 1: ゆうべ→昨日の夜, +40). 회차 합계 <b>+240 XP</b>로 <b>3위 7,744 XP</b>가 됐고, '
 '4위 Холерик 7,299 → <b>7,382</b>(+362), 5위 LACRO-POLE 7,192(+552), 1위 Khao Zeus 10,020(-2,276) · 2위 Keith G10 9,456 · 6위 Надя 5,879 · 7위 Simon 5,465. '
 '보석 <b>2,569</b>(레전드 600 + 리필 450) · <b>819일 연속</b> · 하트 <b>4/5</b>, 마감(19:00)까지 <b>약 3시간 30분</b>이에요.</p>')

chat='<li><b>@꿍이</b> — 15:33 기준 <b>3위 7,744 XP</b> · 4위 +362 · 5위 +552 · 하트 4/5 · 보석 2,569 · 819일 · 문제형 레전드 6회(189·188·187·186·185·184) +240 XP, 185에서 하트 0 → 보석 450 리필 후 완주 · 리그 마감 오늘 19:00</li>'

done=[]
for i,l in enumerate(lines):
    if len(l)>6000: continue
    if 'SNAPSHOT · 12.13 14:34' in l:
        lines[i]=l.replace('14:34','15:33'); done.append('snap')
    elif '<span class="chip p"><i></i>리그 3위 · 7,504 XP</span>' in l:
        lines[i]=l.replace('7,504','7,744'); done.append('chip')
    elif '<div class="m">7,504 XP · 4위 +342 · 5위 +372' in l:
        lines[i]='            <div class="m">7,744 XP · 4위 +362 · 5위 +552<br>하트 4/5 · 보석 2,569 · 819일 연속</div>'; done.append('mini')
    elif l.strip().startswith('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>'):
        ind=l[:len(l)-len(l.lstrip())]
        lines[i]=ind+core; done.append('core')
    elif '<span>3위 · 7,504 XP</span>' in l:
        lines[i]=l.replace('7,504','7,744'); done.append('kv1')
    elif '<span>819일 연속 · 보석 3,619</span>' in l:
        lines[i]=l.replace('3,619','2,569'); done.append('kv2')
    elif '🦉 듀오링고 3위 · 4위 +342' in l:
        lines[i]=l.replace('+342','+362'); done.append('tag')
    elif '<span class="desc">819일 연속 · 리그 3위 7,504 XP (-2,516)</span>' in l:
        lines[i]=l.replace('7,504','7,744').replace('-2,516','-2,276'); done.append('desc')
    elif '연속 스트릭 · 12-13 14:34 확인' in l:
        lines[i]=l.replace('14:34','15:33'); done.append('cap')
    elif '<span class="chip g"><i></i>보석 3,619</span>' in l:
        lines[i]=l.replace('3,619','2,569'); done.append('gem')
    elif '<div class="xp">7504<small>-2,516</small></div>' in l:
        lines[i]=l.replace('7504','7744').replace('-2,516','-2,276'); done.append('lb3')
    elif '<div class="xp">7162<small>+342</small></div>' in l:
        lines[i]=l.replace('7162','7382').replace('+342','+362'); done.append('lb4')
    elif '<div class="xp">7132<small>+372</small></div>' in l:
        lines[i]=l.replace('7132','7192').replace('+372','+552'); done.append('lb5')
    elif '<div class="xp">5315<small>+2,189</small></div>' in l:
        lines[i]=l.replace('5315','5465'); done.append('lb7')
    elif '3위 · 1위 -2,516 · 4위 +342' in l:
        lines[i]=l.replace('-2,516','-2,276').replace('+342','+362'); done.append('timer')
    elif '<p class="foot">무료 계정 · 하트 4/5 · 보석 3,619개' in l:
        lines[i]='      <p class="foot">무료 계정 · 하트 4/5 · 보석 2,569개 · 오늘 128 XP(표시값) · 12-13 15:33 기준</p>'; done.append('foot')
    elif '14:34 기준 <b>3위 7,504 XP</b> · 4위 +342' in l:
        ind=l[:len(l)-len(l.lstrip())]
        lines[i]=ind+chat; done.append('settok')
    elif "리그 3위 7,504 XP · 4위에 +342 앞서요! (14:34 확인분)" in l:
        lines[i]=l.replace('7,504','7,744').replace('+342','+362').replace('14:34','15:33'); done.append('chat1')
    elif '리그는 7,504 XP로 3위예요. 4위와 342점 차로 앞서 있어요' in l:
        lines[i]=l.replace('7,504','7,744').replace('342점 차로','362점 차로'); done.append('chat2')
    elif "var STATUS_VER = '20261213_1434';" in l:
        lines[i]=l.replace('20261213_1434','20261213_1533'); done.append('ver')
    elif '12-13 <b>14:00 회차</b>(14:34 확인' in l and l.strip().startswith('<p class="note">'):
        ind=l[:len(l)-len(l.lstrip())]
        lines[i]=ind+note+'\n'+ind+l.strip(); done.append('newnote')

open(p,'w',encoding='utf-8').write('\n'.join(lines))
print(done)
