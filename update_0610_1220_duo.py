#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-20 05:30 정기 회차(스페인어 코스 무료 점프 테스트 5회 통과 · 유닛 2~6 잠금 해제 · +250 XP · 06:10 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 22,107 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 22,357 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-20 05:24 확인 <b>토너먼트 2위</b> · 22,107 XP<br>1위 Margo Bog 32,062(<b>-9,955</b>) · 3위 MTD 9,463(<b>+12,644</b>) · 하트 5/5 · 보석 777 · 826일</div>',
    '<div class="m">12-20 06:10 확인 <b>토너먼트 2위</b> · 22,357 XP<br>1위 Margo Bog 32,062(<b>-9,705</b>) · 3위 MTD 9,463(<b>+12,894</b>) · 하트 5/5 · 보석 777 · 826일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 06:10 확인 <b>토너먼트 2위 · 22,357 XP</b>'
            '(22,107 → <b>+250</b> = 05:30 정기 회차 스페인어 코스 무료 점프 테스트 5회 · +50 × 5) · '
            '1위와 <b>-9,705</b> · 3위와 <b>+12,894</b>예요. 1위 Margo Bog 32,062 · 3위 MTD 9,463 · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 12시간</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '체스 섹션 7(유닛 48까지)이 마지막 섹션이고 영어(유닛 180)도 점프 테스트가 없어 '
            '<b>스페인어 코스</b>로 옮겨 <b>유닛 2~6</b> 점프 테스트 5회를 모두 오답 없이 통과해 <b>유닛 2~6 잠금 해제</b>예요. '
            '다음 시작점은 <b>스페인어 코스 유닛 7</b> 점프 링크예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 22,107 XP</span>', '<span>토너먼트 2위 · 22,357 XP</span>')

# 4-1) 위버스 줄 속 오늘 정리 듀오링고 수치
rep('듀오링고 <b>2위 추격</b>(22,107 XP · 826일)', '듀오링고 <b>2위 추격</b>(22,357 XP · 826일)')

# 5) 점검 요약 머리
rep('<small>12.20 05:24 · 토너먼트 2위 22,107 XP · 826일 · 하트 5/5</small>',
    '<small>12.20 06:10 · 토너먼트 2위 22,357 XP · 826일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>05:24 확인 · 22,107 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>06:10 확인 · 22,357 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>22,107 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>22,357 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 32,062(<b>-9,955</b>) · 3위 MTD 9,463(<b>+12,644</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 32,062(<b>-9,705</b>) · 3위 MTD 9,463(<b>+12,894</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966</p>')

# 7) 새 회차 줄 삽입 (05:05 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">05:05 정기 회차('
new_lines = (
    '<p class="chk-li"><span class="mu">05:30 정기 회차(05:31~06:05 학습 · 06:10 리더보드 확인): 스페인어 코스 무료 점프 테스트 <b>5회 통과</b>(보석 0 · +50 × 5 = +250 XP) — '
    '체스는 섹션 1~7뿐(섹션 8 없음)이고 유닛 48 다음 점프 링크(유닛 49)가 없으며, 영어도 섹션 8 유닛 180 100%로 점프 테스트가 없어 '
    '<b>스페인어 코스</b>(한국어 사용자용)로 옮겨 '
    '① <b>유닛 2</b>(<code>/lesson/unit/2/test</code> · 16문제) → <b>유닛 2 잠금 해제</b> '
    '② <b>유닛 3</b>(<code>/lesson/unit/3/test</code> · 15문제) → <b>유닛 3 잠금 해제</b> '
    '③ <b>유닛 4</b>(<code>/lesson/unit/4/test</code> · 15문제) → <b>유닛 4 잠금 해제</b> '
    '④ <b>유닛 5</b>(<code>/lesson/unit/5/test</code> · 15문제) → <b>유닛 5 잠금 해제</b> '
    '⑤ <b>유닛 6</b>(<code>/lesson/unit/6/test</code> · 16문제) → <b>유닛 6 잠금 해제</b>. '
    '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b> (Super 팝업 없음). '
    '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 06:10 리더보드 확인 · <b>토너먼트 2위 22,357 XP</b>(22,107 → <b>+250</b>) · '
    '1위 Margo Bog 32,062(<b>-9,705</b>, 직전 05:24 이후 점수 변동 없음) · 3위 MTD 9,463(<b>+12,894</b>) · '
    '4위 Lena Filyanova 7,352 · 5위 shizuka 3,966 · 6위 Kei 2,728 · 7위 けっけ 2,080 · 8위 조성호 1,938 · 9위 Yıldız 1,683 · 10위 sumaiya mahdia 905 · '
    '보석 <b>777</b>(0 소모) · <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128 · 마감까지 <b>12시간</b> · 다음은 <b>스페인어 섹션 1 유닛 7</b> 점프 링크(다음 회차 재확인)</span></p>\n'
)
if anchor in s:
    s = s.replace(anchor, new_lines + '            ' + anchor, 1)
else:
    miss.append('05:05 회차 줄 앵커')

# 8) 상세 노트 추가 (05:05 노트 앞)
detail = ('        <p class="note">🆕 <b>12-20 05:30 정기 회차</b>(05:31~06:05 학습 · 06:10 리더보드 확인) — 일요일 새벽 5시 30분 정기 회차예요. '
          '먼저 체스·영어 코스의 점프 테스트 여부를 확인했어요: 체스 <code>/sections</code>는 <b>섹션 1~7뿐(섹션 8 없음)</b>이고 '
          '유닛 48 다음에 「유닛 49(으)로 건너뜁니다」 링크가 없으며, 영어는 <b>섹션 8 유닛 180 100%</b>로 「건너뜁니다」 링크가 없어요. '
          '이에 <b>스페인어 코스</b>(한국어 사용자용)를 새로 시작해 무료 점프 테스트 <b>5회를 모두 오답 없이 통과</b>해 '
          '22,107 → <b>22,357 XP</b>(<b>+250</b> · 점프 5×50)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>, Super 팝업도 뜨지 않았어요. '
          '① <b>유닛 2 점프 테스트</b>(<code>/lesson/unit/2/test</code> · 16문제) → <b>유닛 2 잠금 해제</b> '
          '② <b>유닛 3</b>(<code>/lesson/unit/3/test</code> · 15문제) → <b>유닛 3 잠금 해제</b> '
          '③ <b>유닛 4</b>(<code>/lesson/unit/4/test</code> · 15문제) → <b>유닛 4 잠금 해제</b> '
          '④ <b>유닛 5</b>(<code>/lesson/unit/5/test</code> · 15문제) → <b>유닛 5 잠금 해제</b> '
          '⑤ <b>유닛 6</b>(<code>/lesson/unit/6/test</code> · 16문제) → <b>유닛 6 잠금 해제</b>. '
          '문제 유형은 단어 뜻 고르기(assist)·번역(단어 배열/직접 입력)·빈칸 채우기(tapComplete·gapFill)·그림 보고 스페인어 쓰기(name)였고, '
          '정답은 레슨 페이지 세션의 <code>challenges</code> 데이터에서 읽어 확인했어요(전부 정답 · 오답 0 · 하트 손실 0). '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 45초 이상 대기한 뒤 06:10 리더보드 확인 결과 <b>2위 22,357 XP</b>(22,107 → <b>+250</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 32,062(<b>-9,705</b> · 05:24 32,062에서 변동 없음) · 3위 <b>MTD</b> 9,463(<b>+12,894</b>) · '
          '4위 <b>Lena Filyanova</b> 7,352 · 5위 <b>shizuka</b> 3,966 · 6위 <b>Kei</b> 2,728 · 7위 けっけ 2,080 · 8위 조성호 1,938 · '
          '9위 <b>Yıldız</b> 1,683 · 10위 <b>sumaiya mahdia</b> 905 · 11위 <b>Jenny He</b> 851 · 12위 <b>Sneha Dey</b> 397 · '
          '13위 naorion 282 · 14위 Janice 280 · 15위 cuevas 222 (마감 12-20 19:00 · 리더보드 표시 <b>12시간</b> 남음 · 상위 10위 준결승). '
          '<b>826일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
          '다음 시작점은 <b>스페인어 코스(섹션 1) 유닛 7</b> 점프 링크(다음 회차 재확인) · 일본어는 섹션 8 유닛 200, 영어는 유닛 180 스토리 노드, 체스는 섹션 7 유닛 48. '
          '리더보드 <code>downloads/duolingo/2026-12-20/리더보드_0530.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-20 05:05 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-20 05:05 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 22,107 XP 🦉</div>', '<div class="head-note">2위 · 22,357 XP 🦉</div>')
rep('현재 <b>2위 22,107 XP</b>(1위 Margo Bog 32,062와 <b>-9,955</b>, 3위 MTD 9,463와 <b>+12,644</b>)',
    '현재 <b>2위 22,357 XP</b>(1위 Margo Bog 32,062와 <b>-9,705</b>, 3위 MTD 9,463와 <b>+12,894</b>)')

# 10) 리더보드 표
rep('''              <div class="bar"><i style="width:69%"></i></div>
            </div>
            <div class="xp">22,107<small>XP</small></div>''', '''              <div class="bar"><i style="width:70%"></i></div>
            </div>
            <div class="xp">22,357<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 22,107 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 22,357 XP!</span>')
rep('<span class="desc">826일 연속 · 토너먼트 2위 22,107 XP · 1위와 -9,955</span>',
    '<span class="desc">826일 연속 · 토너먼트 2위 22,357 XP · 1위와 -9,705</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 22,107 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 22,357 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 22,107 XP · 1위와 9,955 차 🦉'", "'토너먼트 2위 22,357 XP · 1위와 9,705 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-20 05:24 확인</div>', '<div class="cap">연속 스트릭 · 12-20 06:10 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(13시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 7 유닛 49</b> 점프 링크(현재 코스 맵에 미표시 · 유닛 48 단원 복습 잠김 · 다음 회차 재확인, 유닛 43~48 잠금 해제) · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(12시간 남음 · 상위 10위 준결승) · <b>다음은 스페인어 코스(섹션 1) 유닛 7</b> 점프 링크(다음 회차 재확인 · 스페인어 유닛 2~6 잠금 해제) · 체스는 섹션 1~7뿐(섹션 8 없음 · 유닛 48까지), 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 22,107 XP · 826일 · 12-20 05:24 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 22,357 XP · 826일 · 12-20 06:10 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-20 05:24 확인 토너먼트 2위 22,107 XP</b>(04:30 회차 체스 점프 4회 유닛 43~46 +200 누락분 + 05:05 정기 회차 체스 무료 점프 2회 유닛 47~48 +100 — 섹션 7 유닛 43~48 잠금 해제) · 1위 Margo Bog 32,062(<b>-9,955</b>) · 3위 MTD 9,463(<b>+12,644</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>826일</b> · 다음은 체스 섹션 7 유닛 49 점프 링크(현재 미표시)</li>',
    '<li><b>@꿍이</b> — <b>12-20 06:10 확인 토너먼트 2위 22,357 XP</b>(05:30 정기 회차 스페인어 코스 무료 점프 테스트 5회 통과 +250 XP — 유닛 2~6 잠금 해제) · 1위 Margo Bog 32,062(<b>-9,705</b>) · 3위 MTD 9,463(<b>+12,894</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>826일</b> · 다음은 스페인어 섹션 1 유닛 7 점프 링크</li>')

# 18) STATUS_VER
rep("var STATUS_VER = '20261220_0524';", "var STATUS_VER = '20261220_0610';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('22,357:', s.count('22,357'), '| 22,107:', s.count('22,107'))
print('-9,705:', s.count('-9,705'), '| +12,894:', s.count('+12,894'), '| -9,955:', s.count('-9,955'), '| +12,644:', s.count('+12,644'))
print('32,062:', s.count('32,062'))
print('826일:', s.count('826일'))
print('리더보드_0530:', s.count('리더보드_0530'))
print('/lesson/unit/2/test:', s.count('/lesson/unit/2/test'), '| /lesson/unit/6/test:', s.count('/lesson/unit/6/test'))
print('width:70%:', s.count('width:70%'))
print('06:10:', s.count('06:10'), '| 05:24:', s.count('05:24'))
