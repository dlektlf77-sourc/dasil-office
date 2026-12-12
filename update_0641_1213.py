p='index.html'
lines=open(p,encoding='utf-8').read().split('\n')

def rep(old,new):
    n=0
    for i,l in enumerate(lines):
        if len(l)>3000: continue
        if old in l:
            lines[i]=l.replace(old,new)
            n+=1
    return n

c=0
c+=rep('SNAPSHOT · 12.13 05:52','SNAPSHOT · 12.13 06:41')
c+=rep('리그 3위 · 7,011 XP','리그 3위 · 7,101 XP')
c+=rep('🦉 듀오링고 3위 · 4위 +241','🦉 듀오링고 3위 · 4위 +331')
c+=rep('819일 연속 · 리그 3위 7,011 XP (-3,009)','819일 연속 · 리그 3위 7,101 XP (-2,919)')
c+=rep('연속 스트릭 · 12-13 05:52 확인','연속 스트릭 · 12-13 06:41 확인')
c+=rep('<span class="chip g"><i></i>보석 4,911</span>','<span class="chip g"><i></i>보석 4,619</span>')
c+=rep('<div class="xp">7011<small>-3,009</small></div>','<div class="xp">7101<small>-2,919</small></div>')
c+=rep('<div class="xp">6770<small>+241</small></div>','<div class="xp">6770<small>+331</small></div>')
c+=rep('<div class="xp">6582<small>+429</small></div>','<div class="xp">6582<small>+519</small></div>')
c+=rep('<div class="xp">5879<small>+1,012</small></div>','<div class="xp">5879<small>+1,222</small></div>')
c+=rep('<div class="xp">4756<small>+2,135</small></div>','<div class="xp">4756<small>+2,345</small></div>')
c+=rep('<div class="xp">4166<small>+2,725</small></div>','<div class="xp">4166<small>+2,935</small></div>')
c+=rep('<div class="tm" style="font-size:12px">3위 · 1위 -3,009 · 4위 +241</div>','<div class="tm" style="font-size:12px">3위 · 1위 -2,919 · 4위 +331</div>')
c+=rep('무료 계정 · 하트 1/5 · 보석 4,911개 · 오늘 128 XP · 12-13 05:52 기준','무료 계정 · 하트 1/5 · 보석 4,619개 · 오늘 128 XP · 12-13 06:41 기준')
c+=rep('<b>@꿍이</b> — 05:52 기준 <b>3위 7,011 XP</b> · 4위와 +241점 · 5위와 +429점 · 하트 1/5 · 보석 4,911 · 819일 · 스토리 레전드 977·976·975 통과(+120) · 974는 오답으로 중단 · 리그 마감 12-13 19:00',
       '<b>@꿍이</b> — 06:41 기준 <b>3위 7,101 XP</b> · 4위와 +331점 · 5위와 +519점 · 하트 1/5 · 보석 4,619 · 819일 · 스토리 레전드 973·971 통과(+90) · 972는 마무리 실패(보석 100만 차감) · 리그 마감 12-13 19:00')
c+=rep("var STATUS_VER = '20261213_0552';","var STATUS_VER = '20261213_0641';")

note_a=('<p class="note">06:41 순위 확인 <b>다이아몬드 리그 3위 7,101 XP</b>(05:52 7,011 → 06:00 회차 <b>+90</b>)예요. '
 '먼저 <b>하트 회복 연습 2회</b>로 하트를 1/5 → 3/5까지 올렸고(첫 연습 16문제 만점 +1, 둘째 연습 1오답 뒤 +1, 퀘스트 3/3 완료), '
 '이어 <b>스토리형 레전드 2개</b>를 통과했어요 — 973 「面接中のVR騒動」(+50) · 971 「倒れるコーンの芸術」(+40, 제목 「立てたい者」). '
 '972 「危ない運転」은 마지막 대화까지 정답으로 넘겼지만 완료 화면을 띄우지 못해 <b>XP 없이 보석 100만 차감</b>됐어요. '
 '오답 3회(972 완성형 1회, 971 빈칸 첫 칸 1회·둘째 칸 순서 1회)로 하트가 <b>1/5</b>까지 떨어져 추가 레전드는 중단했고, 0/5가 아니어서 <b>보석 리필은 하지 않았어요</b>. '
 '4위 Холерик 6,770과 <b>+331점</b>, 5위 LACRO-POLE와 <b>+519점</b> 앞서요. 1위 Khao Zeus 10,020(-2,919) · 2위 Keith G10 9,432 · 6위 Надя 5,879(+1,222). '
 '보석 <b>4,619</b> · <b>819일 연속</b>, 리그 마감 12-13(일) 19:00까지 <b>약 12시간</b>이에요.</p>')

note_b=('<p class="note">12-13 <b>06:00 회차</b>(06:30 정기 회차 통합)는 하트 1/5 · 보석 4,919 · 3위 7,011 XP(4위 +241)에서 시작했어요. '
 '<b>하트 연습 2회</b>로 하트를 3/5로 회복한 뒤 <b>레전드 2개</b>(973 · 971)를 통과해 <b>+90 XP</b>, 3위 7,101 XP가 됐어요. '
 '972는 완주했지만 완료 화면 누락으로 XP가 없었고, 971 오답 2회로 하트가 1/5가 되어 멈췄어요. '
 '다음 회차는 <b>하트 연습으로 회복</b>부터 시작하면 돼요. 4위와 +331 · 5위와 +519, 마감까지 12시간이에요.</p>')

for i,l in enumerate(lines):
    if len(l)>4000: continue
    if l.startswith('<p class="note">05:52 순위 확인'):
        lines[i]=note_a
    elif l.startswith('<p class="note">12-13 <b>05:30 회차</b>'):
        lines[i]=l+'\n      '+note_b

open(p,'w',encoding='utf-8').write('\n'.join(lines))
print('replacements:',c)
