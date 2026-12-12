p='index.html'
s=open(p,encoding='utf-8').read()

def rep(old,new):
    global s
    n=s.count(old)
    if n:
        s=s.replace(old,new)
    print(f'{n:2d}  {old[:70]}')
    return n

# 1) 상단 스냅샷 · 칩 · 지도 핀 · 방 카드
rep('SNAPSHOT · 12.12 13:33','SNAPSHOT · 12.12 14:40')
rep('리그 4위 · 4,773 XP','리그 5위 · 5,003 XP')
rep('818일 연속 · 리그 4위 4,773 XP (-4,659)','818일 연속 · 리그 5위 5,003 XP (-4,429)')
rep('🦉 듀오링고 4위 · 5위 +105','🦉 듀오링고 5위 · 4위까지 -277')

# 2) 듀오룸 히어로
rep('연속 스트릭 · 12-12 13:33 확인','연속 스트릭 · 12-12 14:40 확인')
rep('<span class="chip p"><i></i>하트 1/5</span>','<span class="chip p"><i></i>하트 3/5</span>')
rep('<span class="chip g"><i></i>보석 14,306</span>','<span class="chip g"><i></i>보석 13,006</span>')
rep('<div class="head-note">4위 🦉</div>','<div class="head-note">5위 🦉</div>')
rep('<div class="tm" style="font-size:12px">4위 · 1위 -4,659 · 5위 +33</div>',
    '<div class="tm" style="font-size:12px">5위 · 1위 -4,429 · 4위 -277</div>')
rep('<p class="foot">무료 계정 · 하트 1/5 · 보석 14,306개 · 12-12 13:33 기준</p>',
    '<p class="foot">무료 계정 · 하트 3/5 · 보석 13,006개 · 12-12 14:40 기준</p>')

# 3) 리더보드 표 전체 교체
start=s.index('<div class="lb">')
endmark='</div>\n<p class="note">13:33 순위 확인'
end=s.index(endmark)
new_lb='''<div class="lb">
          <div class="lb-row">
            <div class="rk">1</div>
            <div class="who">
              <div class="nm">Keith G10</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">9432<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">2</div>
            <div class="who">
              <div class="nm">Холерик Меланхольный</div>
              <div class="bar"><i style="width:63%"></i></div>
            </div>
            <div class="xp">5910<small>-907</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">Khao Zeus</div>
              <div class="bar"><i style="width:60%"></i></div>
            </div>
            <div class="xp">5620<small>-617</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">4</div>
            <div class="who">
              <div class="nm">LACRO-POLE</div>
              <div class="bar"><i style="width:56%"></i></div>
            </div>
            <div class="xp">5280<small>-277</small></div>
          </div>
          <div class="lb-row me">
            <div class="rk">5</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:53%"></i></div>
            </div>
            <div class="xp">5003<small>-4,429</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">6</div>
            <div class="who">
              <div class="nm">Надя</div>
              <div class="bar"><i style="width:46%"></i></div>
            </div>
            <div class="xp">4348<small>+655</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">7</div>
            <div class="who">
              <div class="nm">Simon &quot;Ghost&quot; Riley</div>
              <div class="bar"><i style="width:45%"></i></div>
            </div>
            <div class="xp">4278<small>+725</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">8</div>
            <div class="who">
              <div class="nm">thuhoa</div>
              <div class="bar"><i style="width:38%"></i></div>
            </div>
            <div class="xp">3602<small>+1,401</small></div>
          </div>
        '''
s=s[:start]+new_lb+s[end:]
print('LB block replaced')

# 4) 순위 확인 노트
note_a=('<p class="note">14:40 순위 확인 <b>다이아몬드 리그 5위 5,003 XP</b>(13:33 4,773 → <b>+230</b>)예요. '
 '14:00 회차(타임아웃 직전까지)는 하트 1/5에서 <b>보석 350 리필</b>로 시작해 <b>일본어 레전드 5개 유닛(189·188·187·186·185)을 통과</b>해 <b>+200 XP</b>를 얻었어요. '
 '중간에 하트가 2/5까지 떨어져 <b>350을 한 번 더 리필</b>했고, 이번 회차 보석 사용은 리필 700 + 레전드 600 = <b>1,300</b>(14,306 → <b>13,006</b>)이에요. '
 '4위 <b>LACRO-POLE 5,280</b>과는 <b>-277점</b>, 3위 Khao Zeus(5,620)와는 <b>-617점</b>, 1위 Keith G10(9,432)와는 <b>-4,429점</b>. '
 '그 사이 <b>Khao Zeus가 4,740 → 5,620</b>으로 뛰어 3위로 올라갔고 2위 Холерик도 5,910까지 올라왔어요 — 4위 탈환까지 <b>+277점</b>이면 됩니다. '
 '6위 Надя 4,348(<b>+655</b>) · 7위 Simon 4,278(<b>+725</b>) · 8위 thuhoa 3,602(<b>+1,401</b>) · 9위 Annabel 3,099 · 10위 gerardo 3,091 · 11위 Iyo sky 2,660 · 12위 マタマユ 2,132. '
 '리그 마감 12-13(일) 19:00까지 <b>1일</b>. 하트 3/5 · 818일 연속이에요.</p>')
s=s.replace(endmark, '</div>\n'+note_a, 1)
print('note_a set')

# 5) 회차 노트
old_b_start='<p class="note">12-12 <b>11:30 회차</b>는'
i=s.index(old_b_start)
j=s.index('</p>', i)+4
note_b=('<p class="note">12-12 <b>14:00 회차</b>는 상점 하트 리필(350)로 1/5 → 5/5에서 시작했어요. '
 '레전드 결제가 정상 작동해 <b>유닛 189 · 188 · 187 · 186 · 185</b> 그래픽 레전드를 통과했고(회당 보석 100, +40 XP), 회차 중 하트가 떨어져 <b>350 한 번 더 리필</b>했어요. '
 '작문 문항에서 「呼びかけます」·「安心できますね」 정답을 놓쳐 하트를 2개 잃었고, 지금은 <b>3/5</b>예요. '
 '결과는 <b>5위 5,003 XP</b>(+230)로, 13:33에 +33점 앞서던 Khao Zeus가 5,620까지 올라 3위로 가면서 한 계단 내려왔습니다. '
 '다음 <b>15:00 회차</b>에서 <b>+277점</b>을 쌓으면 4위 LACRO-POLE을 다시 앞설 수 있어요. 리그 마감은 <b>12-13 일요일 19:00</b>으로 <b>1일</b> 남았어요.</p>')
s=s[:i]+note_b+s[j:]
print('note_b set')

# 6) 셋톡 요약 · 우편함 · 자동 답글
rep('<li><b>@꿍이</b> — 13:33 기준 <b>4위 4,773 XP</b> · 1위와 -4,659점 · 5위(Khao Zeus)와 +33점 · 하트 1/5 · 보석 14,306 · 818일 · 리그 마감 12-13 19:00</li>',
    '<li><b>@꿍이</b> — 14:40 기준 <b>5위 5,003 XP</b> · 1위와 -4,429점 · 4위까지 -277점 · 하트 3/5 · 보석 13,006 · 818일 · 리그 마감 12-13 19:00</li>')
rep("'리그 4위 4,773 XP · 1위와 -4,659 차! 5위와 +33! (13:33 확인분)'",
    "'리그 5위 5,003 XP · 1위와 -4,429 차! 4위까지 -277! (14:40 확인분)'")
rep("'레전드 4회 연속 성공으로 +160! 유닛 193·192·191·190 통과, 하트는 1/5예요 🦉'",
    "'레전드 5개 유닛(189~185) 통과로 +200! 4위까지 -277점이에요 🦉'")
rep("['owl', '818일 연속 스트릭! 리그는 4,773 XP로 4위예요. 13시엔 레전드 4회로 +160 쌓았어요 🦉', 42]",
    "['owl', '818일 연속 스트릭! 리그는 5,003 XP로 5위예요. 4위까지 -277점, 15시 회차에서 다시 올릴게요 🦉', 42]")
rep("'1위와 -4,939점 차예요. 4위이고 5위와는 145점 차예요 🦉'",
    "'1위와 -4,429점 차예요. 5위이고 4위까지 -277점이에요 🦉'")

# 7) 버전
rep("var STATUS_VER = '20261212_1333';","var STATUS_VER = '20261212_1440';")

open(p,'w',encoding='utf-8').write(s)
print('written', len(s))
