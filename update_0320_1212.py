import io
p='index.html'
lines=open(p,encoding='utf-8').read().split('\n')

STATUS='20261212_0320'
GM='16,656'
XP='3,915'
GAP1='-5,496'
GAP4='-433'

def rep(old,new,cnt=1):
    global lines
    n=0
    for i,l in enumerate(lines):
        if len(l)>3000: continue
        if old in l:
            lines[i]=l.replace(old,new)
            n+=1
    return n

changes=0
changes+=rep('SNAPSHOT · 12.12 02:36','SNAPSHOT · 12.12 03:20')
changes+=rep('리그 5위 · 3,755 XP','리그 5위 · 3,915 XP')
changes+=rep('818일 연속 · 리그 5위 3,755 XP (-5,656)','818일 연속 · 리그 5위 3,915 XP (-5,496)')
changes+=rep('보석 17,756','보석 16,656')
changes+=rep('12-12 02:36 기준','12-12 03:20 기준')
changes+=rep('<b>5위 3,755 XP</b> · 1위와 -5,656점 · 4위까지 -387점 · 하트 0/5 · 보석 17,756 · 818일',
             '<b>5위 3,915 XP</b> · 1위와 -5,496점 · 4위까지 -433점 · 하트 5/5 · 보석 16,656 · 818일')
changes+=rep("'리그 5위 3,755 XP · 1위와 -5,656 차! 4위까지 -387! (02:36 확인분)'",
             "'리그 5위 3,915 XP · 1위와 -5,496 차! 4위까지 -433! (03:20 확인분)'")
changes+=rep("['owl', '818일 연속 스트릭! 리그는 3,755 XP로 5위, 4위까지 -387점이에요. 하트가 0이라 잠시 멈췄어요 🦉', 42]",
             "['owl', '818일 연속 스트릭! 리그는 3,915 XP로 5위, 4위까지 -433점이에요. 하트 리필하고 레전드 4회 통과했어요 🦉', 42]")
changes+=rep("var STATUS_VER = '20261212_0236';","var STATUS_VER = '20261212_0320';")

note_a=('<p class="note">03:20 순위 확인 <b>다이아몬드 리그 5위 3,915 XP</b>(02:36 3,755 → +160) · '
 '02:38~03:20 회차에 <b>상점에서 하트를 보석 350개로 리필</b>(계획서 450개보다 저렴)하고 '
 '<b>일본어 레전드 4회</b>(유닛 199 legendary 2·3, 유닛 198 legendary 1·2)를 모두 오답 없이 통과해 <b>+160 XP</b>를 얻었어요. '
 '중간에 하트가 1개까지 떨어져 <b>보석 350개로 한 번 더 리필</b>했고, 이번 회차 보석 사용은 모두 <b>1,100개</b>(하트 리필 700 + 레전드 400)예요. '
 '1위 Keith G10(9,411)와 <b>-5,496점</b> 차예요. 2위 Холерик Меланхольный 5,676 · 3위 LACRO-POLE 5,280 · 4위 Надя 4,348(<b>-433</b>) · '
 '6위 Simon &quot;Ghost&quot; Riley 3,598(<b>+317</b>) · 7위 thuhoa 3,258(<b>+657</b>) · 8위 gerardo 2,830 · 9위 Iyo sky 2,280 · '
 '10위 Annabel Twinkleberry 2,185 · 11위 マタマユ 1,903 · 12위 Harshal 1,387 · 13위 Batuhan 1,288 · 14위 Khao Zeus 1,020 · 15위 Syffancipa 875이에요. '
 '하트 <b>5/5</b>·보석 <b>16,656</b>·스트릭 <b>818일</b>, 리그 마감(12-13 19:00)까지 <b>1일</b> 남았어요.</p>')

note_b=('<p class="note">12-12 02:38~03:20 회차는 <b>보석 450개 하트 리필 승인</b>을 받아 시작했어요 — 실제 상점 가격은 <b>보석 350개</b>였고, '
 '하트를 <b>5/5</b>로 채운 뒤 <b>일본어 레전드 도전</b>을 <b>4회</b>(회당 보석 100개, 회당 +40 XP) 통과했어요. '
 '레전드 2·4회차는 스토리 형식(「回転寿司の研究」·「笑顔付きセット」)이라 시간이 걸렸고, 3회차에서 오답으로 하트가 1개까지 줄어 <b>한 번 더 리필(보석 350)</b>했어요. '
 '이번 회차 총 <b>+160 XP</b>, 보석 <b>17,756 → 16,656</b>(1,100개 사용), 스트릭 <b>818일</b> 그대로예요. 리그 마감은 <b>12-13 일요일 19:00</b>으로 <b>1일</b> 남았어요.</p>')

# replace the two note paragraphs by line index (find by prefix)
for i,l in enumerate(lines):
    if len(l)>3000: continue
    if l.startswith('<p class="note">02:36 순위 확인'):
        lines[i]=note_a
    elif l.startswith('<p class="note">12-12 02:30~02:36 회차는'):
        lines[i]=note_b

open(p,'w',encoding='utf-8').write('\n'.join(lines))
print('replacements:',changes)
