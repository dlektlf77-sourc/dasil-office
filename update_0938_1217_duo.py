#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-17 09:00 듀오링고 정기 회차 (09:38 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 8,059 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 8,224 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-17 06:54 확인 <b>토너먼트 2위</b> · 8,059 XP<br>1위 Margo Bog 17,742(<b>-9,683</b>) · 3위 MTD 3,608(<b>+4,451</b>) · 하트 3/5 · 보석 462 · 823일</div>',
    '<div class="m">12-17 09:38 확인 <b>토너먼트 2위</b> · 8,224 XP<br>1위 Margo Bog 17,742(<b>-9,518</b>) · 3위 MTD 3,608(<b>+4,616</b>) · 하트 4/5 · 보석 462 · 823일</div>')

# 3) 오늘의 핵심
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 09:38 확인 <b>토너먼트 2위 · 8,224 XP</b>'
            '(06:54 8,059 → <b>+165</b> · 09시 회차 영어 점프 <b>유닛 57·58·59 3개 완주</b> +150과 퀘스트·콤보 15) · '
            '1위와 <b>-9,518</b> · 3위와 <b>+4,616</b>예요. 1위 Margo Bog는 17,742로 변동 없고, 3위 MTD도 3,608 그대로예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 3일</b> · '
            '영어 점프는 <b>다음 12시 회차에 섹션 8 유닛 60</b>부터 이어갈게요. '
            '<b>823일 연속</b> · 보석 <b>462</b>(결제 0) · 하트 <b>4/5</b>.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 8,059 XP</span>', '<span>토너먼트 2위 · 8,224 XP</span>')
rep('<span>하트 3/5 · 12-20 마감</span>', '<span>하트 4/5 · 12-20 마감</span>')

# 5) 오늘의 점검 요약 머리
rep('<small>12.17 09:00 · 토너먼트 2위 8,059 XP · 823일 · 하트 3/5</small>',
    '<small>12.17 09:38 · 토너먼트 2위 8,224 XP · 823일 · 하트 4/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>06:54 확인 · 8,059 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>09:38 확인 · 8,224 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>8,059 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>8,224 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 17,742(<b>-9,683</b>) · 3위 MTD 3,608(<b>+4,451</b>) · 4위 Lena Filyanova 3,265 · 5위 shizuka 2,840</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 17,742(<b>-9,518</b>) · 3위 MTD 3,608(<b>+4,616</b>) · 4위 Lena Filyanova 3,265 · 5위 shizuka 2,840</p>')

# 09:00 회차 줄 추가 (06:00 회차 줄 앞)
new_row = ('            <p class="chk-li"><span class="mu">09:00 회차: 영어 점프 테스트 3회 완주(+150 XP — 섹션 8 유닛 57·58·59, 각 +50 · 유닛 57은 1차 시도 영작 1문항 오답 뒤 로딩 정지로 재시작, 2차 전 문항 정답) · '
           '무료 2배 XP 부스트 없음 · 토너먼트 2위 8,224 XP(+165 = 점프 150 + 퀘스트·콤보 15) · '
           '보석 462 그대로(결제 0) · 하트 3/5→4/5 · 823일 · 학습 뒤 일본어 코스 복귀 확인 · 다음 후보 섹션 8 유닛 60</span></p>\n'
           '            <p class="chk-li"><span class="mu">06:00 회차')
rep('            <p class="chk-li"><span class="mu">06:00 회차', new_row)

rep('<p class="chk-li"><b>823일</b> 연속 · 보석 <b>462</b>(결제 0) · 하트 <b>3/5</b> · 마감 <b>12-20 19:00</b>(3일 남음 · 상위 10위 준결승) · <b>09시 회차부터 섹션 8 유닛 57</b> 이어서 진행</p>',
    '<p class="chk-li"><b>823일</b> 연속 · 보석 <b>462</b>(결제 0) · 하트 <b>4/5</b> · 마감 <b>12-20 19:00</b>(3일 남음 · 상위 10위 준결승) · <b>다음 12시 회차는 섹션 8 유닛 60 점프</b> 이어서 진행</p>')

# 7) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 8,059 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 8,224 XP!</span>')
rep('<span class="desc">823일 연속 · 토너먼트 2위 8,059 XP · 1위와 -9,683</span>',
    '<span class="desc">823일 연속 · 토너먼트 2위 8,224 XP · 1위와 -9,518</span>')

# 8) 듀오링고 탭 머리·스트릭·칩
rep('<div class="cap">연속 스트릭 · 12-17 06:54 확인</div>',
    '<div class="cap">연속 스트릭 · 12-17 09:38 확인</div>')
rep('<span class="chip p"><i></i>하트 3/5</span>', '<span class="chip p"><i></i>하트 4/5</span>')

# 9) 토너먼트 카드 설명·표
rep('<div class="head-note">2위 · 8,059 XP 🦉</div>', '<div class="head-note">2위 · 8,224 XP 🦉</div>')
rep('현재 <b>2위 8,059 XP</b>(1위 Margo Bog 17,742와 <b>-9,683</b>, 3위 MTD 3,608와 <b>+4,451</b>)',
    '현재 <b>2위 8,224 XP</b>(1위 Margo Bog 17,742와 <b>-9,518</b>, 3위 MTD 3,608와 <b>+4,616</b>)')

# 표 2위(다율)
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:45%"></i></div>
            </div>
            <div class="xp">8,059<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:46%"></i></div>
            </div>
            <div class="xp">8,224<small>XP</small></div>''')

# 10) 하단 foot
rep('<p class="foot">무료 계정 · 하트 3/5 · 보석 462개 · 토너먼트 2위 8,059 XP · 12-17 06:54 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 462개 · 토너먼트 2위 8,224 XP · 12-17 09:38 기준</p>')

# 11) 카운트다운 카드
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 8,059 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 8,224 XP</div>')

# 12) 올빼미 대사
rep("'토너먼트 2위 8,059 XP · 1위와 9,683 차 🦉'",
    "'토너먼트 2위 8,224 XP · 1위와 9,518 차 🦉'")
rep("'하트 3/5예요 · 점프로 이어가요!'", "'하트 4/5예요 · 점프로 이어가요!'")

# 13) 09:00 회차 상세 노트 (06:00 노트 앞에 삽입)
detail = ('        <p class="note">🆕 <b>12-17 09:00 정기 회차</b>(09:01~09:37) — <b>영어 점프 테스트</b>를 <b>보석 0개</b>로 이어 돌렸어요. '
          '상점·퀘스트에 <b>무료 2배 XP 부스트는 없었고</b>, <b>섹션 8 유닛 57</b>(<code>/lesson/unit/882/test</code>) · '
          '<b>유닛 58</b>(<code>/lesson/unit/883/test</code>) · <b>유닛 59</b>(<code>/lesson/unit/884/test</code>) <b>3개</b>를 완주해 '
          '<b>+150 XP</b>(각 +50 · 유닛 잠금 해제)를 냈어요. '
          '유닛 57은 1차 시도에서 영작 «그들의 행동 뒤에 숨은 동기가 있었나요?»를 «Was there a motive behind their actions?»로 적어 <b>오답</b> 처리된 뒤 '
          '다음 문항 로딩이 <b>「계속하기」 스피너로 멈춘</b> 웹 장애가 있어 페이지를 새로고침했어요(1차 시도는 XP 없음). '
          '다시 시작한 유닛 57은 <b>16문항 모두 정답</b>(failed false · heartsLeft 5)으로 통과했고, 유닛 58(15문항) · 유닛 59(15문항)도 <b>전부 정답</b>으로 통과했어요. '
          '세 테스트 모두 끝의 <b>「계속하기」 로딩 정지</b>가 있었지만 XP는 서버에 정상 반영됐어요(각 시험 뒤 <code>/learn</code>에서 잠금 해제 확인). '
          '이번 회차는 <b>사이트 응답이 느려</b>(페이지 로드 20~40초 · 테스트 시작 전 재로드 1회) 학습이 09:37에 끝났고, 시험 3개(유닛 57·58·59)에서 마무리했어요. '
          '09:38 리더보드 확인 결과 <b>2위 8,224 XP</b>(06:54 8,059 → <b>+165</b> — 점프 150 + 퀘스트·콤보 보너스 15) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 17,742(<b>-9,518</b> · 06:54 이후 변동 없음) · 3위 <b>MTD</b> 3,608(<b>+4,616</b>) · '
          '4위 <b>Lena Filyanova</b> 3,265 · 5위 <b>shizuka</b> 2,840 · 6위 <b>けっけ</b> 1,560 · 7위 조성호 1,361 · 8위 Yıldız 705 · 9위 Kei 532 · 10위 sumaiya mahdia 445 · '
          '11위 Jenny He 241 · 12위 Janice 157 · 13위 Sneha Dey 150 · 14위 naorion 138 · 15위 cuevas 119'
          '(마감 12-20 19:00 · <b>3일</b> 남음 · 상위 10위 준결승). <b>823일 연속 스트릭</b> · <b>보석 462</b>(결제 0 · 시작 462 그대로) · 하트 <b>4/5</b>. '
          '학습 뒤 <code>/courses</code>에서 <b>일본어 코스로 복귀 확인</b>(제목 「… 일본어 과정을 배워보세요」· 사이드바 「문자」). '
          '다음 후보: <b>섹션 8 유닛 60 점프</b>(<code>/lesson/unit/885/test</code>). '
          '리더보드 <code>downloads/duolingo/2026-12-17/리더보드_0900.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-17 06:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-17 06:00 정기 회차</b>')

# 14) 셋톡 듀오링고방 요약
rep('<small>2026-12-17 06:54 기준 · @꿍이 최신</small>', '<small>2026-12-17 09:38 기준 · @꿍이 최신</small>')
new_li = ('            <li><b>@꿍이</b> — <b>12-17 09:38 확인 토너먼트 2위 8,224 XP</b>(09:00 회차 영어 점프 테스트 유닛 57·58·59 <b>3개</b> 완주 · +150) · '
          '1위 17,742(<b>-9,518</b>) · 3위 3,608(<b>+4,616</b>) · 보석 <b>462</b> · 하트 <b>4/5</b> · <b>823일</b> · 다음 12시 회차 유닛 60</li>\n')
rep('            <li><b>@꿍이</b> — <b>12-17 06:54 확인 토너먼트 2위 8,059 XP</b>', new_li + '            <li><b>@꿍이</b> — <b>12-17 06:54 확인 토너먼트 2위 8,059 XP</b>')

# 15) STATUS_VER
rep("var STATUS_VER = '20261217_0900';", "var STATUS_VER = '20261217_0938';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
print('STATUS_VER:', re.search(r"var STATUS_VER = '[^']*'", s).group(0))
print('8,224 count:', s.count('8,224'), '| 8,059 left:', s.count('8,059'))
print('9,518 count:', s.count('9,518'), '| 9,683 left:', s.count('9,683'))
