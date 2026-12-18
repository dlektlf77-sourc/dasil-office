#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 00:00 정기 회차(영어 점프 5회 통과, 00:25 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 11,808 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 12,113 XP</span>')
rep('<span class="chip"><i></i>🔥 824일 연속 스트릭</span>',
    '<span class="chip"><i></i>🔥 825일 연속 스트릭</span>')

# 2) 대표 카드
rep('<div class="m">12-18 15:30 확인 <b>토너먼트 2위</b> · 11,808 XP<br>1위 Margo Bog 20,047(<b>-8,239</b>) · 3위 MTD 5,912(<b>+5,896</b>) · 하트 5/5 · 보석 477 · 824일</div>',
    '<div class="m">12-19 00:25 확인 <b>토너먼트 2위</b> · 12,113 XP<br>1위 Margo Bog 20,419(<b>-8,306</b>) · 3위 MTD 7,925(<b>+4,188</b>) · 하트 3/5 · 보석 617 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 00:25 확인 <b>토너먼트 2위 · 12,113 XP</b>'
            '(15:30 11,808 → <b>+305</b> = 영어 점프 테스트 5회 통과 250 XP + 콤보·퀘스트 보너스 55) · '
            '1위와 <b>-8,306</b> · 3위와 <b>+4,188</b>예요. 1위 Margo Bog 20,419 · 3위 MTD 7,925 · 4위 Lena Filyanova 5,289 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>617개</b>(스트릭 825일 목표 보상 +125 · 퀘스트 +15 · 결제 0)예요. <b>825일 연속</b> 갱신 · 하트 <b>3/5</b> · 영어 점수 <b>128</b>. '
            '00시 정기 회차로 <b>섹션 8 유닛 136</b>까지 열었고, 다음은 <b>유닛 137</b>(<code>/lesson/unit/962/test</code>) 점프예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 11,808 XP</span>', '<span>토너먼트 2위 · 12,113 XP</span>')
rep('<span>824일 연속 · 보석 477</span>', '<span>825일 연속 · 보석 617</span>')
rep('<span>하트 5/5 · 12-20 마감</span>', '<span>하트 3/5 · 12-20 마감</span>')

# 5) 점검 요약 머리
rep('<small>12.18 15:30 · 토너먼트 2위 11,808 XP · 824일 · 하트 5/5</small>',
    '<small>12.19 00:25 · 토너먼트 2위 12,113 XP · 825일 · 하트 3/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>15:30 확인 · 11,808 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>00:25 확인 · 12,113 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>11,808 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>12,113 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 20,047(<b>-8,239</b>) · 3위 MTD 5,912(<b>+5,896</b>) · 4위 Lena Filyanova 5,149 · 5위 shizuka 3,203</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 20,419(<b>-8,306</b>) · 3위 MTD 7,925(<b>+4,188</b>) · 4위 Lena Filyanova 5,289 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (15:00 정기 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">15:00 정기 회차(15:00~15:30 학습 · 15:30 리더보드 확인):'
new_line = ('            <p class="chk-li"><span class="mu">00:00 정기 회차(00:00~00:25 학습 · 00:25 리더보드 확인): '
            '영어 무료 점프 테스트 <b>5회 통과</b>(+250 XP) — 섹션 8 <b>유닛 132</b>(<code>/lesson/unit/957/test</code>) · '
            '<b>유닛 133</b>(<code>/lesson/unit/958/test</code>) · <b>유닛 134</b>(<code>/lesson/unit/959/test</code>) · '
            '<b>유닛 135</b>(<code>/lesson/unit/960/test</code>) · <b>유닛 136</b>(<code>/lesson/unit/961/test</code>) → 다음은 '
            '<b>유닛 137</b>(<code>/lesson/unit/962/test</code>). 콤보·퀘스트 보너스 55 XP 포함 <b>+305 XP</b> · '
            '스트릭 <b>825일</b> 달성(새 목표 850일 · 보석 +125) · 퀘스트 2개 완료(+15) · 보석 결제 0(477→617) · 하트 <b>3/5</b> · '
            '<b>825일 연속</b> 갱신 · 점프 뒤 일본어 코스 복귀 확인 · <b>토너먼트 2위 12,113 XP</b>(11,808 → +305)</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('15:00 회차 줄 앵커')

# 8) 상세 노트 추가 (15:00 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 00:00 정기 회차</b>(00:00~00:25 학습 · 00:25 리더보드 확인) — 토요일 첫 회차로, '
          '영어 무료 점프 테스트 <b>5회를 통과</b>해 <b>+305 XP</b>를 냈어요(점프 250 XP + 콤보·퀘스트 보너스 55). '
          '① <b>유닛 132</b>(<code>/lesson/unit/957/test</code>) → ② <b>유닛 133</b>(<code>/lesson/unit/958/test</code>) → '
          '③ <b>유닛 134</b>(<code>/lesson/unit/959/test</code>) → ④ <b>유닛 135</b>(<code>/lesson/unit/960/test</code>) → '
          '⑤ <b>유닛 136</b>(<code>/lesson/unit/961/test</code>) 모두 마지막 문항 뒤 「고득점하셨습니다! 50 XP」 완료 화면까지 가서 통과했고, '
          '다음은 <b>유닛 137</b>(<code>/lesson/unit/962/test</code>)예요. '
          '이번 회차 웹 상태: <b><code>/shop</code>·<code>/quests</code>를 직접 열어 확인했고</b> 웹 상점에는 보석 2배 XP 부스트 상품이 없어 '
          '<b>보석 결제 0</b>으로 진행했어요. '
          '<b>연속 스트릭 824일 → 825일 달성</b>: 목표 보상 보석 <b>+125</b>가 반영되고, 다음 목표 <b>850일(보석 125개)</b>을 선택했어요. '
          '퀘스트 2개 완료(<b>50 XP 획득하기</b> +5 · <b>레슨 3개에서 90% 이상 점수 받기</b> +10)로 보석은 <b>477 → 617</b>(+140)이 됐어요. '
          '오답이 몇 번 나 <b>하트 3/5</b>로 마쳤어요. '
          '00:25 리더보드 확인 결과 <b>2위 12,113 XP</b>(15:30 11,808 → <b>+305</b>) · 1위 <b>Margo Bog минхоша and Lixx</b> 20,419(<b>-8,306</b> · +372) · '
          '3위 <b>MTD</b> 7,925(<b>+4,188</b> · +2,013) · 4위 <b>Lena Filyanova</b> 5,289 · 5위 <b>shizuka</b> 3,734 · 6위 조성호 1,915 · '
          '7위 けっけ 1,885 · 8위 Yıldız 1,543 · 9위 Kei 1,315 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 '
          '(마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 준결승). '
          '<b>825일 연속</b> · <b>보석 617</b>(결제 0) · 하트 <b>3/5</b> · 영어 점수 <b>128</b>. '
          '점프 뒤 <code>/courses</code>에서 <b>일본어 코스 복귀 확인</b>(제목 「… 일본어 과정을 배워보세요」 · 사이드바 「문자」 · 섹션 8 유닛 199 · 일본어 점수 128). '
          '리더보드 <code>downloads/duolingo/2026-12-19/리더보드_0000.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-18 15:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-18 15:00 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 11,808 XP 🦉</div>', '<div class="head-note">2위 · 12,113 XP 🦉</div>')
rep('현재 <b>2위 11,808 XP</b>(1위 Margo Bog 20,047와 <b>-8,239</b>, 3위 MTD 5,912와 <b>+5,896</b>)',
    '현재 <b>2위 12,113 XP</b>(1위 Margo Bog 20,419와 <b>-8,306</b>, 3위 MTD 7,925와 <b>+4,188</b>)')

# 10) 리더보드 표 (행별)
rep('''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:29%"></i></div>
            </div>
            <div class="xp">5,912<small>XP</small></div>''',
    '''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:39%"></i></div>
            </div>
            <div class="xp">7,925<small>XP</small></div>''')
rep('''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:27%"></i></div>
            </div>
            <div class="xp">5,149<small>XP</small></div>''',
    '''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:26%"></i></div>
            </div>
            <div class="xp">5,289<small>XP</small></div>''')
rep('''              <div class="nm">shizuka</div>
              <div class="bar"><i style="width:16%"></i></div>
            </div>
            <div class="xp">3,203<small>XP</small></div>''',
    '''              <div class="nm">shizuka</div>
              <div class="bar"><i style="width:18%"></i></div>
            </div>
            <div class="xp">3,734<small>XP</small></div>''')
rep('''              <div class="nm">조성호</div>
              <div class="bar"><i style="width:9%"></i></div>
            </div>
            <div class="xp">1,663<small>XP</small></div>''',
    '''              <div class="nm">조성호</div>
              <div class="bar"><i style="width:9%"></i></div>
            </div>
            <div class="xp">1,915<small>XP</small></div>''')
rep('''              <div class="nm">けっけ</div>
              <div class="bar"><i style="width:8%"></i></div>
            </div>
            <div class="xp">1,560<small>XP</small></div>''',
    '''              <div class="nm">けっけ</div>
              <div class="bar"><i style="width:9%"></i></div>
            </div>
            <div class="xp">1,885<small>XP</small></div>''')
rep('''              <div class="nm">Yıldız</div>
              <div class="bar"><i style="width:6%"></i></div>
            </div>
            <div class="xp">1,284<small>XP</small></div>''',
    '''              <div class="nm">Yıldız</div>
              <div class="bar"><i style="width:8%"></i></div>
            </div>
            <div class="xp">1,543<small>XP</small></div>''')
rep('''              <div class="nm">Kei</div>
              <div class="bar"><i style="width:3%"></i></div>
            </div>
            <div class="xp">552<small>XP</small></div>''',
    '''              <div class="nm">Kei</div>
              <div class="bar"><i style="width:6%"></i></div>
            </div>
            <div class="xp">1,315<small>XP</small></div>''')
rep('''              <div class="nm">sumaiya mahdia · 준결승 마지노선</div>
              <div class="bar"><i style="width:3%"></i></div>
            </div>
            <div class="xp">525<small>XP</small></div>''',
    '''              <div class="nm">Jenny He · 준결승 마지노선</div>
              <div class="bar"><i style="width:4%"></i></div>
            </div>
            <div class="xp">851<small>XP</small></div>''')
rep('''              <div class="nm">Jenny He</div>
              <div class="bar"><i style="width:3%"></i></div>
            </div>
            <div class="xp">482<small>XP</small></div>''',
    '''              <div class="nm">sumaiya mahdia</div>
              <div class="bar"><i style="width:4%"></i></div>
            </div>
            <div class="xp">795<small>XP</small></div>''')

# 10b) 리더보드 1·2위 XP 와 스트릭 숫자
rep('<div class="xp">20,047<small>XP</small></div>', '<div class="xp">20,419<small>XP</small></div>')
rep('<div class="xp">11,808<small>XP</small></div>', '<div class="xp">12,113<small>XP</small></div>')
rep('<div class="n">824<small>일</small></div>', '<div class="n">825<small>일</small></div>')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 11,808 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 12,113 XP!</span>')
rep('<span class="desc">824일 연속 · 토너먼트 2위 11,808 XP · 1위와 -8,239</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 12,113 XP · 1위와 -8,306</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 11,808 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 12,113 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 11,808 XP · 1위와 8,239 차 🦉'", "'토너먼트 2위 12,113 XP · 1위와 8,306 차 🦉'")
rep("'하트 5/5예요 · 점프로 이어가요!'", "'하트 3/5예요 · 점프로 이어가요!'")

# 14) 스트릭 캡션·히어로 하트 칩·보석 칩
rep('<div class="cap">연속 스트릭 · 12-18 15:30 확인</div>', '<div class="cap">연속 스트릭 · 12-19 00:25 확인</div>')
rep('<span class="chip p"><i></i>하트 5/5</span>', '<span class="chip p"><i></i>하트 3/5</span>')
rep('<span class="chip g"><i></i>보석 477</span>', '<span class="chip g"><i></i>보석 617</span>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>824일</b> 연속 · 보석 <b>477</b>(결제 0) · 하트 <b>5/5</b> · 마감 <b>12-20 19:00</b>(2일 남음 · 상위 10위 준결승) · <b>다음 회차는 섹션 8 유닛 122 점프</b>(<code>/lesson/unit/947/test</code>)</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>3/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 섹션 8 유닛 137 점프</b>(<code>/lesson/unit/962/test</code>)</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 477개 · 토너먼트 2위 11,808 XP · 824일 · 12-18 15:30 기준</p>',
    '<p class="foot">무료 계정 · 하트 3/5 · 보석 617개 · 토너먼트 2위 12,113 XP · 825일 · 12-19 00:25 기준</p>')

# 17) STATUS_VER
rep("var STATUS_VER = '20261218_1530';", "var STATUS_VER = '20261219_0025';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('12,113:', s.count('12,113'), '| 11,808 left:', s.count('11,808'))
print('-8,306:', s.count('-8,306'), '| -8,239 left:', s.count('-8,239'))
print('+4,188:', s.count('+4,188'), '| +5,896 left:', s.count('+5,896'))
print('825:', s.count('825'), '| 824 left:', s.count('824'))
print('617:', s.count('617'), '| 477 left:', s.count('477'))
print('하트 3/5:', s.count('하트 3/5'))
