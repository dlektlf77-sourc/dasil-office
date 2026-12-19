#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-20 00:56 정기 회차(체스 섹션 7 유닛 8~12 무료 점프 테스트 5회 통과 · 01:26 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 20,037 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 20,287 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-20 00:51 확인 <b>토너먼트 2위</b> · 20,037 XP<br>1위 Margo Bog 29,798(<b>-9,761</b>) · 3위 MTD 9,463(<b>+10,574</b>) · 하트 5/5 · 보석 777 · 826일</div>',
    '<div class="m">12-20 01:26 확인 <b>토너먼트 2위</b> · 20,287 XP<br>1위 Margo Bog 29,798(<b>-9,511</b>) · 3위 MTD 9,463(<b>+10,824</b>) · 하트 5/5 · 보석 777 · 826일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 01:26 확인 <b>토너먼트 2위 · 20,287 XP</b>'
            '(20,037 → <b>+250</b> = 00:56 정기 회차 체스 무료 점프 테스트 5회 통과 +50 × 5) · '
            '1위와 <b>-9,511</b> · 3위와 <b>+10,824</b>예요. 1위 Margo Bog 29,798 · 3위 MTD 9,463 · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 17시간</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '00:56 정기 회차는 체스 <b>섹션 7 유닛 8 「\'체크하다\'인가요, 아니면 \'메이트하다\'인가요?」</b>(<code>/lesson/unit/161/test</code>) · '
            '<b>유닛 9 「\'메이트하다\'를 위한 유인」</b>(<code>/lesson/unit/162/test</code>) · '
            '<b>유닛 10 「배터리」</b>(<code>/lesson/unit/163/test</code>) · '
            '<b>유닛 11 「모피 메이트」</b>(<code>/lesson/unit/164/test</code>) · '
            '<b>유닛 12 「이중 공격」</b>(<code>/lesson/unit/165/test</code>) 무료 점프 테스트 <b>5회를 모두 오답 없이 통과</b>해 '
            '<b>유닛 8~12 잠금 해제</b>예요. '
            '다음은 <b>체스 섹션 7 유닛 13 「드러난 체크로 메이트하다」</b> 점프 링크(코스 맵에 「유닛 13(으)로 건너뜁니다」 링크 있음, 예상 경로 <code>/lesson/unit/166/test</code>), '
            '영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 20,037 XP</span>', '<span>토너먼트 2위 · 20,287 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.20 00:51 · 토너먼트 2위 20,037 XP · 826일 · 하트 5/5</small>',
    '<small>12.20 01:26 · 토너먼트 2위 20,287 XP · 826일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>00:51 확인 · 20,037 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>01:26 확인 · 20,287 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>20,037 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>20,287 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,798(<b>-9,761</b>) · 3위 MTD 9,463(<b>+10,574</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,798(<b>-9,511</b>) · 3위 MTD 9,463(<b>+10,824</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966</p>')

# 7) 새 회차 줄 삽입 (00:21 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">00:21 정기 회차('
new_line = ('<p class="chk-li"><span class="mu">00:56 정기 회차(00:56~01:26 학습 · 01:26 리더보드 확인): 체스 무료 점프 테스트 <b>5회 통과</b>(보석 0 · +50 × 5 = +250 XP) — '
            '① <b>유닛 8 「\'체크하다\'인가요, 아니면 \'메이트하다\'인가요?」</b>(<code>/lesson/unit/161/test</code> · 8퍼즐) → <b>유닛 8 잠금 해제</b> '
            '② <b>유닛 9 「\'메이트하다\'를 위한 유인」</b>(<code>/lesson/unit/162/test</code> · 8퍼즐) → <b>유닛 9 잠금 해제</b> '
            '③ <b>유닛 10 「배터리」</b>(<code>/lesson/unit/163/test</code> · 8퍼즐 · 다수 수 조합) → <b>유닛 10 잠금 해제</b> '
            '④ <b>유닛 11 「모피 메이트」</b>(<code>/lesson/unit/164/test</code> · 8퍼즐) → <b>유닛 11 잠금 해제</b> '
            '⑤ <b>유닛 12 「이중 공격」</b>(<code>/lesson/unit/165/test</code> · 8퍼즐) → <b>유닛 12 잠금 해제</b>. '
            '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
            '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 01:26 리더보드 확인 · <b>토너먼트 2위 20,287 XP</b>(20,037 → <b>+250</b>) · '
            '1위 Margo Bog 29,798(<b>-9,511</b>) · 3위 MTD 9,463(<b>+10,824</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966 · '
            '6위 Kei 2,728 · 7위 けっけ 2,080 · 8위 조성호 1,938 · 9위 Yıldız 1,683 · 10위 sumaiya mahdia 855 · '
            '보석 <b>777</b>(0 소모) · <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128 · 오늘의 퀘스트 2종 완료(50/50 · 5/5) · '
            '다음은 <b>체스 섹션 7 유닛 13</b> 점프 링크</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + '            ' + anchor, 1)
else:
    miss.append('00:21 회차 줄 앵커')

# 8) 상세 노트 추가 (00:21 노트 앞)
detail = ('        <p class="note">🆕 <b>12-20 00:56 정기 회차</b>(00:56~01:26 학습 · 01:26 리더보드 확인) — 일요일 새벽 00시 56분 정기 회차예요. '
          '체스 섹션 7 무료 점프 테스트 <b>5회를 모두 오답 없이 통과</b>해 20,037 → <b>20,287 XP</b>(<b>+250</b>)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
          '① <b>유닛 8 「\'체크하다\'인가요, 아니면 \'메이트하다\'인가요?」 점프 테스트</b>(<code>/lesson/unit/161/test</code> · 8퍼즐 · 한 수 퍼즐) → <b>유닛 8 잠금 해제</b> — '
          '1. g2g3 (…b8a7) · 2. g2g3 (…b7c6) · 3. g2g3 (…c8d8) · 4. b5f1 (…h3h4) · 5. e2f1 (…h3h4) · 6. f1g1 (…g5f6) · 7. g2g3 (…c5f8) · 8. e3g3 (…g4c8). '
          '② <b>유닛 9 「\'메이트하다\'를 위한 유인」 점프 테스트</b>(<code>/lesson/unit/162/test</code> · 8퍼즐 · 한 수 퍼즐) → <b>유닛 9 잠금 해제</b> — '
          '1. a4e8 · 2. g4g5 · 3. f2f4 · 4. h5h4 · 5. h3h4 · 6. h3h4 · 7. e4g5 · 8. g2g4. '
          '③ <b>유닛 10 「배터리」 점프 테스트</b>(<code>/lesson/unit/163/test</code> · 8퍼즐 · 다수 수 조합) → <b>유닛 10 잠금 해제</b> — '
          '1. h1h8 g8h8 a8f8 · 2. g5g6 f7g6 h8h5 · 3. h2h4 g5f4 e6g4 · 4. d5f7 g8h8 h3h7 h8h7 f7h5 · 5. b5c6 b7c6 b2b6 c6d5 b6d6 · '
          '6. h3h7 g7h7 e6g6 h7h8 g6h6 · 7. c8f8 g8f8 c3c8 f8e7 f3f6 e7d7 f6d8 · 8. h3h8 g8h8 b8f8 h8h7 f3g5 h7g6 f8f7 g6h6 f7h5. '
          '④ <b>유닛 11 「모피 메이트」 점프 테스트</b>(<code>/lesson/unit/164/test</code> · 8퍼즐) → <b>유닛 11 잠금 해제</b> — '
          '1. g7g8 h8h7 g2g7 e5g7 g1g7 · 2. d5d6 d8d6 d3d6 · 3. e4d4 d8b6 d4d6 · 4. b1d1 d4b6 d2d8 · 5. e2d3 e4e7 d3f5 · '
          '6. c2e4 a8c8 e4d5 · 7. d3e4 c6b6 e4b7 · 8. d1h5 g7g6 h5h7. '
          '⑤ <b>유닛 12 「이중 공격」 점프 테스트</b>(<code>/lesson/unit/165/test</code> · 8퍼즐) → <b>유닛 12 잠금 해제</b> — '
          '1. c3f6 f8f6 b2f6 · 2. b4c3 g1d4 c3d4 · 3. e4h7 g8f8 c3g7 · 4. e5c7 d8c8 b5a6 · 5. f7f8 h8f8 f1f8 d8d7 b3e6 · '
          '6. g2h3 g5g4 h3g4 f7f5 g4f5 · 7. h6g7 h8g8 f3d5 e8e6 d5e6 · 8. d1g1 g8h8 d2c3 c6e5 c3e5 h4f6 e5f6. '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 45초 이상 대기한 뒤 01:26 리더보드 확인 결과 <b>2위 20,287 XP</b>(20,037 → <b>+250</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 29,798(<b>-9,511</b>) · 3위 <b>MTD</b> 9,463(<b>+10,824</b>) · 4위 <b>Lena Filyanova</b> 7,352 · 5위 <b>shizuka</b> 3,966 · '
          '6위 <b>Kei</b> 2,728 · 7위 けっけ 2,080 · 8위 조성호 1,938 · 9위 <b>Yıldız</b> 1,683 · 10위 <b>sumaiya mahdia</b> 855 · 11위 <b>Jenny He</b> 851 · '
          '12위 <b>Sneha Dey</b> 347 · 13위 naorion 282 · 14위 Janice 280 · 15위 cuevas 222 (마감 12-20 19:00 · <b>17시간</b> 남음 · 상위 10위 준결승). '
          '<b>826일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 오늘의 퀘스트 2종 완료(50 XP 50/50 · 레슨 5개 90% 이상 5/5 · 콤보 보너스 0/15). '
          '다음 시작점은 <b>체스 섹션 7 유닛 13</b> 「드러난 체크로 메이트하다」 점프 링크(코스 맵에 \"유닛 13(으)로 건너뜁니다\" 링크 확인 · 예상 경로 <code>/lesson/unit/166/test</code>, 별도 클릭 확인은 생략) · '
          '영어는 <b>유닛 180 스토리</b> 노드. 리더보드 <code>downloads/duolingo/2026-12-20/리더보드_0056.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-20 00:21 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-20 00:21 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 20,037 XP 🦉</div>', '<div class="head-note">2위 · 20,287 XP 🦉</div>')
rep('현재 <b>2위 20,037 XP</b>(1위 Margo Bog 29,798와 <b>-9,761</b>, 3위 MTD 9,463와 <b>+10,574</b>)',
    '현재 <b>2위 20,287 XP</b>(1위 Margo Bog 29,798와 <b>-9,511</b>, 3위 MTD 9,463와 <b>+10,824</b>)')

# 10) 리더보드 표
rep('''              <div class="bar"><i style="width:67%"></i></div>
            </div>
            <div class="xp">20,037<small>XP</small></div>''', '''              <div class="bar"><i style="width:68%"></i></div>
            </div>
            <div class="xp">20,287<small>XP</small></div>''')
rep('''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:24%"></i></div>
            </div>
            <div class="xp">7,096<small>XP</small></div>''', '''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:25%"></i></div>
            </div>
            <div class="xp">7,352<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 20,037 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 20,287 XP!</span>')
rep('<span class="desc">826일 연속 · 토너먼트 2위 20,037 XP · 1위와 -9,761</span>',
    '<span class="desc">826일 연속 · 토너먼트 2위 20,287 XP · 1위와 -9,511</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 20,037 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 20,287 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 20,037 XP · 1위와 9,761 차 🦉'", "'토너먼트 2위 20,287 XP · 1위와 9,511 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-20 00:51 확인</div>', '<div class="cap">연속 스트릭 · 12-20 01:26 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(18시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 7 유닛 8</b> 점프 링크(코스 맵에 「유닛 8(으)로 건너뜁니다」 링크 · 예상 경로 <code>/lesson/unit/161/test</code>, 유닛 3~7 잠금 해제) · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(17시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 7 유닛 13</b> 점프 링크(코스 맵에 「유닛 13(으)로 건너뜁니다」 링크 · 예상 경로 <code>/lesson/unit/166/test</code>, 유닛 8~12 잠금 해제) · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 20,037 XP · 826일 · 12-20 00:51 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 20,287 XP · 826일 · 12-20 01:26 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-20 00:51 확인 토너먼트 2위 20,037 XP</b>(00:21 정기 회차 체스 무료 점프 테스트 5회 통과 +300 XP — 섹션 7 유닛 3~7 잠금 해제 · 유닛 7은 퀘스트 2배 부스트 +100) · 1위 Margo Bog 29,798(<b>-9,761</b>) · 3위 MTD 9,463(<b>+10,574</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>826일</b> · 다음은 체스 섹션 7 유닛 8 점프 링크</li>',
    '<li><b>@꿍이</b> — <b>12-20 01:26 확인 토너먼트 2위 20,287 XP</b>(00:56 정기 회차 체스 무료 점프 테스트 5회 통과 +250 XP — 섹션 7 유닛 8~12 잠금 해제) · 1위 Margo Bog 29,798(<b>-9,511</b>) · 3위 MTD 9,463(<b>+10,824</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>826일</b> · 다음은 체스 섹션 7 유닛 13 점프 링크</li>')

# 18) 위버스 줄 속 오늘 정리 듀오링고 수치
rep('듀오링고 <b>2위 추격</b>(20,037 XP · 826일)', '듀오링고 <b>2위 추격</b>(20,287 XP · 826일)')

# 19) STATUS_VER
rep("var STATUS_VER = '20261220_0051';", "var STATUS_VER = '20261220_0126';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('20,287:', s.count('20,287'), '| 20,037:', s.count('20,037'))
print('-9,511:', s.count('-9,511'), '| +10,824:', s.count('+10,824'), '| -9,761:', s.count('-9,761'))
print('826일:', s.count('826일'))
print('리더보드_0056:', s.count('리더보드_0056'))
print('/lesson/unit/165/test:', s.count('/lesson/unit/165/test'))
print('width:68%:', s.count('width:68%'), '| width:25%:', s.count('width:25%'))
