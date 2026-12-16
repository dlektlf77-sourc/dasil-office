#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-16 18:00 듀오링고 정기 회차 (18:32 리더보드 확인)
import io

P = 'index.html'
s = io.open(P, encoding='utf-8').read()
orig = s
miss = []


def rep(old, new, count=1):
    global s
    if s.count(old) < count:
        miss.append(old[:80])
        return False
    s = s.replace(old, new, count)
    return True


# 1) 히어로 칩
rep('<span class="chip p"><i></i>토너먼트 2위 · 6,783 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 6,997 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-16 15:35 확인 <b>토너먼트 2위</b> · 6,783 XP<br>1위 Margo Bog 14,674(<b>-7,891</b>) · 3위 Lena Filyanova 2,579(<b>+4,204</b>) · 하트 4/5 · 보석 448 · 822일</div>',
    '<div class="m">12-16 18:32 확인 <b>토너먼트 2위</b> · 6,997 XP<br>1위 Margo Bog 14,674(<b>-7,677</b>) · 3위 MTD 3,608(<b>+3,389</b>) · 하트 3/5 · 보석 448 · 822일</div>')

# 3) 오늘의 핵심
rep('🦉 <b>오늘의 핵심</b> · 15:35 확인 <b>토너먼트 2위 · 6,783 XP</b>(12:31 6,468 → <b>+315</b> · 15시 회차 영어 점프 <b>6회 완주</b> — 섹션 8 유닛 27~32) · 1위와 <b>-7,891</b> · 3위와 <b>+4,204</b>예요. 1위 Margo Bog 14,674는 12:31 이후 +10, 목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 4일</b> · 영어 점프는 <b>섹션 8 유닛 33</b>부터 이어갈게요. <b>822일 연속</b> · 보석 <b>448</b>(결제 0) · 하트 <b>4/5</b>.',
    '🦉 <b>오늘의 핵심</b> · 18:32 확인 <b>토너먼트 2위 · 6,997 XP</b>(15:35 6,783 → <b>+214</b> · 18시 회차 영어 점프 <b>4회 완주</b> — 섹션 8 유닛 33~36) · 1위와 <b>-7,677</b> · 3위와 <b>+3,389</b>예요. 3위 MTD가 2,057 → 3,608로 급등해 3위로 올라왔어요. 1위 Margo Bog 14,674는 15:35 이후 변동 없고, 목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 4일</b> · 영어 점프는 <b>섹션 8 유닛 37</b>부터 이어갈게요. <b>822일 연속</b> · 보석 <b>448</b>(결제 0) · 하트 <b>3/5</b>.')

# 4) kv 칩
rep('<span>토너먼트 2위 · 6,783 XP</span>', '<span>토너먼트 2위 · 6,997 XP</span>')
rep('<span>하트 4/5 · 12-20 마감</span>', '<span>하트 3/5 · 12-20 마감</span>')

# 5) 점검 요약
rep('<small>12.16 15:35 · 토너먼트 2위 6,783 XP · 822일 · 하트 4/5</small>',
    '<small>12.16 18:32 · 토너먼트 2위 6,997 XP · 822일 · 하트 3/5</small>')
rep('<h3><span class="n">4</span>듀오링고<small>15:35 확인 · 6,783 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>18:32 확인 · 6,997 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>6,783 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>6,997 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 14,674(<b>-7,891</b>) · 3위 Lena Filyanova 2,579(<b>+4,204</b>) · 4위 MTD 2,057 · 5위 shizuka 1,640</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 14,674(<b>-7,677</b>) · 3위 MTD 3,608(<b>+3,389</b>) · 4위 Lena Filyanova 2,579 · 5위 shizuka 1,640</p>')
rep('            <p class="chk-li"><span class="mu">15:00 회차: 영어 점프 테스트 6회 완주',
    '            <p class="chk-li"><span class="mu">18:00 회차: 영어 점프 테스트 4회 완주(+200 XP — 섹션 8 유닛 33·34·35·36 · 무료 2배 XP 부스트 없음) · 토너먼트 2위 6,997 XP(+214) · 보석 448 그대로(결제 0) · 하트 3/5 · 822일 · 학습 뒤 일본어 코스 복귀 확인 · 다음 후보 섹션 8 유닛 37</span></p>\n            <p class="chk-li"><span class="mu">15:00 회차: 영어 점프 테스트 6회 완주')
rep('<p class="chk-li"><b>822일</b> 연속 · 보석 <b>448</b>(결제 0) · 하트 <b>4/5</b> · 마감 <b>12-20 19:00</b>(4일 남음 · 상위 10위 준결승)</p>',
    '<p class="chk-li"><b>822일</b> 연속 · 보석 <b>448</b>(결제 0) · 하트 <b>3/5</b> · 마감 <b>12-20 19:00</b>(4일 남음 · 상위 10위 준결승)</p>')

# 6) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 6,783 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 6,997 XP!</span>')
rep('<span class="desc">822일 연속 · 토너먼트 2위 6,783 XP · 1위와 -7,891</span>',
    '<span class="desc">822일 연속 · 토너먼트 2위 6,997 XP · 1위와 -7,677</span>')

# 7) 듀오링고 탭
rep('<span class="chip p"><i></i>하트 4/5</span>', '<span class="chip p"><i></i>하트 3/5</span>')
rep('<div class="head-note">2위 · 6,783 XP 🦉</div>', '<div class="head-note">2위 · 6,997 XP 🦉</div>')
rep('현재 <b>2위 6,783 XP</b>(1위 Margo Bog 14,674와 <b>-7,891</b>, 3위 Lena Filyanova 2,579와 <b>+4,204</b>)',
    '현재 <b>2위 6,997 XP</b>(1위 Margo Bog 14,674와 <b>-7,677</b>, 3위 MTD 3,608와 <b>+3,389</b>)')

# 리더보드 표 — 2위 XP·바
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:46%"></i></div>
            </div>
            <div class="xp">6,783<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:47%"></i></div>
            </div>
            <div class="xp">6,997<small>XP</small></div>''')

# 3위 = MTD 3,608 (2,057 → 3,608 급등)
rep('''          <div class="lb-row">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:18%"></i></div>
            </div>
            <div class="xp">2,579<small>XP</small></div>
          </div>''',
    '''          <div class="lb-row">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">MTD</div>
              <div class="bar"><i style="width:25%"></i></div>
            </div>
            <div class="xp">3,608<small>XP</small></div>
          </div>''')

# 4위 = Lena Filyanova 2,579
rep('''          <div class="lb-row">
            <div class="rk">4</div>
            <div class="who">
              <div class="nm">MTD</div>
              <div class="bar"><i style="width:14%"></i></div>
            </div>
            <div class="xp">2,057<small>XP</small></div>
          </div>''',
    '''          <div class="lb-row">
            <div class="rk">4</div>
            <div class="who">
              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:18%"></i></div>
            </div>
            <div class="xp">2,579<small>XP</small></div>
          </div>''')

# 10위 = sumaiya mahdia 295
rep('''              <div class="nm">sumaiya mahdia · 준결승 마지노선</div>
              <div class="bar"><i style="width:2%"></i></div>
            </div>
            <div class="xp">245<small>XP</small></div>''',
    '''              <div class="nm">sumaiya mahdia · 준결승 마지노선</div>
              <div class="bar"><i style="width:2%"></i></div>
            </div>
            <div class="xp">295<small>XP</small></div>''')

# 새 회차 기록
new_note = ('        <p class="note">🆕 <b>12-16 18:00 정기 회차</b>(18:01~18:32) — <b>영어 점프 테스트</b>를 <b>보석 0개</b>로 <b>4회</b> 완주했어요'
            '(+200 XP — <code>/lesson/unit/858/test</code>(<b>섹션 8 유닛 33</b>) · <code>/859/test</code>(<b>유닛 34</b>) · '
            '<code>/860/test</code>(<b>유닛 35</b>) · <code>/861/test</code>(<b>유닛 36</b>)). '
            '상점·퀘스트에 무료 2배 XP 부스트는 없었고(일일 퀘스트 3종 완료 상태), 4회 모두 <b>+50 XP · 유닛 잠금 해제</b>로 끝났어요. '
            '18:32 리더보드 확인 결과 <b>2위 6,997 XP</b>(15:35 6,783 → <b>+214</b> — 점프 200 + 기타 14) · 1위 <b>Margo Bog минхоша and Lixx</b> 14,674(<b>-7,677</b>, 15:35 이후 변동 없음) · '
            '3위 <b>MTD</b> 3,608(<b>+3,389</b>, 15:35 2,057에서 급등) · 4위 Lena Filyanova 2,579 · 5위 shizuka 1,640 · 6위 けっけ 1,101 · 7위 조성호 1,043 · 8위 Yıldız 705 · 9위 Kei 478 · 10위 sumaiya mahdia 295 · 11위 Jenny He 241'
            '(마감 12-20 19:00, <b>4일</b>). <b>822일 연속 스트릭</b> · <b>보석 448</b>(결제 0 · 시작 448 그대로) · 하트 <b>3/5</b>. '
            '학습 뒤 <code>/courses</code>에서 <b>일본어 코스로 복귀 확인</b>(제목 「… 일본어 과정을 배워보세요」· 사이드바 「문자」· 섹션 8 유닛 199 화면). '
            '다음 후보: <b>섹션 8 유닛 37 점프</b>(<code>/lesson/unit/862/test</code>). 리더보드 <code>downloads/duolingo/2026-12-16/리더보드_1800.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-16 15:00 정기 회차</b>', new_note + '        <p class="note">🆕 <b>12-16 15:00 정기 회차</b>')

rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 6,783 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 6,997 XP</div>')
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 448개 · 토너먼트 2위 6,783 XP · 12-16 15:35 기준</p>',
    '<p class="foot">무료 계정 · 하트 3/5 · 보석 448개 · 토너먼트 2위 6,997 XP · 12-16 18:32 기준</p>')

# 8) 셋톡 요약 @꿍이 줄 추가
rep('            <li><b>@꿍이</b> — <b>12-16 15:35 확인 토너먼트 2위 6,783 XP</b>',
    '            <li><b>@꿍이</b> — <b>12-16 18:32 확인 토너먼트 2위 6,997 XP</b>(18:00 회차 영어 점프 테스트 <b>4회</b> 완주 · 섹션 8 유닛 33~36 · +200) · 1위 14,674(<b>-7,677</b>) · 3위 MTD 3,608(<b>+3,389</b>) · 보석 <b>448</b> · 하트 <b>3/5</b> · <b>822일</b></li>\n'
    '            <li><b>@꿍이</b> — <b>12-16 15:35 확인 토너먼트 2위 6,783 XP</b>')

# 9) 올빼미 대사
rep("'토너먼트 2위 6,783 XP · 1위와 7,891 차 🦉',", "'토너먼트 2위 6,997 XP · 1위와 7,677 차 🦉',")
rep("'하트 4/5예요 · 다음은 연습으로 회복!',", "'하트 3/5예요 · 다음은 연습으로 회복!',")
rep("['owl', '822일 연속 스트릭! 토너먼트는 2위 6,783 XP · 3위와 +4,204 · 보석 448 🦉', 42],",
    "['owl', '822일 연속 스트릭! 토너먼트는 2위 6,997 XP · 3위와 +3,389 · 보석 448 🦉', 42],")

# 10) 버전
rep("var STATUS_VER = '20261216_1535';", "var STATUS_VER = '20261216_1832';")

if miss:
    print('MISS:', miss)
else:
    io.open(P, 'w', encoding='utf-8').write(s)
    print('OK, changed:', s != orig)
