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
rep('SNAPSHOT · 12.12 17:20','SNAPSHOT · 12.12 17:30')
rep('리그 4위 · 5,653 XP','리그 4위 · 5,813 XP')
rep('818일 연속 · 리그 4위 5,653 XP (-3,779)','818일 연속 · 리그 4위 5,813 XP (-3,619)')
rep('🦉 듀오링고 4위 · 5위 +83','🦉 듀오링고 4위 · 5위 +364')

# 2) 듀오룸 히어로
rep('<span class="chip g"><i></i>보석 9,606</span>','<span class="chip g"><i></i>보석 9,106</span>')
rep('<div class="tm" style="font-size:12px">4위 · 1위 -3,779 · 5위 +373</div>',
    '<div class="tm" style="font-size:12px">4위 · 1위 -3,619 · 5위 +364</div>')
rep('<p class="foot">무료 계정 · 하트 3/5 · 보석 9,606개 · 12-12 17:20 기준</p>',
    '<p class="foot">무료 계정 · 하트 3/5 · 보석 9,106개 · 12-12 17:49 기준</p>')

# 3) 리더보드 표 전체 교체
start=s.index('<div class="lb">')
endmark='</div>\n<p class="note">17:20 순위 확인'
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
              <div class="bar"><i style="width:86%"></i></div>
            </div>
            <div class="xp">8080<small>-2,267</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">Холерик Меланхольный</div>
              <div class="bar"><i style="width:65%"></i></div>
            </div>
            <div class="xp">6183<small>-370</small></div>
          </div>
          <div class="lb-row me">
            <div class="rk">4</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:61%"></i></div>
            </div>
            <div class="xp">5813<small>-3,619</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">5</div>
            <div class="who">
              <div class="nm">Надя</div>
              <div class="bar"><i style="width:58%"></i></div>
            </div>
            <div class="xp">5449<small>+364</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">6</div>
            <div class="who">
              <div class="nm">LACRO-POLE</div>
              <div class="bar"><i style="width:56%"></i></div>
            </div>
            <div class="xp">5324<small>+489</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">7</div>
            <div class="who">
              <div class="nm">Simon &quot;Ghost&quot; Riley</div>
              <div class="bar"><i style="width:45%"></i></div>
            </div>
            <div class="xp">4278<small>+1,535</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">8</div>
            <div class="who">
              <div class="nm">thuhoa</div>
              <div class="bar"><i style="width:38%"></i></div>
            </div>
            <div class="xp">3602<small>+2,211</small></div>
          </div>
        '''
s=s[:start]+new_lb+s[end:]
print('LB block replaced')

# 4) 순위 확인 노트
note_a=('<p class="note">17:49 순위 확인 <b>다이아몬드 리그 4위 5,813 XP</b>(17:20 5,653 → <b>+160</b>)예요. '
 '17:30 회차에는 <b>일본어 스토리 레전드 4개</b>(유닛 176 「明るすぎる肝試し」 · 175 「発掘体験の落とし穴」 · 174 「ルーシー王国」 · 173 「明治風デザート」)를 통과해 <b>+160 XP</b>를 얻었어요(회당 보석 100 · 결제 4/4 정상, 오답 0). '
 '3위 Холерик(6,183)과 <b>-370</b>, 2위 Khao Zeus(8,080)와 -2,267, 1위 Keith G10(9,432)와 -3,619. '
 '5위 Надя 5,449(<b>+364</b>) · 6위 LACRO-POLE 5,324(<b>+489</b>) · 7위 Simon 4,278(<b>+1,535</b>) · 8위 thuhoa 3,602(<b>+2,211</b>). '
 '리그 마감 12-13(일) 19:00까지 <b>1일</b>. 하트 3/5 · 보석 9,106 · 818일 연속이에요.</p>')
s=s.replace(endmark, note_a, 1)
print('note_a set')

# 5) 회차 노트
old_b_start='<p class="note">12-12 <b>17:00 회차</b>는'
i=s.index(old_b_start)
j=s.index('</p>', i)+4
note_b=('<p class="note">12-12 <b>17:30 회차</b>는 하트 3/5 · 보석 9,606에서 시작해 <b>일본어 스토리 레전드 4개</b>를 연속 통과했어요. '
 '유닛 176 「明るすぎる肝試し」(+40) → 175 「発掘体験の落とし穴」(+40) → 174 「ルーシー王国」(+40) → 173 「明治風デザート」(+40). '
 '레전드 결제는 4/4 정상이었고 네 세션 모두 오답 없이 통과(하트 3/5 유지)했어요. '
 '보석은 레전드 400 사용(9,606 → 9,206). 다만 스냅샷을 위해 유닛 173 스토리를 한 번 더 열었다가 나가면서 <b>보석 100이 추가로 빠졌습니다</b>(9,206 → <b>9,106</b>) — 이미 레전드를 끝낸 유닛이라 XP는 없었어요. '
 '결과는 <b>17:20 대비 +160 XP · 4위 5,813 XP</b>로 3위와의 차이가 462점 → <b>370점</b>으로 줄었어요. '
 '스토리 진행 중에는 컨텍스트 절약을 위해 <b>발음 보기</b>를 잠시 껐다가 회차 끝에 다시 켜 두어, 직접 학습하실 때는 후리가나·로마자가 나와요. '
 '리그 마감은 <b>12-13 일요일 19:00</b>으로 <b>1일</b> 남았어요.</p>')
s=s[:i]+note_b+s[j:]
print('note_b set')

# 6) 셋톡 요약 · 토스트 · 우편함
rep('<li><b>@꿍이</b> — 17:20 기준 <b>4위 5,653 XP</b> · 1위와 -3,779점 · 5위와 +373점 · 하트 3/5 · 보석 9,606 · 818일 · 레전드 180·179·178·177 통과 · 리그 마감 12-13 19:00</li>',
    '<li><b>@꿍이</b> — 17:49 기준 <b>4위 5,813 XP</b> · 1위와 -3,619점 · 5위와 +364점 · 하트 3/5 · 보석 9,106 · 818일 · 레전드 176·175·174·173 통과 · 리그 마감 12-13 19:00</li>')
rep("'리그 4위 5,653 XP · 1위와 -3,779 차! 5위와 +373! (17:20 확인분)'",
    "'리그 4위 5,813 XP · 1위와 -3,619 차! 5위와 +364! (17:49 확인분)'")
rep("['owl', '818일 연속 스트릭! 리그는 5,653 XP로 4위예요. 레전드 4개로 +160 쌓아 5위와 373점 벌렸어요 🦉', 42]",
    "['owl', '818일 연속 스트릭! 리그는 5,813 XP로 4위예요. 스토리 레전드 4개로 +160 쌓아 5위와 364점 앞서요 🦉', 42]")
rep("'1위와 -3,779점 차예요. 4위이고 5위와는 373점 차예요 🦉'",
    "'1위와 -3,619점 차예요. 4위이고 5위와는 364점 차예요 🦉'")

# 7) 버전
rep("var STATUS_VER = '20261212_1720';","var STATUS_VER = '20261212_1749';")

open(p,'w',encoding='utf-8').write(s)
print('written', len(s))
