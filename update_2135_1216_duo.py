#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-16 21:00 듀오링고 정기 회차 (21:35 리더보드 확인)
import io
import re

P = 'index.html'
s = io.open(P, encoding='utf-8').read()
miss = []


def rep(old, new, count=1):
    global s
    if s.count(old) < count:
        miss.append(old[:90])
        return False
    s = s.replace(old, new, count)
    return True


# 1) 히어로 칩
rep('<span class="chip p"><i></i>토너먼트 2위 · 6,997 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 7,312 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-16 18:32 확인 <b>토너먼트 2위</b> · 6,997 XP<br>1위 Margo Bog 14,674(<b>-7,677</b>) · 3위 MTD 3,608(<b>+3,389</b>) · 하트 3/5 · 보석 448 · 822일</div>',
    '<div class="m">12-16 21:35 확인 <b>토너먼트 2위</b> · 7,312 XP<br>1위 Margo Bog 14,674(<b>-7,362</b>) · 3위 MTD 3,608(<b>+3,704</b>) · 하트 4/5 · 보석 448 · 822일</div>')

# 3) 오늘의 핵심 (문단 전체 교체)
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 21:35 확인 <b>토너먼트 2위 · 7,312 XP</b>'
            '(18:32 6,997 → <b>+315</b> · 21시 회차 영어 점프 <b>6회 완주</b> — 섹션 8 유닛 37~42, 유닛 43은 오답으로 잠금 해제 실패) · '
            '1위와 <b>-7,362</b> · 3위와 <b>+3,704</b>예요. 4위 shizuka가 1,640 → 2,840으로 올라와 4위가 됐고, 1위 Margo Bog 14,674는 18:32 이후 변동 없어요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 3일</b> · 영어 점프는 <b>섹션 8 유닛 43</b>부터 다시 도전할게요. '
            '<b>822일 연속</b> · 보석 <b>448</b>(결제 0) · 하트 <b>4/5</b>.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 6,997 XP</span>', '<span>토너먼트 2위 · 7,312 XP</span>')
rep('<span>하트 3/5 · 12-20 마감</span>', '<span>하트 4/5 · 12-20 마감</span>')

# 5) 오늘의 점검 요약 머리
rep('<small>12.16 19:00 · 토너먼트 2위 6,997 XP · 822일 · 하트 3/5</small>',
    '<small>12.16 21:35 · 토너먼트 2위 7,312 XP · 822일 · 하트 4/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>18:32 확인 · 6,997 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>21:35 확인 · 7,312 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>6,997 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>7,312 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 14,674(<b>-7,677</b>) · 3위 MTD 3,608(<b>+3,389</b>) · 4위 Lena Filyanova 2,579 · 5위 shizuka 1,640</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 14,674(<b>-7,362</b>) · 3위 MTD 3,608(<b>+3,704</b>) · 4위 shizuka 2,840 · 5위 Lena Filyanova 2,579</p>')

# 21:00 회차 줄 추가 (18:00 회차 줄 앞)
new_row = ('            <p class="chk-li"><span class="mu">21:00 회차: 영어 점프 테스트 6회 완주(+300 XP — 섹션 8 유닛 37·38·39·40·41·42 · '
           '무료 2배 XP 부스트 없음) · 유닛 43 점프는 오답으로 잠금 해제 실패(+15 XP만) · 토너먼트 2위 7,312 XP(+315) · '
           '보석 448 그대로(결제 0) · 하트 4/5 · 822일 · 학습 뒤 일본어 코스 복귀 확인 · 다음 후보 섹션 8 유닛 43</span></p>\n'
           '            <p class="chk-li"><span class="mu">18:00 회차')
rep('            <p class="chk-li"><span class="mu">18:00 회차', new_row)

rep('<p class="chk-li"><b>822일</b> 연속 · 보석 <b>448</b>(결제 0) · 하트 <b>3/5</b> · 마감 <b>12-20 19:00</b>(4일 남음 · 상위 10위 준결승)</p>',
    '<p class="chk-li"><b>822일</b> 연속 · 보석 <b>448</b>(결제 0) · 하트 <b>4/5</b> · 마감 <b>12-20 19:00</b>(3일 남음 · 상위 10위 준결승)</p>')

# 7) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 6,997 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 7,312 XP!</span>')
rep('<span class="desc">822일 연속 · 토너먼트 2위 6,997 XP · 1위와 -7,677</span>',
    '<span class="desc">822일 연속 · 토너먼트 2위 7,312 XP · 1위와 -7,362</span>')

# 8) 듀오링고 탭
rep('<span class="chip p"><i></i>하트 3/5</span>', '<span class="chip p"><i></i>하트 4/5</span>')
rep('<div class="head-note">2위 · 6,997 XP 🦉</div>', '<div class="head-note">2위 · 7,312 XP 🦉</div>')
rep('현재 <b>2위 6,997 XP</b>(1위 Margo Bog 14,674와 <b>-7,677</b>, 3위 MTD 3,608와 <b>+3,389</b>)',
    '현재 <b>2위 7,312 XP</b>(1위 Margo Bog 14,674와 <b>-7,362</b>, 3위 MTD 3,608와 <b>+3,704</b>)')

# 9) 리더보드 표
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:47%"></i></div>
            </div>
            <div class="xp">6,997<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:50%"></i></div>
            </div>
            <div class="xp">7,312<small>XP</small></div>''')

rep('''            <div class="rk">4</div>
            <div class="who">
              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:18%"></i></div>
            </div>
            <div class="xp">2,579<small>XP</small></div>''',
    '''            <div class="rk">4</div>
            <div class="who">
              <div class="nm">shizuka</div>
              <div class="bar"><i style="width:19%"></i></div>
            </div>
            <div class="xp">2,840<small>XP</small></div>''')

rep('''            <div class="rk">5</div>
            <div class="who">
              <div class="nm">shizuka</div>
              <div class="bar"><i style="width:11%"></i></div>
            </div>
            <div class="xp">1,640<small>XP</small></div>''',
    '''            <div class="rk">5</div>
            <div class="who">
              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:18%"></i></div>
            </div>
            <div class="xp">2,579<small>XP</small></div>''')

rep('''            <div class="rk">6</div>
            <div class="who">
              <div class="nm">けっけ</div>
              <div class="bar"><i style="width:8%"></i></div>
            </div>
            <div class="xp">1,101<small>XP</small></div>''',
    '''            <div class="rk">6</div>
            <div class="who">
              <div class="nm">조성호</div>
              <div class="bar"><i style="width:9%"></i></div>
            </div>
            <div class="xp">1,337<small>XP</small></div>''')

rep('''            <div class="rk">7</div>
            <div class="who">
              <div class="nm">조성호</div>
              <div class="bar"><i style="width:7%"></i></div>
            </div>
            <div class="xp">1,043<small>XP</small></div>''',
    '''            <div class="rk">7</div>
            <div class="who">
              <div class="nm">けっけ</div>
              <div class="bar"><i style="width:9%"></i></div>
            </div>
            <div class="xp">1,325<small>XP</small></div>''')

rep('<div class="xp">295<small>XP</small></div>', '<div class="xp">345<small>XP</small></div>')

# 10) 하단 foot
rep('<p class="foot">무료 계정 · 하트 3/5 · 보석 448개 · 토너먼트 2위 6,997 XP · 12-16 18:32 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 448개 · 토너먼트 2위 7,312 XP · 12-16 21:35 기준</p>')

# 11) 올빼미 대사
rep("'토너먼트 2위 6,997 XP · 1위와 7,677 차 🦉'", "'토너먼트 2위 7,312 XP · 1위와 7,362 차 🦉'")
rep("'하트 3/5예요 · 다음은 연습으로 회복!'", "'하트 4/5예요 · 점프로 계속 달려요!'")

# 12) 21:00 회차 상세 노트 (18:00 노트 앞에 삽입)
detail = ('        <p class="note">🆕 <b>12-16 21:00 정기 회차</b>(21:01~21:40) — <b>영어 점프 테스트</b>를 <b>보석 0개</b>로 <b>6회</b> 완주했어요'
          '(+300 XP — <code>/lesson/unit/862/test</code>(<b>섹션 8 유닛 37</b>) · <code>/863/test</code>(<b>유닛 38</b>) · <code>/864/test</code>(<b>유닛 39</b>) · '
          '<code>/865/test</code>(<b>유닛 40</b>) · <code>/866/test</code>(<b>유닛 41</b>) · <code>/867/test</code>(<b>유닛 42</b>)). '
          '이어 도전한 <b>유닛 43 점프</b>(<code>/868/test</code>)는 오답이 5개 이상 나와 <b>잠금 해제 실패</b>(잔여 XP 약 +15)로 마감했어요. '
          '상점·퀘스트에 <b>무료 2배 XP 부스트는 없었고</b>(일일 퀘스트 3종 완료 상태), 6회 모두 <b>+50 XP · 유닛 잠금 해제</b>로 끝났어요. '
          '21:35 리더보드 확인 결과 <b>2위 7,312 XP</b>(18:32 6,997 → <b>+315</b> — 점프 300 + 기타 15) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 14,674(<b>-7,362</b>, 18:32 이후 변동 없음) · 3위 <b>MTD</b> 3,608(<b>+3,704</b>) · '
          '4위 <b>shizuka</b> 2,840(1,640 → 급등) · 5위 Lena Filyanova 2,579 · 6위 조성호 1,337 · 7위 けっけ 1,325 · 8위 Yıldız 705 · 9위 Kei 478 · 10위 sumaiya mahdia 345'
          '(마감 12-20 19:00, <b>3일</b>). <b>822일 연속 스트릭</b> · <b>보석 448</b>(결제 0 · 시작 448 그대로) · 하트 <b>4/5</b>. '
          '학습 뒤 <code>/courses</code>에서 <b>일본어 코스로 복귀 확인</b>(제목 「… 일본어 과정을 배워보세요」· 사이드바 「문자」· 섹션 8 유닛 199 화면). '
          '다음 후보: <b>섹션 8 유닛 43 점프 재도전</b>(<code>/lesson/unit/868/test</code>). '
          '리더보드 <code>downloads/duolingo/2026-12-16/리더보드_2100.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-16 18:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-16 18:00 정기 회차</b>')

# 13) STATUS_VER
rep("var STATUS_VER = '20261216_1900';", "var STATUS_VER = '20261216_2135';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
print('STATUS_VER:', re.search(r"var STATUS_VER = '[^']*'", s).group(0))
print('7,312 count:', s.count('7,312'), '| 6,997 left:', s.count('6,997'))
