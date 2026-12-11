p='index.html'
lines=open(p,encoding='utf-8').read().split('\n')

def rep(old,new):
    n=0
    for i,l in enumerate(lines):
        if old in l:
            lines[i]=l.replace(old,new)
            n+=1
    return n

changes=0
changes+=rep('SNAPSHOT · 12.12 04:45','SNAPSHOT · 12.12 05:00')
changes+=rep('리그 5위 · 4,090 XP','리그 5위 · 4,100 XP')
changes+=rep('818일 연속 · 리그 5위 4,090 XP (-5,321)','818일 연속 · 리그 5위 4,100 XP (-5,311)')
changes+=rep('🦉 듀오링고 5위 · 4위까지 -258','🦉 듀오링고 5위 · 4위까지 -248')
changes+=rep('연속 스트릭 · 12-12 04:45 확인','연속 스트릭 · 12-12 05:15 확인')
changes+=rep('<i></i>하트 3/5','<i></i>하트 5/5')
changes+=rep('무료 계정 · 하트 3/5 · 보석 16,256개 · 12-12 04:45 기준','무료 계정 · 하트 5/5 · 보석 16,256개 · 12-12 05:00 기준')
changes+=rep('5위 · 1위 -5,321 · 4위 -258','5위 · 1위 -5,321 · 4위 -248')
changes+=rep('<div class="xp">4348<small>-258</small></div>','<div class="xp">4348<small>-248</small></div>')
changes+=rep('<div class="xp">4090<small>-5,321</small></div>','<div class="xp">4100<small>-5,311</small></div>')
changes+=rep('<div class="xp">3598<small>+492</small></div>','<div class="xp">3598<small>+502</small></div>')
changes+=rep('<div class="xp">3258<small>+832</small></div>','<div class="xp">3258<small>+842</small></div>')
changes+=rep('<b>@꿍이</b> — 04:45 기준 <b>5위 4,090 XP</b> · 1위와 -5,321점 · 4위까지 -258점 · 하트 3/5 · 보석 16,256 · 818일 · 리그 마감 12-13 19:00',
             '<b>@꿍이</b> — 05:00 기준 <b>5위 4,100 XP</b> · 1위와 -5,311점 · 4위까지 -248점 · 하트 5/5 · 보석 16,256 · 818일 · 리그 마감 12-13 19:00')
changes+=rep("'리그 5위 4,090 XP · 1위와 -5,321 차! 4위까지 -258! (04:45 확인분)'",
             "'리그 5위 4,100 XP · 1위와 -5,311 차! 4위까지 -248! (05:15 확인분)'")
changes+=rep("['owl', '818일 연속 스트릭! 리그는 4,090 XP로 5위, 4위까지 -258점이에요. 이번엔 레전드가 막혀서 연습·레슨으로 채웠어요 🦉', 42]",
             "['owl', '818일 연속 스트릭! 리그는 4,100 XP로 5위, 4위까지 -248점이에요. 이번에도 레전드가 막혀서 연습으로 채웠어요 🦉', 42]")
changes+=rep("'1위와 -5,321점 차예요. 5위이고 4위까지 -258점이에요 🦉'",
             "'1위와 -5,311점 차예요. 5위이고 4위까지 -248점이에요 🦉'")
changes+=rep("'🦉 듀오링고 5위 · 4위까지 -258',","'🦉 듀오링고 5위 · 4위까지 -248',")
changes+=rep("var STATUS_VER = '20261212_0445';","var STATUS_VER = '20261212_0500';")

note_a=('<p class="note">05:15 순위 확인 <b>다이아몬드 리그 5위 4,100 XP</b>(04:45 4,090 → <b>+10</b>) · '
 '이번 회차도 <b>레전드 도전이 시작되지 않았어요</b>. 유닛 199·198 모두 「단일 도전 100」을 눌러도 창이 닫히며 학습 화면으로 되돌아오고 보석은 그대로(16,256)였어요(2회 시도). '
 '그래서 <b>/practice 2회(+5 XP씩)</b>로 채웠고, 두 번째는 <b>18문제 연속 정답·완벽한 레슨</b>이었어요. 하트는 <b>5/5</b>로 회복됐어요. '
 '1위 Keith G10(9,411)와 <b>-5,311점</b> 차예요. 2위 Холерик Меланхольный 5,676 · 3위 LACRO-POLE 5,280 · 4위 Надя 4,348(<b>-248</b>) · '
 '6위 Simon &quot;Ghost&quot; Riley 3,598(<b>+502</b>) · 7위 thuhoa 3,258(<b>+842</b>) · 8위 gerardo 2,830 · 9위 Iyo sky 2,280 · '
 '10위 Annabel Twinkleberry 2,185 · 11위 マタマユ 1,903 · 12위 Harshal 1,387 · 13위 Batuhan 1,288 · 14위 Khao Zeus 1,020 · 15위 Syffancipa 875이에요. '
 '보석 <b>16,256</b>·하트 <b>5/5</b>·스트릭 <b>818일</b>, 리그 마감(12-13 19:00)까지 <b>1일</b> 남았어요.</p>')

note_b=('<p class="note">12-12 05:00 회차도 <b>레전드 도전이 열리지 않아</b> 연습으로 진행했어요. '
 '레전드 창에서 「단일 도전 100」을 눌러도 결제 없이 화면만 되돌아왔고(보석 16,256 유지), 유닛 199 레슨·스토리·유닛 복습 노드는 모두 완료 상태라 연습만 열려 있었어요. '
 '/practice 2회로 +10 XP를 올렸고 하트는 3/5 → <b>5/5</b>로 회복됐어요. 리그 마감은 <b>12-13 일요일 19:00</b>으로 <b>1일</b> 남았어요.</p>')

for i,l in enumerate(lines):
    if len(l)>4000: continue
    if l.startswith('<p class="note">04:45 순위 확인'):
        lines[i]=note_a
    elif l.startswith('<p class="note">12-12 04:30 회차는'):
        lines[i]=note_b

open(p,'w',encoding='utf-8').write('\n'.join(lines))
print('replacements:',changes)
