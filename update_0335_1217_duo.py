#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-17 03:00 듀오링고 정기 회차 (03:35 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 7,626 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 7,939 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-17 00:30 확인 <b>토너먼트 2위</b> · 7,626 XP<br>1위 Margo Bog 14,674(<b>-7,048</b>) · 3위 MTD 3,608(<b>+4,018</b>) · 하트 3/5 · 보석 462 · 823일</div>',
    '<div class="m">12-17 03:35 확인 <b>토너먼트 2위</b> · 7,939 XP<br>1위 Margo Bog 14,674(<b>-6,735</b>) · 3위 MTD 3,608(<b>+4,331</b>) · 하트 2/5 · 보석 462 · 823일</div>')

# 3) 오늘의 핵심
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 03:35 확인 <b>토너먼트 2위 · 7,939 XP</b>'
            '(00:30 7,626 → <b>+313</b> · 03시 회차 영어 점프 <b>6회 완주</b> — 섹션 8 유닛 49~54) · '
            '1위와 <b>-6,735</b> · 3위와 <b>+4,331</b>예요. 1위 Margo Bog 14,674는 18:32 이후 변동이 없고, '
            '4위 Lena Filyanova가 2,579 → 3,265로 올라왔어요. 목표는 <b>2위·상위 10위 준결승 사수</b>예요. '
            '<b>12-20 19:00 마감까지 3일</b> · 다음은 <b>섹션 8 유닛 55 점프</b>예요. '
            '<b>823일 연속</b> · 보석 <b>462</b>(결제 0) · 하트 <b>2/5</b>.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 7,626 XP</span>', '<span>토너먼트 2위 · 7,939 XP</span>')
rep('<span>하트 3/5 · 12-20 마감</span>', '<span>하트 2/5 · 12-20 마감</span>')

# 5) 점검 요약 머리
rep('<small>12.17 00:30 · 토너먼트 2위 7,626 XP · 823일 · 하트 3/5</small>',
    '<small>12.17 03:35 · 토너먼트 2위 7,939 XP · 823일 · 하트 2/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>00:30 확인 · 7,626 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>03:35 확인 · 7,939 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>7,626 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>7,939 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 14,674(<b>-7,048</b>) · 3위 MTD 3,608(<b>+4,018</b>) · 4위 shizuka 2,840 · 5위 Lena Filyanova 2,579</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 14,674(<b>-6,735</b>) · 3위 MTD 3,608(<b>+4,331</b>) · 4위 Lena Filyanova 3,265 · 5위 shizuka 2,840</p>')

# 7) 00:00 회차 줄 → 03:00 회차 줄 + 이전 00:00 기록 한 줄
old_line_start = '            <p class="chk-li"><span class="mu">00:00 회차: 영어 점프 테스트 6회 완주(+300 XP — 섹션 8 유닛 43·44·45·46·47·48'
idx = s.find(old_line_start)
if idx == -1:
    miss.append('00:00 회차 줄')
else:
    end_idx = s.find('</p>', idx) + 4
    old_block = s[idx:end_idx]
    new_block = ('            <p class="chk-li"><span class="mu">03:00 회차: 영어 점프 테스트 6회 완주(+300 XP — 섹션 8 유닛 49·50·51·52·53·54, '
                 '유닛 52는 무실점 · 유닛 49·51은 재도전 없이 통과) · 무료 2배 XP 부스트 없음 · 토너먼트 2위 7,939 XP(+313) · '
                 '보석 462 그대로(결제 0) · 하트 3/5→2/5 · 823일 · 학습 뒤 일본어 코스 복귀 확인 · 다음 후보 섹션 8 유닛 55</span></p>\n'
                 '            <p class="chk-li"><span class="mu">00:00 회차: 영어 점프 테스트 6회 완주(+300 XP — 섹션 8 유닛 43~48) · '
                 '토너먼트 2위 7,626 XP(+314) · 보석 462 · 하트 3/5 · 823일</span></p>')
    s = s[:idx] + new_block + s[end_idx:]

rep('<p class="chk-li"><b>823일</b> 연속 · 보석 <b>462</b>(결제 0) · 하트 <b>3/5</b> · 마감 <b>12-20 19:00</b>(3일 남음 · 상위 10위 준결승)</p>',
    '<p class="chk-li"><b>823일</b> 연속 · 보석 <b>462</b>(결제 0) · 하트 <b>2/5</b> · 마감 <b>12-20 19:00</b>(3일 남음 · 상위 10위 준결승)</p>')

# 8) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 7,626 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 7,939 XP!</span>')
rep('<span class="desc">823일 연속 · 토너먼트 2위 7,626 XP · 1위와 -7,048</span>',
    '<span class="desc">823일 연속 · 토너먼트 2위 7,939 XP · 1위와 -6,735</span>')

# 9) 듀오링고 탭
rep('<span class="chip p"><i></i>하트 3/5</span>', '<span class="chip p"><i></i>하트 2/5</span>')
rep('<div class="head-note">2위 · 7,626 XP 🦉</div>', '<div class="head-note">2위 · 7,939 XP 🦉</div>')
rep('현재 <b>2위 7,626 XP</b>(1위 Margo Bog 14,674와 <b>-7,048</b>, 3위 MTD 3,608와 <b>+4,018</b>)',
    '현재 <b>2위 7,939 XP</b>(1위 Margo Bog 14,674와 <b>-6,735</b>, 3위 MTD 3,608와 <b>+4,331</b>)')

# 10) 리더보드 표 (다율 행)
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:52%"></i></div>
            </div>
            <div class="xp">7,626<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:53%"></i></div>
            </div>
            <div class="xp">7,939<small>XP</small></div>''')

# 4위 Lena 3,265 / 5위 shizuka 2,840 로 순서 교체
old45 = '''          <div class="lb-row">
            <div class="rk">4</div>
            <div class="who">
              <div class="nm">shizuka</div>
              <div class="bar"><i style="width:19%"></i></div>
            </div>
            <div class="xp">2,840<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">5</div>
            <div class="who">
              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:18%"></i></div>
            </div>
            <div class="xp">2,579<small>XP</small></div>
          </div>'''
new45 = '''          <div class="lb-row">
            <div class="rk">4</div>
            <div class="who">
              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:22%"></i></div>
            </div>
            <div class="xp">3,265<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">5</div>
            <div class="who">
              <div class="nm">shizuka</div>
              <div class="bar"><i style="width:19%"></i></div>
            </div>
            <div class="xp">2,840<small>XP</small></div>
          </div>'''
rep(old45, new45)

# 11) 하단 foot
rep('<p class="foot">무료 계정 · 하트 3/5 · 보석 462개 · 토너먼트 2위 7,626 XP · 12-17 00:30 기준</p>',
    '<p class="foot">무료 계정 · 하트 2/5 · 보석 462개 · 토너먼트 2위 7,939 XP · 12-17 03:35 기준</p>')

# 12) 올빼미 대사
rep("'토너먼트 2위 7,626 XP · 1위와 7,048 차 🦉'", "'토너먼트 2위 7,939 XP · 1위와 6,735 차 🦉'")
rep("'하트 3/5예요 · 연습으로 채워요!'", "'하트 2/5예요 · 연습으로 채워요!'")

# 13) 03:00 회차 상세 노트 (00:00 노트 앞에 삽입)
detail = ('        <p class="note">🆕 <b>12-17 03:00 정기 회차</b>(03:00~03:34) — <b>영어 점프 테스트</b>를 <b>보석 0개</b>로 <b>6회</b> 완주했어요'
          '(+300 XP — <code>/lesson/unit/874/test</code>(<b>섹션 8 유닛 49</b> — 1차 시도는 영작 4문항 오답으로 실패, 재도전해 통과) · '
          '<code>/875/test</code>(<b>유닛 50</b>) · <code>/876/test</code>(<b>유닛 51</b>) · <code>/877/test</code>(<b>유닛 52</b> — 오답 0 · 「완벽한 레슨」) · '
          '<code>/878/test</code>(<b>유닛 53</b>) · <code>/879/test</code>(<b>유닛 54</b>)). '
          '6회 모두 <b>+50 XP · 유닛 잠금 해제</b>로 끝났고, 다음 후보는 <b>섹션 8 유닛 55 점프</b>(<code>/lesson/unit/880/test</code>)예요. '
          '상점·퀘스트에 <b>무료 2배 XP 부스트는 없었어요</b>. 이번 회차부터 <b>영작 문항은 「단어장 사용하기」로 단어 타일을 조립</b>해 정답률을 올렸어요. '
          '03:35 리더보드 확인 결과 <b>2위 7,939 XP</b>(00:30 7,626 → <b>+313</b> — 점프 300 + 퀘스트 보너스) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 14,674(<b>-6,735</b>, 18:32 이후 변동 없음) · 3위 <b>MTD</b> 3,608(<b>+4,331</b>) · '
          '4위 <b>Lena Filyanova</b> 3,265(2,579 → 3,265 상승) · 5위 <b>shizuka</b> 2,840 · 6위 조성호 1,361 · 7위 けっけ 1,325 · '
          '8위 Yıldız 705 · 9위 Kei 532 · 10위 sumaiya mahdia 445 · 11위 Jenny He 241(마감 12-20 19:00, <b>3일</b> · 상위 10위 준결승). '
          '<b>823일 연속</b> · <b>보석 462</b>(결제 0) · 하트 <b>3/5 → 2/5</b>. '
          '학습 뒤 <code>/courses</code>에서 <b>일본어 코스로 복귀 확인</b>(제목 「… 일본어 과정을 배워보세요」· 사이드바 「문자」· 섹션 8 유닛 199 화면). '
          '리더보드 <code>downloads/duolingo/2026-12-17/리더보드_0300.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-17 00:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-17 00:00 정기 회차</b>')

# 14) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 7,626 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 7,939 XP</div>')

# 15) STATUS_VER
rep("var STATUS_VER = '20261217_0030';", "var STATUS_VER = '20261217_0335';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
print('STATUS_VER:', re.search(r"var STATUS_VER = '[^']*'", s).group(0))
print('7,939 count:', s.count('7,939'), '| 7,626 left:', s.count('7,626'))
print('하트 2/5:', s.count('하트 2/5'), '| 하트 3/5 left:', s.count('하트 3/5'))
print('3,265:', s.count('3,265'), '| 2,579 left:', s.count('2,579'))
