#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-16 15:00 듀오링고 정기 회차 (15:35 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 6,468 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 6,783 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-16 12:31 확인 <b>토너먼트 2위</b> · 6,468 XP<br>1위 Margo Bog 14,664(<b>-8,196</b>) · 3위 Lena Filyanova 2,579(<b>+3,889</b>) · 하트 5/5 · 보석 448 · 822일</div>',
    '<div class="m">12-16 15:35 확인 <b>토너먼트 2위</b> · 6,783 XP<br>1위 Margo Bog 14,674(<b>-7,891</b>) · 3위 Lena Filyanova 2,579(<b>+4,204</b>) · 하트 4/5 · 보석 448 · 822일</div>')

# 3) 오늘의 핵심
rep('🦉 <b>오늘의 핵심</b> · 12:31 확인 <b>토너먼트 2위 · 6,468 XP</b>(09:15 6,140 → <b>+328</b> · 12시 회차 영어 점프 <b>5회 완주</b> — 섹션 8 유닛 22~26) · 1위와 <b>-8,196</b> · 3위와 <b>+3,889</b>이에요. 1위 Margo Bog 14,664는 09:15 이후 변동 없고, 목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 4일</b> · 영어 점프는 <b>섹션 8 유닛 27</b>부터 이어갈게요. <b>822일 연속</b> · 보석 <b>448</b>(결제 0) · 하트 <b>5/5</b>.',
    '🦉 <b>오늘의 핵심</b> · 15:35 확인 <b>토너먼트 2위 · 6,783 XP</b>(12:31 6,468 → <b>+315</b> · 15시 회차 영어 점프 <b>6회 완주</b> — 섹션 8 유닛 27~32) · 1위와 <b>-7,891</b> · 3위와 <b>+4,204</b>예요. 1위 Margo Bog 14,674는 12:31 이후 +10, 목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 4일</b> · 영어 점프는 <b>섹션 8 유닛 33</b>부터 이어갈게요. <b>822일 연속</b> · 보석 <b>448</b>(결제 0) · 하트 <b>4/5</b>.')

# 4) kv 칩
rep('<span>토너먼트 2위 · 6,468 XP</span>', '<span>토너먼트 2위 · 6,783 XP</span>')
rep('<span>하트 5/5 · 12-20 마감</span>', '<span>하트 4/5 · 12-20 마감</span>')

# 5) 점검 요약
rep('<small>12.16 12:31 · 토너먼트 2위 6,468 XP · 822일 · 하트 5/5</small>',
    '<small>12.16 15:35 · 토너먼트 2위 6,783 XP · 822일 · 하트 4/5</small>')
rep('<h3><span class="n">4</span>듀오링고<small>12:31 확인 · 6,468 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>15:35 확인 · 6,783 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>6,468 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>6,783 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 14,664(<b>-8,196</b>) · 3위 Lena Filyanova 2,579(<b>+3,889</b>) · 4위 MTD 2,057 · 5위 shizuka 1,640</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 14,674(<b>-7,891</b>) · 3위 Lena Filyanova 2,579(<b>+4,204</b>) · 4위 MTD 2,057 · 5위 shizuka 1,640</p>')
rep('            <p class="chk-li"><span class="mu">12:00 회차: 영어 점프 테스트 5회 완주',
    '            <p class="chk-li"><span class="mu">15:00 회차: 영어 점프 테스트 6회 완주(+300 XP — 섹션 8 유닛 27·28·29·30·31·32 · 무료 2배 XP 부스트 없음) · 토너먼트 2위 6,783 XP(+315) · 보석 448 그대로(결제 0) · 하트 4/5 · 822일 · 학습 뒤 일본어 코스 복귀 확인 · 다음 후보 섹션 8 유닛 33</span></p>\n            <p class="chk-li"><span class="mu">12:00 회차: 영어 점프 테스트 5회 완주')
rep('<p class="chk-li"><b>822일</b> 연속 · 보석 <b>448</b>(결제 0) · 하트 <b>5/5</b> · 마감 <b>12-20 19:00</b>(4일 남음 · 상위 10위 준결승)</p>',
    '<p class="chk-li"><b>822일</b> 연속 · 보석 <b>448</b>(결제 0) · 하트 <b>4/5</b> · 마감 <b>12-20 19:00</b>(4일 남음 · 상위 10위 준결승)</p>')

# 6) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 6,468 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 6,783 XP!</span>')
rep('<span class="desc">822일 연속 · 토너먼트 2위 6,468 XP · 1위와 -8,196</span>',
    '<span class="desc">822일 연속 · 토너먼트 2위 6,783 XP · 1위와 -7,891</span>')

# 7) 듀오링고 탭
rep('<span class="chip p"><i></i>하트 5/5</span>', '<span class="chip p"><i></i>하트 4/5</span>')
rep('<div class="head-note">2위 · 6,468 XP 🦉</div>', '<div class="head-note">2위 · 6,783 XP 🦉</div>')
rep('현재 <b>2위 6,468 XP</b>(1위 Margo Bog 14,664와 <b>-8,196</b>, 3위 Lena Filyanova 2,579와 <b>+3,889</b>)',
    '현재 <b>2위 6,783 XP</b>(1위 Margo Bog 14,674와 <b>-7,891</b>, 3위 Lena Filyanova 2,579와 <b>+4,204</b>)')

# 리더보드 표
rep('''            <div class="xp">14,664<small>XP</small></div>''',
    '''            <div class="xp">14,674<small>XP</small></div>''')
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:44%"></i></div>
            </div>
            <div class="xp">6,468<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:46%"></i></div>
            </div>
            <div class="xp">6,783<small>XP</small></div>''')
rep('''          <div class="lb-row">
            <div class="rk">8</div>
            <div class="who">
              <div class="nm">Kei</div>
              <div class="bar"><i style="width:3%"></i></div>
            </div>
            <div class="xp">478<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">9</div>
            <div class="who">
              <div class="nm">Yıldız</div>
              <div class="bar"><i style="width:3%"></i></div>
            </div>
            <div class="xp">474<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">10</div>
            <div class="who">
              <div class="nm">sumaiya mahdia · 준결승 마지노선</div>
              <div class="bar"><i style="width:2%"></i></div>
            </div>
            <div class="xp">223<small>XP</small></div>
          </div>''',
    '''          <div class="lb-row">
            <div class="rk">8</div>
            <div class="who">
              <div class="nm">Yıldız</div>
              <div class="bar"><i style="width:5%"></i></div>
            </div>
            <div class="xp">705<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">9</div>
            <div class="who">
              <div class="nm">Kei</div>
              <div class="bar"><i style="width:3%"></i></div>
            </div>
            <div class="xp">478<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">10</div>
            <div class="who">
              <div class="nm">sumaiya mahdia · 준결승 마지노선</div>
              <div class="bar"><i style="width:2%"></i></div>
            </div>
            <div class="xp">245<small>XP</small></div>
          </div>''')

# 새 회차 기록
new_note = ('        <p class="note">🆕 <b>12-16 15:00 정기 회차</b>(15:01~15:34) — <b>영어 점프 테스트</b>를 <b>보석 0개</b>로 <b>6회</b> 완주했어요'
            '(+300 XP — <code>/lesson/unit/852/test</code>(<b>섹션 8 유닛 27</b>) · <code>/853/test</code>(<b>유닛 28</b>) · <code>/854/test</code>(<b>유닛 29</b>) · '
            '<code>/855/test</code>(<b>유닛 30</b>) · <code>/856/test</code>(<b>유닛 31</b>) · <code>/857/test</code>(<b>유닛 32</b>)). '
            '상점·퀘스트에 무료 2배 XP 부스트는 없었고, 6회 모두 <b>+50 XP · 유닛 잠금 해제</b>로 끝났어요(유닛 29는 무실점). '
            '15:35 리더보드 확인 결과 <b>2위 6,783 XP</b>(12:31 6,468 → <b>+315</b> — 점프 300 + 기타 15) · 1위 <b>Margo Bog минхоша and Lixx</b> 14,674(<b>-7,891</b>, 12:31 이후 +10) · '
            '3위 <b>Lena Filyanova</b> 2,579(<b>+4,204</b>) · 4위 MTD 2,057 · 5위 shizuka 1,640 · 6위 けっけ 1,101 · 7위 조성호 1,043 · 8위 Yıldız 705 · 9위 Kei 478 · 10위 sumaiya mahdia 245 · 11위 Jenny He 241'
            '(마감 12-20 19:00, <b>4일</b>). <b>822일 연속 스트릭</b> · <b>보석 448</b>(결제 0 · 시작 448 그대로) · 하트 <b>4/5</b>(시작 4/5 그대로). '
            '학습 뒤 <code>/courses</code>에서 <b>일본어 코스로 복귀 확인</b>(제목 「… 일본어 과정을 배워보세요」· 사이드바 「문자」· 섹션 8 유닛 199 화면). '
            '다음 후보: <b>섹션 8 유닛 33 점프</b>(<code>/lesson/unit/858/test</code>). 리더보드 <code>downloads/duolingo/2026-12-16/리더보드_1500.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-16 12:00 정기 회차</b>', new_note + '        <p class="note">🆕 <b>12-16 12:00 정기 회차</b>')

rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 6,468 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 6,783 XP</div>')
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 448개 · 토너먼트 2위 6,468 XP · 12-16 12:31 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 448개 · 토너먼트 2위 6,783 XP · 12-16 15:35 기준</p>')

# 8) 셋톡 요약 @꿍이 줄 추가
rep('            <li><b>@꿍이</b> — <b>12-16 12:31 확인 토너먼트 2위 6,468 XP</b>',
    '            <li><b>@꿍이</b> — <b>12-16 15:35 확인 토너먼트 2위 6,783 XP</b>(15:00 회차 영어 점프 테스트 <b>6회</b> 완주 · 섹션 8 유닛 27~32 · +300) · 1위 14,674(<b>-7,891</b>) · 3위 2,579(<b>+4,204</b>) · 보석 <b>448</b> · 하트 <b>4/5</b> · <b>822일</b></li>\n'
    '            <li><b>@꿍이</b> — <b>12-16 12:31 확인 토너먼트 2위 6,468 XP</b>')

# 9) 올빼미 대사
rep("'토너먼트 2위 6,468 XP · 1위와 8,196 차 🦉',", "'토너먼트 2위 6,783 XP · 1위와 7,891 차 🦉',")
rep("'하트 5/5예요 · 컨디션 좋아요!',", "'하트 4/5예요 · 다음은 연습으로 회복!',")
rep("['owl', '822일 연속 스트릭! 토너먼트는 2위 6,468 XP · 3위와 +3,889 · 보석 448 🦉', 42],",
    "['owl', '822일 연속 스트릭! 토너먼트는 2위 6,783 XP · 3위와 +4,204 · 보석 448 🦉', 42],")

# 10) 버전
rep("var STATUS_VER = '20261216_1231';", "var STATUS_VER = '20261216_1535';")

if miss:
    print('MISS:', miss)
else:
    io.open(P, 'w', encoding='utf-8').write(s)
    print('OK, changed:', s != orig)
