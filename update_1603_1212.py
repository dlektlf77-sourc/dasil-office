p='index.html'
s=open(p,encoding='utf-8').read()

def rep(old,new):
    global s
    n=s.count(old)
    if n:
        s=s.replace(old,new)
    print(f'{n:2d}  {old[:70]}')
    return n

# 1) 상단 스냅샷 · 칩 · 방 카드 · 지도 핀
rep('SNAPSHOT · 12.12 14:40','SNAPSHOT · 12.12 16:03')
rep('리그 5위 · 5,123 XP','리그 4위 · 5,283 XP')
rep('818일 연속 · 리그 5위 5,123 XP (-4,309)','818일 연속 · 리그 4위 5,283 XP (-4,149)')
rep('🦉 듀오링고 5위 · 4위까지 -277','🦉 듀오링고 4위 · 5위 +3')

# 2) 듀오룸 히어로
rep('<span class="chip p"><i></i>하트 4/5</span>','<span class="chip p"><i></i>하트 1/5</span>')
rep('<span class="chip g"><i></i>보석 11,706</span>','<span class="chip g"><i></i>보석 11,206</span>')
rep('<div class="head-note">5위 🦉</div>','<div class="head-note">4위 🦉</div>')
rep('<div class="tm" style="font-size:12px">5위 · 1위 -4,309 · 4위 -157</div>',
    '<div class="tm" style="font-size:12px">4위 · 1위 -4,149 · 5위 +3</div>')
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 11,706개 · 12-12 15:28 기준</p>',
    '<p class="foot">무료 계정 · 하트 1/5 · 보석 11,206개 · 12-12 16:03 기준</p>')

# 3) 리더보드 표 전체 교체
start=s.index('<div class="lb">')
endmark='</div>\n<p class="note">15:28 순위 확인'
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
              <div class="nm">Khao Zeus</div>
              <div class="bar"><i style="width:71%"></i></div>
            </div>
            <div class="xp">6720<small>-1,437</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">Холерик Меланхольный</div>
              <div class="bar"><i style="width:63%"></i></div>
            </div>
            <div class="xp">5964<small>-681</small></div>
          </div>
          <div class="lb-row me">
            <div class="rk">4</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:56%"></i></div>
            </div>
            <div class="xp">5283<small>-4,149</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">5</div>
            <div class="who">
              <div class="nm">LACRO-POLE</div>
              <div class="bar"><i style="width:56%"></i></div>
            </div>
            <div class="xp">5280<small>+3</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">6</div>
            <div class="who">
              <div class="nm">Надя</div>
              <div class="bar"><i style="width:46%"></i></div>
            </div>
            <div class="xp">4348<small>+935</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">7</div>
            <div class="who">
              <div class="nm">Simon &quot;Ghost&quot; Riley</div>
              <div class="bar"><i style="width:45%"></i></div>
            </div>
            <div class="xp">4278<small>+1,005</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">8</div>
            <div class="who">
              <div class="nm">thuhoa</div>
              <div class="bar"><i style="width:38%"></i></div>
            </div>
            <div class="xp">3602<small>+1,681</small></div>
          </div>
        '''
s=s[:start]+new_lb+s[end:]
print('LB block replaced')

# 4) 순위 확인 노트
note_a=('<p class="note">16:03 순위 확인 <b>다이아몬드 리그 4위 5,283 XP</b>(15:28 5,123 → <b>+160</b>)예요. '
 '15:30 회차에는 <b>일본어 스토리 레전드 3개(유닛 188 「空腹の力」 · 187 「お菓子払いの診療所」 · 186 「ハッシュタグ大作戦」)</b>를 통과해 <b>+120 XP</b>를 얻었어요(회당 보석 100). '
 '4위 <b>LACRO-POLE 5,280</b>을 <b>+3점</b> 차로 다시 앞질러 <b>4위 탈환</b>했고(15:28에는 -157), 3위 Холерик(5,964)과 -681, 2위 Khao Zeus(6,720)와 -1,437, 1위 Keith G10(9,432)와 -4,149. '
 '6위 Надя 4,348(<b>+935</b>) · 7위 Simon 4,278(<b>+1,005</b>) · 8위 thuhoa 3,602(<b>+1,681</b>). '
 '리그 마감 12-13(일) 19:00까지 <b>1일</b>. 하트 1/5 · 보석 11,206 · 818일 연속이에요.</p>')
s=s.replace(endmark, '</div>\n'+note_a, 1)
print('note_a set')

# 5) 회차 노트
old_b_start='<p class="note">12-12 <b>15:00 회차</b>는'
i=s.index(old_b_start)
j=s.index('</p>', i)+4
note_b=('<p class="note">12-12 <b>15:30 회차</b>는 하트 4/5 · 보석 11,506에서 시작해 <b>스토리형 레전드 3개</b>를 통과했어요. '
 '유닛 188 「空腹の力」 → 187 「お菓子払いの診療所」 → 186 「ハッシュタグ大作戦」 순으로, 회당 보석 100 · +40 XP예요. '
 '스토리 레전드는 문장 칩 문제가 많아 한 세션에 8~12분 걸렸지만, 오늘 오후 막혀 있던 결제가 계속 정상 작동했어요. '
 '회차 중 하트가 4/5 → 1/5까지 떨어졌지만 세션은 모두 완주해 XP를 지켰어요. 보석은 레전드 300만 사용(11,506 → <b>11,206</b>). '
 '결과는 <b>15:28 대비 +160 XP · 4위 5,283 XP</b>로, 4위 LACRO-POLE(5,280)을 3점 차로 앞질렀어요. '
 '리그 마감은 <b>12-13 일요일 19:00</b>으로 <b>1일</b> 남았고, 16:00 회차에서 방어와 격차 확대를 이어갈 예정이에요.</p>')
s=s[:i]+note_b+s[j:]
print('note_b set')

# 6) 셋톡 요약 · 토스트 · 우편함
rep('<li><b>@꿍이</b> — 15:28 기준 <b>5위 5,123 XP</b> · 1위와 -4,309점 · 4위까지 -157점 · 하트 4/5 · 보석 11,706 · 818일 · 일본어 레전드 197·194 통과 · 리그 마감 12-13 19:00</li>',
    '<li><b>@꿍이</b> — 16:03 기준 <b>4위 5,283 XP</b> · 1위와 -4,149점 · 5위와 +3점 · 하트 1/5 · 보석 11,206 · 818일 · 스토리 레전드 188·187·186 통과 · 리그 마감 12-13 19:00</li>')
rep("'리그 5위 5,123 XP · 1위와 -4,309 차! 4위까지 -157! (15:28 확인분)'",
    "'리그 4위 5,283 XP · 1위와 -4,149 차! 5위와 +3! (16:03 확인분)'")
rep("['owl', '818일 연속 스트릭! 리그는 5,123 XP로 5위예요. 4위까지 -157점, 다음 회차에서 다시 올릴게요 🦉', 42]",
    "['owl', '818일 연속 스트릭! 리그는 5,283 XP로 4위예요. 스토리 레전드 3개로 +120 쌓아 4위를 되찾았어요 🦉', 42]")
rep("'1위와 -4,309점 차예요. 5위이고 4위까지 -157점이에요 🦉'",
    "'1위와 -4,149점 차예요. 4위이고 5위와는 3점 차예요 🦉'")

# 7) 버전
rep("var STATUS_VER = '20261212_1530';","var STATUS_VER = '20261212_1603';")

open(p,'w',encoding='utf-8').write(s)
print('written', len(s))
