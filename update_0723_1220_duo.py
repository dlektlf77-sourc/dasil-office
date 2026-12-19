#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-20 07:00 정기 회차(스페인어 코스 섹션 2 유닛 2~6 무료 점프 테스트 5회 통과 · +250 XP · 07:23 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 22,607 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 22,857 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-20 06:44 확인 <b>토너먼트 2위</b> · 22,607 XP<br>1위 Margo Bog 32,062(<b>-9,455</b>) · 3위 MTD 9,463(<b>+13,144</b>) · 하트 5/5 · 보석 777 · 826일</div>',
    '<div class="m">12-20 07:23 확인 <b>토너먼트 2위</b> · 22,857 XP<br>1위 Margo Bog 32,062(<b>-9,205</b>) · 3위 MTD 9,463(<b>+13,394</b>) · 하트 5/5 · 보석 777 · 826일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 07:23 확인 <b>토너먼트 2위 · 22,857 XP</b>'
            '(22,607 → <b>+250</b> = 07:00 정기 회차 스페인어 코스 무료 점프 테스트 5회 · +50 × 5) · '
            '1위와 <b>-9,205</b> · 3위와 <b>+13,394</b>예요. 1위 Margo Bog 32,062 · 3위 MTD 9,463 · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 11시간</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '스페인어 코스 <b>섹션 2 유닛 2~6</b> 무료 점프 테스트 5회를 통과해 <b>유닛 2~6 잠금 해제</b>예요. '
            '다음 시작점은 <b>스페인어 섹션 2 유닛 7</b> 점프 링크예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 22,607 XP</span>', '<span>토너먼트 2위 · 22,857 XP</span>')

# 4-1) 위버스 줄 속 오늘 정리 듀오링고 수치
rep('듀오링고 <b>2위 추격</b>(22,607 XP · 826일)', '듀오링고 <b>2위 추격</b>(22,857 XP · 826일)')

# 5) 점검 요약 머리
rep('<small>12.20 06:44 · 토너먼트 2위 22,607 XP · 826일 · 하트 5/5</small>',
    '<small>12.20 07:23 · 토너먼트 2위 22,857 XP · 826일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>06:44 확인 · 22,607 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>07:23 확인 · 22,857 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>22,607 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>22,857 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 32,062(<b>-9,455</b>) · 3위 MTD 9,463(<b>+13,144</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 32,062(<b>-9,205</b>) · 3위 MTD 9,463(<b>+13,394</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966</p>')

# 7) 새 회차 줄 삽입 (06:14 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">06:14 정기 회차('
new_lines = (
    '<p class="chk-li"><span class="mu">07:00 정기 회차(07:02~07:19 학습 · 07:23 리더보드 확인): 스페인어 코스 무료 점프 테스트 <b>5회 통과</b>(보석 0 · +50 × 5 = +250 XP) — \n'
    '① <b>섹션 2 유닛 2</b>(<code>/lesson/unit/12/test</code>) → <b>유닛 2 잠금 해제</b> '
    '② <b>유닛 3</b>(<code>/lesson/unit/13/test</code>) → <b>유닛 3 잠금 해제</b> '
    '③ <b>유닛 4</b>(<code>/lesson/unit/14/test</code>) → <b>유닛 4 잠금 해제</b> '
    '④ <b>유닛 5</b>(<code>/lesson/unit/15/test</code>) → <b>유닛 5 잠금 해제</b> '
    '⑤ <b>유닛 6</b>(<code>/lesson/unit/16/test</code>) → <b>유닛 6 잠금 해제</b>. '
    '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b>. '
    '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 07:23 리더보드 확인 · <b>토너먼트 2위 22,857 XP</b>(22,607 → <b>+250</b>) · '
    '1위 Margo Bog 32,062(<b>-9,205</b>, 직전 06:44 이후 점수 변동 없음) · 3위 MTD 9,463(<b>+13,394</b>) · '
    '4위 Lena Filyanova 7,352 · 5위 shizuka 3,966 · 6위 Kei 2,728 · 7위 けっけ 2,080 · 8위 조성호 1,938 · 9위 Yıldız 1,683 · 10위 sumaiya mahdia 905 · '
    '보석 <b>777</b>(0 소모) · <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128 · 마감까지 <b>11시간</b> · 다음은 <b>스페인어 섹션 2 유닛 7</b></span></p>\n'
)
if anchor in s:
    s = s.replace(anchor, new_lines + '            ' + anchor, 1)
else:
    miss.append('06:14 회차 줄 앵커')

# 8) 상세 노트 추가 (06:14 노트 앞)
detail = ('        <p class="note">🆕 <b>12-20 07:00 정기 회차</b>(07:02~07:19 학습 · 07:23 리더보드 확인) — 일요일 오전 7시 정기 회차예요. '
          '지난 06:14 회차에서 스페인어 섹션 1을 마치고 섹션 2가 열렸으므로, 이번에는 <b>섹션 2 유닛 2부터 무료 점프 테스트</b>를 이어서 진행했어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>. '
          '① <b>섹션 2 유닛 2 점프 테스트</b>(<code>/lesson/unit/12/test</code>) → <b>유닛 2 잠금 해제</b> '
          '② <b>유닛 3 점프 테스트</b>(<code>/lesson/unit/13/test</code>) → <b>유닛 3 잠금 해제</b> '
          '③ <b>유닛 4 점프 테스트</b>(<code>/lesson/unit/14/test</code>) → <b>유닛 4 잠금 해제</b> '
          '④ <b>유닛 5 점프 테스트</b>(<code>/lesson/unit/15/test</code>) → <b>유닛 5 잠금 해제</b> '
          '⑤ <b>유닛 6 점프 테스트</b>(<code>/lesson/unit/16/test</code>) → <b>유닛 6 잠금 해제</b>. '
          '문제 유형은 단어 뜻 고르기·번역(단어 배열/직접 입력)·빈칸 채우기였고, 문장 배열은 한국어 직접 입력 모드와 단어 선택으로 풀었어요. '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 45초 이상 대기한 뒤 07:23 리더보드 확인 결과 <b>2위 22,857 XP</b>(22,607 → <b>+250</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 32,062(<b>-9,205</b> · 06:44 32,062에서 변동 없음) · 3위 <b>MTD</b> 9,463(<b>+13,394</b>) · '
          '4위 <b>Lena Filyanova</b> 7,352 · 5위 <b>shizuka</b> 3,966 · 6위 <b>Kei</b> 2,728 · 7위 けっけ 2,080 · 8위 조성호 1,938 · '
          '9위 <b>Yıldız</b> 1,683 · 10위 <b>sumaiya mahdia</b> 905 · 11위 <b>Jenny He</b> 851 · 12위 <b>Sneha Dey</b> 397 · '
          '13위 naorion 282 · 14위 Janice 280 · 15위 cuevas 222 (마감 12-20 19:00 · 리더보드 표시 <b>11시간</b> 남음 · 상위 10위 준결승). '
          '<b>826일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
          '다음 시작점은 <b>스페인어 섹션 2 유닛 7</b> 점프 링크(다음 회차 확인) · 일본어는 섹션 8 유닛 200, 영어는 유닛 180 스토리 노드, 체스는 섹션 7 유닛 48. '
          '리더보드 <code>downloads/duolingo/2026-12-20/리더보드_0700.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-20 06:14 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-20 06:14 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 22,607 XP 🦉</div>', '<div class="head-note">2위 · 22,857 XP 🦉</div>')
rep('현재 <b>2위 22,607 XP</b>(1위 Margo Bog 32,062와 <b>-9,455</b>, 3위 MTD 9,463와 <b>+13,144</b>)',
    '현재 <b>2위 22,857 XP</b>(1위 Margo Bog 32,062와 <b>-9,205</b>, 3위 MTD 9,463와 <b>+13,394</b>)')

# 10) 리더보드 표
rep('''              <div class="bar"><i style="width:71%"></i></div>
            </div>
            <div class="xp">22,607<small>XP</small></div>''', '''              <div class="bar"><i style="width:71%"></i></div>
            </div>
            <div class="xp">22,857<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 22,607 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 22,857 XP!</span>')
rep('<span class="desc">826일 연속 · 토너먼트 2위 22,607 XP · 1위와 -9,455</span>',
    '<span class="desc">826일 연속 · 토너먼트 2위 22,857 XP · 1위와 -9,205</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 22,607 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 22,857 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 22,607 XP · 1위와 9,455 차 🦉'", "'토너먼트 2위 22,857 XP · 1위와 9,205 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-20 06:44 확인</div>', '<div class="cap">연속 스트릭 · 12-20 07:23 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(12시간 남음 · 상위 10위 준결승) · <b>다음은 스페인어 섹션 2</b>(섹션 1 완료 · 섹션 2 잠금 해제 · 유닛 1 점프 링크 확인 필요) · 체스는 섹션 1~7뿐(섹션 8 없음 · 유닛 48까지), 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(11시간 남음 · 상위 10위 준결승) · <b>다음은 스페인어 섹션 2 유닛 7</b> 점프 링크(다음 회차 확인 · 섹션 2 유닛 1~6 잠금 해제) · 체스는 섹션 1~7뿐(섹션 8 없음 · 유닛 48까지), 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 22,607 XP · 826일 · 12-20 06:44 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 22,857 XP · 826일 · 12-20 07:23 기준</p>')

# 17) 셋톡 요약 최신 줄
sektok_new = ('            <li><b>@꿍이</b> — <b>12-20 07:23 확인 토너먼트 2위 22,857 XP</b>(07:00 정기 회차 스페인어 코스 무료 점프 테스트 5회 통과 +250 XP — 섹션 2 유닛 2~6 잠금 해제) · 1위 Margo Bog 32,062(<b>-9,205</b>) · 3위 MTD 9,463(<b>+13,394</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>826일</b> · 다음은 스페인어 섹션 2 유닛 7</li>\n')
old_sektok = '            <li><b>@꿍이</b> — <b>12-20 06:44 확인 토너먼트 2위 22,607 XP</b>'
if old_sektok in s:
    s = s.replace(old_sektok, sektok_new + old_sektok, 1)
else:
    miss.append('셋톡 06:44 줄')

# 18) STATUS_VER
rep("var STATUS_VER = '20261220_0644';", "var STATUS_VER = '20261220_0723';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('22,857:', s.count('22,857'), '| 22,607:', s.count('22,607'))
print('-9,205:', s.count('-9,205'), '| +13,394:', s.count('+13,394'), '| -9,455:', s.count('-9,455'), '| +13,144:', s.count('+13,144'))
print('32,062:', s.count('32,062'))
print('826일:', s.count('826일'))
print('리더보드_0700:', s.count('리더보드_0700'))
print('/lesson/unit/12/test:', s.count('/lesson/unit/12/test'), '| /lesson/unit/16/test:', s.count('/lesson/unit/16/test'))
print('07:23:', s.count('07:23'), '| 06:44:', s.count('06:44'))
