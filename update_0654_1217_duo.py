#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-17 06:00 듀오링고 정기 회차 (06:54 리더보드 확인 · 타임아웃 마무리)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 7,939 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 8,059 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-17 03:35 확인 <b>토너먼트 2위</b> · 7,939 XP<br>1위 Margo Bog 14,674(<b>-6,735</b>) · 3위 MTD 3,608(<b>+4,331</b>) · 하트 2/5 · 보석 462 · 823일</div>',
    '<div class="m">12-17 06:54 확인 <b>토너먼트 2위</b> · 8,059 XP<br>1위 Margo Bog 17,742(<b>-9,683</b>) · 3위 MTD 3,608(<b>+4,451</b>) · 하트 3/5 · 보석 462 · 823일</div>')

# 3) 오늘의 핵심
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 06:54 확인 <b>토너먼트 2위 · 8,059 XP</b>'
            '(03:35 7,939 → <b>+120</b> · 06시 회차 영어 점프 <b>유닛 55·56 완주</b>, 유닛 57은 시간 초과로 미완료) · '
            '1위와 <b>-9,683</b> · 3위와 <b>+4,451</b>예요. 1위 Margo Bog가 밤사이 14,674 → 17,742로 <b>+3,068</b> 올렸고, '
            '6위 けっけ도 1,325 → 1,560으로 올라왔어요. 목표는 <b>2위·상위 10위 준결승 사수</b>예요. '
            '<b>12-20 19:00 마감까지 3일</b> · 영어 점프는 <b>섹션 8 유닛 57</b>부터 다시 도전할게요. '
            '<b>823일 연속</b> · 보석 <b>462</b>(결제 0) · 하트 <b>3/5</b>.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 7,939 XP</span>', '<span>토너먼트 2위 · 8,059 XP</span>')
rep('<span>하트 2/5 · 12-20 마감</span>', '<span>하트 3/5 · 12-20 마감</span>')

# 5) 오늘의 점검 요약 머리
rep('<small>12.17 03:35 · 토너먼트 2위 7,939 XP · 823일 · 하트 2/5</small>',
    '<small>12.17 06:54 · 토너먼트 2위 8,059 XP · 823일 · 하트 3/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>03:35 확인 · 7,939 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>06:54 확인 · 8,059 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>7,939 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>8,059 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 14,674(<b>-6,735</b>) · 3위 MTD 3,608(<b>+4,331</b>) · 4위 Lena Filyanova 3,265 · 5위 shizuka 2,840</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 17,742(<b>-9,683</b>) · 3위 MTD 3,608(<b>+4,451</b>) · 4위 Lena Filyanova 3,265 · 5위 shizuka 2,840</p>')

# 06:00 회차 줄 추가 (03:00 회차 줄 앞)
new_row = ('            <p class="chk-li"><span class="mu">06:00 회차: 영어 점프 테스트 유닛 55·56 완주(+100 XP — 유닛 55는 재도전 끝에 통과) · '
           '유닛 57 점프는 진행 중 회차 시간 초과(timed_out)로 잠금 해제 미완료 · 토너먼트 2위 8,059 XP(+120) · '
           '보석 462 그대로(결제 0) · 하트 2/5→3/5 · 823일 · 학습 뒤 일본어 코스 복귀 확인 · 다음 후보 섹션 8 유닛 57</span></p>\n'
           '            <p class="chk-li"><span class="mu">03:00 회차')
rep('            <p class="chk-li"><span class="mu">03:00 회차', new_row)

rep('<p class="chk-li"><b>823일</b> 연속 · 보석 <b>462</b>(결제 0) · 하트 <b>2/5</b> · 마감 <b>12-20 19:00</b>(3일 남음 · 상위 10위 준결승)</p>',
    '<p class="chk-li"><b>823일</b> 연속 · 보석 <b>462</b>(결제 0) · 하트 <b>3/5</b> · 마감 <b>12-20 19:00</b>(3일 남음 · 상위 10위 준결승)</p>')

# 7) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 7,939 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 8,059 XP!</span>')
rep('<span class="desc">823일 연속 · 토너먼트 2위 7,939 XP · 1위와 -6,735</span>',
    '<span class="desc">823일 연속 · 토너먼트 2위 8,059 XP · 1위와 -9,683</span>')

# 8) 듀오링고 탭 머리·스트릭·칩
rep('<div class="n">821<small>일</small></div>', '<div class="n">823<small>일</small></div>')
rep('<div class="cap">연속 스트릭 · 12-15 03:31 확인</div>',
    '<div class="cap">연속 스트릭 · 12-17 06:54 확인</div>')
rep('<span class="chip p"><i></i>하트 2/5</span>', '<span class="chip p"><i></i>하트 3/5</span>')
rep('<span class="chip g"><i></i>보석 448</span>', '<span class="chip g"><i></i>보석 462</span>')

# 9) 토너먼트 카드 설명·표
rep('<div class="head-note">2위 · 7,939 XP 🦉</div>', '<div class="head-note">2위 · 8,059 XP 🦉</div>')
rep('현재 <b>2위 7,939 XP</b>(1위 Margo Bog 14,674와 <b>-6,735</b>, 3위 MTD 3,608와 <b>+4,331</b>)',
    '현재 <b>2위 8,059 XP</b>(1위 Margo Bog 17,742와 <b>-9,683</b>, 3위 MTD 3,608와 <b>+4,451</b>)')

# 표 1위
rep('''              <div class="nm">Margo Bog минхоша and Lixx</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">14,674<small>XP</small></div>''',
    '''              <div class="nm">Margo Bog минхоша and Lixx</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">17,742<small>XP</small></div>''')

# 표 2위(다율)
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:53%"></i></div>
            </div>
            <div class="xp">7,939<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:45%"></i></div>
            </div>
            <div class="xp">8,059<small>XP</small></div>''')

# 표 3위 MTD
rep('''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:25%"></i></div>''',
    '''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:20%"></i></div>''')

# 표 4위 Lena
rep('''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:22%"></i></div>''',
    '''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:18%"></i></div>''')

# 표 5위 shizuka
rep('''              <div class="nm">shizuka</div>
              <div class="bar"><i style="width:19%"></i></div>''',
    '''              <div class="nm">shizuka</div>
              <div class="bar"><i style="width:16%"></i></div>''')

# 표 6위 조성호 → けっけ 1,560
rep('''              <div class="nm">조성호</div>
              <div class="bar"><i style="width:9%"></i></div>
            </div>
            <div class="xp">1,361<small>XP</small></div>''',
    '''              <div class="nm">けっけ</div>
              <div class="bar"><i style="width:9%"></i></div>
            </div>
            <div class="xp">1,560<small>XP</small></div>''')

# 표 7위 けっけ → 조성호 1,361
rep('''              <div class="nm">けっけ</div>
              <div class="bar"><i style="width:9%"></i></div>
            </div>
            <div class="xp">1,325<small>XP</small></div>''',
    '''              <div class="nm">조성호</div>
              <div class="bar"><i style="width:8%"></i></div>
            </div>
            <div class="xp">1,361<small>XP</small></div>''')

# 표 8위 Yıldız
rep('''              <div class="nm">Yıldız</div>
              <div class="bar"><i style="width:5%"></i></div>''',
    '''              <div class="nm">Yıldız</div>
              <div class="bar"><i style="width:4%"></i></div>''')

# 표 9위 Kei
rep('''              <div class="nm">Kei</div>
              <div class="bar"><i style="width:4%"></i></div>''',
    '''              <div class="nm">Kei</div>
              <div class="bar"><i style="width:3%"></i></div>''')

# 표 10위 sumaiya
rep('''              <div class="nm">sumaiya mahdia · 준결승 마지노선</div>
              <div class="bar"><i style="width:2%"></i></div>''',
    '''              <div class="nm">sumaiya mahdia · 준결승 마지노선</div>
              <div class="bar"><i style="width:3%"></i></div>''')

# 10) 하단 foot
rep('<p class="foot">무료 계정 · 하트 2/5 · 보석 462개 · 토너먼트 2위 7,939 XP · 12-17 03:35 기준</p>',
    '<p class="foot">무료 계정 · 하트 3/5 · 보석 462개 · 토너먼트 2위 8,059 XP · 12-17 06:54 기준</p>')

# 11) 카운트다운 카드
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 7,939 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 8,059 XP</div>')

# 12) 올빼미 대사
rep("'토너먼트 2위 7,939 XP · 1위와 6,735 차 🦉'",
    "'토너먼트 2위 8,059 XP · 1위와 9,683 차 🦉'")
rep("'하트 2/5예요 · 연습으로 채워요!'", "'하트 3/5예요 · 점프로 이어가요!'")

# 13) 06:00 회차 상세 노트 (03:00 노트 앞에 삽입)
detail = ('        <p class="note">🆕 <b>12-17 06:00 정기 회차</b>(06:00~06:50 · <b>50분 타임아웃</b>) — <b>영어 점프 테스트</b>를 <b>보석 0개</b>로 이어 돌렸어요. '
          '먼저 <b>섹션 8 유닛 55</b>(<code>/lesson/unit/880/test</code>)를 재도전 끝에 완주하고, 이어 <b>유닛 56</b> 점프도 완주해 <b>+100 XP</b>를 냈어요. '
          '그다음 <b>유닛 57</b> 점프를 시작했지만 도중에 회차 시간이 끝나(<b>timed_out</b>) 잠금 해제를 마치지 못했어요(그래서 유닛 57은 아직 미완료 · 페이지에 「유닛 57(으)로 건너뜁니다」가 그대로 남아 있어요). '
          '06:54 리더보드 확인 결과 <b>2위 8,059 XP</b>(03:35 7,939 → <b>+120</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 17,742(<b>-9,683</b> · 밤사이 14,674 → <b>+3,068</b>) · 3위 <b>MTD</b> 3,608(<b>+4,451</b>) · '
          '4위 <b>Lena Filyanova</b> 3,265 · 5위 <b>shizuka</b> 2,840 · 6위 <b>けっけ</b> 1,560(1,325 → 상승) · 7위 조성호 1,361 · 8위 Yıldız 705 · 9위 Kei 532 · 10위 sumaiya mahdia 445'
          '(마감 12-20 19:00, <b>3일</b> 남음 · 상위 10위 준결승). <b>823일 연속 스트릭</b> · <b>보석 462</b>(결제 0 · 시작 462 그대로) · 하트 <b>3/5</b>(2/5 → 3/5). '
          '학습 뒤 <code>/courses</code>에서 <b>일본어 코스로 복귀 확인</b>(제목 「… 일본어 과정을 배워보세요」· 사이드바 「문자」· 섹션 8 유닛 199 화면). '
          '다음 후보: <b>섹션 8 유닛 57 점프 재도전</b>. '
          '리더보드 <code>downloads/duolingo/2026-12-17/리더보드_0600.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-17 03:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-17 03:00 정기 회차</b>')

# 14) STATUS_VER
rep("var STATUS_VER = '20261217_0335';", "var STATUS_VER = '20261217_0654';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
print('STATUS_VER:', re.search(r"var STATUS_VER = '[^']*'", s).group(0))
print('8,059 count:', s.count('8,059'), '| 7,939 left:', s.count('7,939'))
print('17,742 count:', s.count('17,742'), '| 14,674 left:', s.count('14,674'))
