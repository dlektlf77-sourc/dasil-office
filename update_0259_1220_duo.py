#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-20 02:30 정기 회차(체스 섹션 7 유닛 23~27 무료 점프 테스트 5회 통과 · 02:59 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 20,797 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 21,047 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-20 02:21 확인 <b>토너먼트 2위</b> · 20,797 XP<br>1위 Margo Bog 29,798(<b>-9,001</b>) · 3위 MTD 9,463(<b>+11,334</b>) · 하트 5/5 · 보석 777 · 826일</div>',
    '<div class="m">12-20 02:59 확인 <b>토너먼트 2위</b> · 21,047 XP<br>1위 Margo Bog 29,798(<b>-8,751</b>) · 3위 MTD 9,463(<b>+11,584</b>) · 하트 5/5 · 보석 777 · 826일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 02:59 확인 <b>토너먼트 2위 · 21,047 XP</b>'
            '(20,797 → <b>+250</b> = 02:30 정기 회차 체스 무료 점프 테스트 5회 통과 × 50) · '
            '1위와 <b>-8,751</b> · 3위와 <b>+11,584</b>예요. 1위 Margo Bog 29,798 · 3위 MTD 9,463 · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 16시간</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '02:30 정기 회차는 체스 <b>섹션 7 유닛 23 「통과한 폰 잡기」</b>(<code>/lesson/unit/176/test</code>) · '
            '<b>유닛 24 「배터리 메이트」</b>(<code>/lesson/unit/177/test</code>) · '
            '<b>유닛 25 「머티리얼을 획득하기 위한 디플렉션 II」</b>(<code>/lesson/unit/178/test</code>) · '
            '<b>유닛 26 「메이트를 위한 희생 II」</b>(<code>/lesson/unit/179/test</code>) · '
            '<b>유닛 27 「2수 안에 메이트하지 못하게 II」</b>(<code>/lesson/unit/180/test</code>) 무료 점프 테스트 <b>5회를 모두 오답 없이 통과</b>해 '
            '<b>유닛 23~27 잠금 해제</b>예요. '
            '다음은 <b>체스 섹션 7 유닛 28 「메이트를 위한 디플렉션」</b> 점프 링크(코스 맵에 「유닛 28(으)로 건너뜁니다」 링크 있음, <code>/lesson/unit/181/test</code>), '
            '영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 20,797 XP</span>', '<span>토너먼트 2위 · 21,047 XP</span>')

# 4-1) 위버스 줄 속 오늘 정리 듀오링고 수치
rep('듀오링고 <b>2위 추격</b>(20,797 XP · 826일)', '듀오링고 <b>2위 추격</b>(21,047 XP · 826일)')

# 5) 점검 요약 머리
rep('<small>12.20 02:21 · 토너먼트 2위 20,797 XP · 826일 · 하트 5/5</small>',
    '<small>12.20 02:59 · 토너먼트 2위 21,047 XP · 826일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>02:21 확인 · 20,797 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>02:59 확인 · 21,047 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>20,797 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>21,047 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,798(<b>-9,001</b>) · 3위 MTD 9,463(<b>+11,334</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,798(<b>-8,751</b>) · 3위 MTD 9,463(<b>+11,584</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966</p>')

# 7) 새 회차 줄 삽입 (02:02 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">02:02 정기 회차('
new_line = ('<p class="chk-li"><span class="mu">02:30 정기 회차(02:32~02:57 학습 · 02:59 리더보드 확인): 체스 무료 점프 테스트 <b>5회 통과</b>(보석 0 · +50 × 5 = +250 XP) — '
            '① <b>유닛 23 「통과한 폰 잡기」</b>(<code>/lesson/unit/176/test</code> · 8퍼즐) → <b>유닛 23 잠금 해제</b> '
            '② <b>유닛 24 「배터리 메이트」</b>(<code>/lesson/unit/177/test</code> · 8퍼즐) → <b>유닛 24 잠금 해제</b> '
            '③ <b>유닛 25 「머티리얼을 획득하기 위한 디플렉션 II」</b>(<code>/lesson/unit/178/test</code> · 8퍼즐) → <b>유닛 25 잠금 해제</b> '
            '④ <b>유닛 26 「메이트를 위한 희생 II」</b>(<code>/lesson/unit/179/test</code> · 8퍼즐) → <b>유닛 26 잠금 해제</b> '
            '⑤ <b>유닛 27 「2수 안에 메이트하지 못하게 II」</b>(<code>/lesson/unit/180/test</code> · 8퍼즐) → <b>유닛 27 잠금 해제</b>. '
            '⑤에서는 잠금 해제 뒤 광고(Super 홍보) 팝업을 닫고 「아니요, 괜찮아요」로 거절. '
            '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
            '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 02:59 리더보드 확인 · <b>토너먼트 2위 21,047 XP</b>(20,797 → <b>+250</b>) · '
            '1위 Margo Bog 29,798(<b>-8,751</b>) · 3위 MTD 9,463(<b>+11,584</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966 · '
            '6위 Kei 2,728 · 7위 けっけ 2,080 · 8위 조성호 1,938 · 9위 Yıldız 1,683 · 10위 sumaiya mahdia 855 · '
            '보석 <b>777</b>(0 소모) · <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128 · 다음은 <b>체스 섹션 7 유닛 28</b> 점프 링크</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + '            ' + anchor, 1)
else:
    miss.append('02:02 회차 줄 앵커')

# 8) 상세 노트 추가 (02:02 노트 앞)
detail = ('        <p class="note">🆕 <b>12-20 02:30 정기 회차</b>(02:32~02:57 학습 · 02:59 리더보드 확인) — 일요일 새벽 02시 30분 정기 회차예요. '
          '체스 섹션 7 무료 점프 테스트 <b>5회를 모두 오답 없이 통과</b>해 20,797 → <b>21,047 XP</b>(<b>+250</b> · 점프 5×50=+250)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
          '① <b>유닛 23 「통과한 폰 잡기」 점프 테스트</b>(<code>/lesson/unit/176/test</code> · 8퍼즐) → <b>유닛 23 잠금 해제</b> — '
          '1. a6h6 (…g7h6) e7h7 · 2. c1h6 (…g7h6) d7h7 · 3. g6h6 (…g7h6) e7h7 · 4. f7d7 · 5. d7f7 · 6. f7c7 · 7. b7d7 · '
          '8. e7f7 (…f8g8) f7g7 (…g8h8) g7h7. '
          '② <b>유닛 24 「배터리 메이트」 점프 테스트</b>(<code>/lesson/unit/177/test</code> · 8퍼즐) → <b>유닛 24 잠금 해제</b> — '
          '1. c6e5 (…g6f5) e5d3 · 2. a4c3 (…a3a2) c3a2 · 3. c6e5 (…f7e6) e5f3 · 4. a8b6 (…b4b3) b6c4 (…b3b2) c4b2 · '
          '5. h2f3 (…h4g4) f3e1 (…c3c2) e1c2 · 6. g7e6 (…g5g4) e6d4 (…c3c2) d4c2 · 7. e7f5 (…h4h3) f5e3 (…a3a2) e3c2 (…a2a1q) c2a1 · '
          '8. h2f3 (…h4g3) f3e1 (…a3a2) e1c2 (…a2a1q) c2a1. '
          '③ <b>유닛 25 「머티리얼을 획득하기 위한 디플렉션 II」 점프 테스트</b>(<code>/lesson/unit/178/test</code> · 8퍼즐) → <b>유닛 25 잠금 해제</b> — '
          '1. h4h6 · 2. h4h6 · 3. d8f8 · 4. e8g6 (…h7g8) g6g7 · 5. e6g6 (…h7g8) g6g7 · 6. e8g6 (…h7g8) g6g7 · '
          '7. e6e8 (…h8h7) e8g6 (…h7g8) g6g7 · 8. d1g4 (…g5f6) g4g6 (…f6e7) g6e6. '
          '④ <b>유닛 26 「메이트를 위한 희생 II」 점프 테스트</b>(<code>/lesson/unit/179/test</code> · 8퍼즐) → <b>유닛 26 잠금 해제</b> — '
          '1. h1b7 (…c8b7) d1d8 · 2. g3g4 (…f5g4) g5e6 · 3. d5f6 (…f7f6) g4d7 · 4. d1d8 (…c8d8) e6c6 · '
          '5. e4g6 (…f7g6) b6c7 · 6. e4f6 (…f7f6) e1e8 · 7. c3g7 (…g6g7) d5d6 · 8. e3h6 (…g8h6) h4e7. '
          '⑤ <b>유닛 27 「2수 안에 메이트하지 못하게 II」 점프 테스트</b>(<code>/lesson/unit/180/test</code> · 8퍼즐) → <b>유닛 27 잠금 해제</b> — '
          '1. h4g6 (…h7g6) e7h4 · 2. e4f6 (…g7f6) d3h7 · 3. f4g6 (…h7g6) d4h4 · 4. h5f6 (…g7f6) h3h7 · '
          '5. e4f6 (…g7f6) h5h7 · 6. e4f6 (…g7f6) c2h7 · 7. e5g6 (…h7g6) a1g7 · 8. e5g6 (…h7g6) g7h7. '
          '유닛 26 잠금 해제 뒤 광고(Super 홍보) 팝업을 X로 닫고 「아니요, 괜찮아요」로 거절. '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 45초 이상 대기한 뒤 02:59 리더보드 확인 결과 <b>2위 21,047 XP</b>(20,797 → <b>+250</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 29,798(<b>-8,751</b>) · 3위 <b>MTD</b> 9,463(<b>+11,584</b>) · 4위 <b>Lena Filyanova</b> 7,352 · '
          '5위 <b>shizuka</b> 3,966 · 6위 <b>Kei</b> 2,728 · 7위 けっけ 2,080 · 8위 조성호 1,938 · 9위 <b>Yıldız</b> 1,683 · '
          '10위 <b>sumaiya mahdia</b> 855 · 11위 <b>Jenny He</b> 851 · 12위 <b>Sneha Dey</b> 347 · 13위 naorion 282 · 14위 Janice 280 · 15위 cuevas 222 '
          '(마감 12-20 19:00 · 리더보드 표시 <b>16시간</b> 남음 · 상위 10위 준결승). '
          '<b>826일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · '
          '오늘의 퀘스트 2종 완료(50 XP 50/50 · 레슨 5개 90% 이상 5/5 · 콤보 보너스 5/15). '
          '다음 시작점은 <b>체스 섹션 7 유닛 28 「메이트를 위한 디플렉션」</b> 점프 링크(코스 맵에 「유닛 28(으)로 건너뜁니다」 링크 확인 · <code>/lesson/unit/181/test</code>) · '
          '영어는 <b>유닛 180 스토리</b> 노드. 리더보드 <code>downloads/duolingo/2026-12-20/리더보드_0230.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-20 02:02 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-20 02:02 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 20,797 XP 🦉</div>', '<div class="head-note">2위 · 21,047 XP 🦉</div>')
rep('현재 <b>2위 20,797 XP</b>(1위 Margo Bog 29,798와 <b>-9,001</b>, 3위 MTD 9,463와 <b>+11,334</b>)',
    '현재 <b>2위 21,047 XP</b>(1위 Margo Bog 29,798와 <b>-8,751</b>, 3위 MTD 9,463와 <b>+11,584</b>)')

# 10) 리더보드 표
rep('''              <div class="bar"><i style="width:70%"></i></div>
            </div>
            <div class="xp">20,797<small>XP</small></div>''', '''              <div class="bar"><i style="width:71%"></i></div>
            </div>
            <div class="xp">21,047<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 20,797 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 21,047 XP!</span>')
rep('<span class="desc">826일 연속 · 토너먼트 2위 20,797 XP · 1위와 -9,001</span>',
    '<span class="desc">826일 연속 · 토너먼트 2위 21,047 XP · 1위와 -8,751</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 20,797 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 21,047 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 20,797 XP · 1위와 9,001 차 🦉'", "'토너먼트 2위 21,047 XP · 1위와 8,751 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-20 02:21 확인</div>', '<div class="cap">연속 스트릭 · 12-20 02:59 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(16시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 7 유닛 23</b> 점프 링크(코스 맵에 「유닛 23(으)로 건너뜁니다」 링크 · 예상 경로 <code>/lesson/unit/176/test</code>, 유닛 18~22 잠금 해제) · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(16시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 7 유닛 28</b> 점프 링크(코스 맵에 「유닛 28(으)로 건너뜁니다」 링크 · <code>/lesson/unit/181/test</code>, 유닛 23~27 잠금 해제) · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 20,797 XP · 826일 · 12-20 02:21 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 21,047 XP · 826일 · 12-20 02:59 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-20 02:21 확인 토너먼트 2위 20,797 XP</b>(02:02 정기 회차 체스 무료 점프 테스트 5회 통과 +250 XP — 섹션 7 유닛 18~22 잠금 해제) · 1위 Margo Bog 29,798(<b>-9,001</b>) · 3위 MTD 9,463(<b>+11,334</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>826일</b> · 다음은 체스 섹션 7 유닛 23 점프 링크</li>',
    '<li><b>@꿍이</b> — <b>12-20 02:59 확인 토너먼트 2위 21,047 XP</b>(02:30 정기 회차 체스 무료 점프 테스트 5회 통과 +250 XP — 섹션 7 유닛 23~27 잠금 해제) · 1위 Margo Bog 29,798(<b>-8,751</b>) · 3위 MTD 9,463(<b>+11,584</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>826일</b> · 다음은 체스 섹션 7 유닛 28 점프 링크</li>')

# 18) STATUS_VER
rep("var STATUS_VER = '20261220_0221';", "var STATUS_VER = '20261220_0259';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('21,047:', s.count('21,047'), '| 20,797:', s.count('20,797'))
print('-8,751:', s.count('-8,751'), '| +11,584:', s.count('+11,584'), '| -9,001:', s.count('-9,001'))
print('826일:', s.count('826일'))
print('리더보드_0230:', s.count('리더보드_0230'))
print('/lesson/unit/181/test:', s.count('/lesson/unit/181/test'))
print('width:71%:', s.count('width:71%'))
