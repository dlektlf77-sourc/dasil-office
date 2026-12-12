import re
p = 'index.html'
s = open(p, encoding='utf-8').read()

def rep(old, new):
    global s
    n = s.count(old)
    if n:
        s = s.replace(old, new)
    print(f'{n:2d}  {old[:70]}')
    return n

# 1) 상단 스냅샷 · 칩 · 방 카드
rep('SNAPSHOT · 12.12 19:00', 'SNAPSHOT · 12.12 20:01')
rep('리그 4위 · 6,133 XP', '리그 4위 · 6,381 XP')
rep('818일 연속 · 리그 4위 6,133 XP (-3,299)', '818일 연속 · 리그 4위 6,381 XP (-3,359)')
rep('🦉 듀오링고 4위 · 5위 +251', '🦉 듀오링고 4위 · 5위 +499')
rep('연속 스트릭 · 12-12 18:54 확인', '연속 스트릭 · 12-12 20:01 확인')
rep("var STATUS_VER = '20261212_1900';", "var STATUS_VER = '20261212_2001';")
rep('<span class="chip p"><i></i>하트 3/5</span>', '<span class="chip p"><i></i>하트 2/5</span>')
rep('<span class="chip g"><i></i>보석 7,956</span>', '<span class="chip g"><i></i>보석 7,006</span>')
rep('4위 · 1위 -3,299 · 5위 +251', '4위 · 1위 -3,359 · 5위 +499')
rep('무료 계정 · 하트 3/5 · 보석 7,956개 · 12-12 18:54 기준', '무료 계정 · 하트 2/5 · 보석 7,006개 · 12-12 20:01 기준')
rep("'리그 4위 6,133 XP · 1위와 -3,299 차! 5위와 +251! (18:54 확인분)'",
    "'리그 4위 6,381 XP · 1위와 -3,359 차! 5위와 +499! (20:01 확인분)'")
rep("'🦉 듀오링고 4위 · 5위 +251'", "'🦉 듀오링고 4위 · 5위 +499'")

# 2) 리더보드 표 8행 교체 (1·2위 자리 바뀜: Khao Zeus 9,740 → Keith G10 9,432)
rows = [
    ('1', 'Khao Zeus', 100, '9740', 'XP'),
    ('2', 'Keith G10', 97, '9432', '-308'),
    ('3', 'Холерик Меланхольный', 67, '6553', '-1,187'),
    ('4', '다율', 66, '6381', '-3,359'),
    ('5', 'LACRO-POLE', 60, '5882', '+499'),
    ('6', 'Надя', 56, '5449', '+932'),
    ('7', 'Simon &quot;Ghost&quot; Riley', 47, '4614', '+1,767'),
    ('8', 'thuhoa', 37, '3602', '+2,779'),
]
block = []
for rk, nm, w, xp, sub in rows:
    block.append(f'''          <div class="lb-row{' me' if rk == '4' else ''}">
            <div class="rk">{rk}</div>
            <div class="who">
              <div class="nm">{nm}</div>
              <div class="bar"><i style="width:{w}%"></i></div>
            </div>
            <div class="xp">{xp}<small>{sub}</small></div>
          </div>''')
new_block = '\n'.join(block)

start = s.index('<div class="lb">')
start = s.index('\n', start) + 1
end = s.index('        </div>\n        <p class="note">', start)
s = s[:start] + new_block + '\n' + s[end:]
print('leaderboard rows replaced')

# 3) 표 아래 설명문
start = s.index('<p class="note">18:54 순위 확인')
end = s.index('</p>', start) + 4
note = ('<p class="note">20:01 순위 확인 <b>다이아몬드 리그 4위 6,381 XP</b>(18:54 6,133 → <b>+248</b>)예요. '
        '19:00 회차에는 <b>일본어 스토리 레전드 6개</b>(유닛 163 「手柄は誰のもの？」 · 162 「やさしい店のルール」 · 161 「銀行休業日の大ピンチ」 · '
        '160 「思いがけない募金」 · 159 「朝の見回り隊」 · 158 「騒音の誤解」)를 통과해 <b>+240 XP</b>를 얻었어요(회당 보석 100 · 결제 6/6 정상, '
        '/lesson/unit/993·992·991·990·989·988/legendary/2 직접 진입). 도중에 하트가 2번 줄어(3 → 2) <b>보석 350 하트 리필</b>을 1회 사용했고, '
        '문제 오답으로도 2번(女優 빈칸 · 私が 배열) 하트를 잃었어요. 같은 시간에 3위 Холерик이 6,334 → <b>6,553</b>(+219)로 함께 올라 '
        '3위 추월은 <b>-172</b> 차이로 이루지 못했어요. 1위는 Khao Zeus(9,740)로 바뀌었고 Keith G10 9,432, 5위 LACRO-POLE 5,882(<b>+499</b>) · '
        '6위 Надя 5,449(<b>+932</b>) · 7위 Simon 4,614(+1,767) · 8위 thuhoa 3,602(+2,779). 리그 마감 12-13(일) 19:00까지 <b>약 22시간</b>. '
        '하트 2/5 · 보석 7,006 · 818일 연속이에요.</p>')
s = s[:start] + note + s[end:]
print('note replaced')

# 4) 셋톡 요약 줄
rep('@꿍이</b> — 18:54 기준 <b>4위 6,133 XP</b> · 1위와 -3,299점 · 5위와 +251점 · 하트 3/5 · 보석 7,956 · 818일 · 레전드 167·166·165·164 통과 · 리그 마감 12-13 19:00',
    '@꿍이</b> — 20:01 기준 <b>4위 6,381 XP</b> · 1위와 -3,359점 · 5위와 +499점 · 하트 2/5 · 보석 7,006 · 818일 · 스토리 레전드 163·162·161·160·159·158 통과(+240) · 리그 마감 12-13 19:00')

open(p, 'w', encoding='utf-8').write(s)
print('written')
