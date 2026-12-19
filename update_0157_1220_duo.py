#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-20 01:30 정기 회차(체스 섹션 7 유닛 13~17 무료 점프 테스트 5회 통과 · 01:57 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 20,287 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 20,547 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-20 01:26 확인 <b>토너먼트 2위</b> · 20,287 XP<br>1위 Margo Bog 29,798(<b>-9,511</b>) · 3위 MTD 9,463(<b>+10,824</b>) · 하트 5/5 · 보석 777 · 826일</div>',
    '<div class="m">12-20 01:57 확인 <b>토너먼트 2위</b> · 20,547 XP<br>1위 Margo Bog 29,798(<b>-9,251</b>) · 3위 MTD 9,463(<b>+11,084</b>) · 하트 5/5 · 보석 777 · 826일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 01:57 확인 <b>토너먼트 2위 · 20,547 XP</b>'
            '(20,287 → <b>+260</b> = 01:30 정기 회차 체스 무료 점프 테스트 5회 통과 × 50 + 반영 보너스 +10) · '
            '1위와 <b>-9,251</b> · 3위와 <b>+11,084</b>예요. 1위 Margo Bog 29,798 · 3위 MTD 9,463 · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 17시간</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '01:30 정기 회차는 체스 <b>섹션 7 유닛 13 「드러난 체크로 메이트하다」</b>(<code>/lesson/unit/166/test</code>) · '
            '<b>유닛 14 「핀으로 인한 메이트」</b>(<code>/lesson/unit/167/test</code>) · '
            '<b>유닛 15 「체스에서 상대가 멀리서 메이트하지 못하게 막기」</b>(<code>/lesson/unit/168/test</code>) · '
            '<b>유닛 16 「클리어런스」</b>(<code>/lesson/unit/169/test</code>) · '
            '<b>유닛 17 「룩과 나이트 메이트」</b>(<code>/lesson/unit/170/test</code>) 무료 점프 테스트 <b>5회를 모두 오답 없이 통과</b>해 '
            '<b>유닛 13~17 잠금 해제</b>예요. '
            '다음은 <b>체스 섹션 7 유닛 18 「약한 폰」</b> 점프 링크(코스 맵에 「유닛 18(으)로 건너뜁니다」 링크 있음, 예상 경로 <code>/lesson/unit/171/test</code>), '
            '영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 20,287 XP</span>', '<span>토너먼트 2위 · 20,547 XP</span>')

# 4-1) 위버스 줄 속 오늘 정리 듀오링고 수치
rep('듀오링고 <b>2위 추격</b>(20,287 XP · 826일)', '듀오링고 <b>2위 추격</b>(20,547 XP · 826일)')

# 5) 점검 요약 머리
rep('<small>12.20 01:26 · 토너먼트 2위 20,287 XP · 826일 · 하트 5/5</small>',
    '<small>12.20 01:57 · 토너먼트 2위 20,547 XP · 826일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>01:26 확인 · 20,287 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>01:57 확인 · 20,547 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>20,287 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>20,547 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,798(<b>-9,511</b>) · 3위 MTD 9,463(<b>+10,824</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,798(<b>-9,251</b>) · 3위 MTD 9,463(<b>+11,084</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966</p>')

# 7) 새 회차 줄 삽입 (00:56 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">00:56 정기 회차('
new_line = ('<p class="chk-li"><span class="mu">01:30 정기 회차(01:31~01:56 학습 · 01:57 리더보드 확인): 체스 무료 점프 테스트 <b>5회 통과</b>(보석 0 · +50 × 5 = +250 XP, 리더보드 반영 +260) — '
            '① <b>유닛 13 「드러난 체크로 메이트하다」</b>(<code>/lesson/unit/166/test</code> · 8퍼즐) → <b>유닛 13 잠금 해제</b> '
            '② <b>유닛 14 「핀으로 인한 메이트」</b>(<code>/lesson/unit/167/test</code> · 8퍼즐) → <b>유닛 14 잠금 해제</b> '
            '③ <b>유닛 15 「체스에서 상대가 멀리서 메이트하지 못하게 막기」</b>(<code>/lesson/unit/168/test</code> · 8퍼즐) → <b>유닛 15 잠금 해제</b> '
            '④ <b>유닛 16 「클리어런스」</b>(<code>/lesson/unit/169/test</code> · 8퍼즐) → <b>유닛 16 잠금 해제</b> '
            '⑤ <b>유닛 17 「룩과 나이트 메이트」</b>(<code>/lesson/unit/170/test</code> · 8퍼즐 · 퍼즐 8 승격) → <b>유닛 17 잠금 해제</b>. '
            '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
            '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 01:57 리더보드 확인 · <b>토너먼트 2위 20,547 XP</b>(20,287 → <b>+260</b>) · '
            '1위 Margo Bog 29,798(<b>-9,251</b>) · 3위 MTD 9,463(<b>+11,084</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966 · '
            '6위 Kei 2,728 · 7위 けっけ 2,080 · 8위 조성호 1,938 · 9위 Yıldız 1,683 · 10위 sumaiya mahdia 855 · '
            '보석 <b>777</b>(0 소모) · <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128 · 다음은 <b>체스 섹션 7 유닛 18</b> 점프 링크</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + '            ' + anchor, 1)
else:
    miss.append('00:56 회차 줄 앵커')

# 8) 상세 노트 추가 (00:56 노트 앞)
detail = ('        <p class="note">🆕 <b>12-20 01:30 정기 회차</b>(01:31~01:56 학습 · 01:57 리더보드 확인) — 일요일 새벽 01시 30분 정기 회차예요. '
          '체스 섹션 7 무료 점프 테스트 <b>5회를 모두 오답 없이 통과</b>해 20,287 → <b>20,547 XP</b>(<b>+260</b> · 점프 5×50=+250 + 반영 보너스 +10)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
          '① <b>유닛 13 「드러난 체크로 메이트하다」 점프 테스트</b>(<code>/lesson/unit/166/test</code> · 8퍼즐) → <b>유닛 13 잠금 해제</b> — '
          '1. f2d4 (…g7f7) g2d2 · 2. c7c3 (…b3b1) b6d8 · 3. e3f2 (…e7c5) b3h3 · 4. f3h4 (…e4g3) h4f5 · 5. d2b3 (…c5b6) c1e3 · '
          '6. e6c7 (…a8b8) c4g8 · 7. d3b5 (…f8e7) d1d7 · 8. e2h5 (…g6e4) c2f2. '
          '② <b>유닛 14 「핀으로 인한 메이트」 점프 테스트</b>(<code>/lesson/unit/167/test</code> · 8퍼즐) → <b>유닛 14 잠금 해제</b> — '
          '1. f8e6 (…f7f8) g8f8 · 2. g7f6 (…e4g5) g1g5 · 3. c7a6 (…f8c5) c1c5 · 4. h6f8 (…g4h4) h1h4 · '
          '5. g5e6 (…f6g4) g3g4 (…g8h8) g4g7 · 6. f5e7 (…f6f5) e4f5 (…h7h6) e7g8 · 7. h6d2 (…c3h3) h1h3 (…f6h4) h3h4 · '
          '8. c4b4 (…e3c4) c1c4 (…h5c5) c4c5 (…c6b6) d1d6. '
          '③ <b>유닛 15 「체스에서 상대가 멀리서 메이트하지 못하게 막기」 점프 테스트</b>(<code>/lesson/unit/168/test</code> · 8퍼즐) → <b>유닛 15 잠금 해제</b> — '
          '1. d4e6 · 2. c1c8 · 3. f3d4 · 4. e3g5 · 5. f1f8 (…e6g8) e5f7 · 6. h5h6 (…f5h6) h3h6 · 7. h6h7 (…d7h7) d6f7 · '
          '8. h6h7 (…h8h7) f4h4 (…e5h5) h4h5. '
          '④ <b>유닛 16 「클리어런스」 점프 테스트</b>(<code>/lesson/unit/169/test</code> · 8퍼즐) → <b>유닛 16 잠금 해제</b> — '
          '1. g7d4 · 2. c4c5 · 3. f4d2 · 4. g4e3 · 5. g1f1 · 6. g3g4 (…h6h2) f2g3 · 7. f1e2(정답 인정 3개 중 선택) · 8. a3b2. '
          '⑤ <b>유닛 17 「룩과 나이트 메이트」 점프 테스트</b>(<code>/lesson/unit/170/test</code> · 8퍼즐) → <b>유닛 17 잠금 해제</b> — '
          '1. d4b6 (…e7e6) d1d8 · 2. e6f5 (…g7g6) e1e7 · 3. e4e8 (…d6f8) g2d5 (…g8h8) e8f8 · 4. g4c8 (…g7f8) h3e6 (…d6e6) c8e6 · '
          '5. d1a1 (…a2b2) h1b1 (…b2b1) a1b1 · 6. f2f8 (…g8h7) f1f7 (…c7f7) f8f7 · 7. e4e8 (…g8g7) e1e7 (…c7e7) e8e7 · '
          '8. a8d8 (…d6c7) a7a8q(승격 창에서 퀸 선택, …a5a8) d8a8. '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 45초 이상 대기한 뒤 01:57 리더보드 확인 결과 <b>2위 20,547 XP</b>(20,287 → <b>+260</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 29,798(<b>-9,251</b>) · 3위 <b>MTD</b> 9,463(<b>+11,084</b>) · 4위 <b>Lena Filyanova</b> 7,352 · '
          '5위 <b>shizuka</b> 3,966 · 6위 <b>Kei</b> 2,728 · 7위 けっけ 2,080 · 8위 조성호 1,938 · 9위 <b>Yıldız</b> 1,683 · '
          '10위 <b>sumaiya mahdia</b> 855 · 11위 <b>Jenny He</b> 851 · 12위 <b>Sneha Dey</b> 347 · 13위 naorion 282 · 14위 Janice 280 · 15위 cuevas 222 '
          '(마감 12-20 19:00 · 리더보드 표시 <b>17시간</b> 남음 · 상위 10위 준결승). '
          '<b>826일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · '
          '오늘의 퀘스트 2종 완료(50 XP 50/50 · 레슨 5개 90% 이상 5/5 · 콤보 보너스 5/15). '
          '다음 시작점은 <b>체스 섹션 7 유닛 18 「약한 폰」</b> 점프 링크(코스 맵에 \\"유닛 18(으)로 건너뜁니다\\" 링크 확인 · 예상 경로 <code>/lesson/unit/171/test</code>, 별도 클릭 확인은 생략) · '
          '영어는 <b>유닛 180 스토리</b> 노드. 리더보드 <code>downloads/duolingo/2026-12-20/리더보드_0130.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-20 00:56 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-20 00:56 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 20,287 XP 🦉</div>', '<div class="head-note">2위 · 20,547 XP 🦉</div>')
rep('현재 <b>2위 20,287 XP</b>(1위 Margo Bog 29,798와 <b>-9,511</b>, 3위 MTD 9,463와 <b>+10,824</b>)',
    '현재 <b>2위 20,547 XP</b>(1위 Margo Bog 29,798와 <b>-9,251</b>, 3위 MTD 9,463와 <b>+11,084</b>)')

# 10) 리더보드 표
rep('''              <div class="bar"><i style="width:68%"></i></div>
            </div>
            <div class="xp">20,287<small>XP</small></div>''', '''              <div class="bar"><i style="width:69%"></i></div>
            </div>
            <div class="xp">20,547<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 20,287 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 20,547 XP!</span>')
rep('<span class="desc">826일 연속 · 토너먼트 2위 20,287 XP · 1위와 -9,511</span>',
    '<span class="desc">826일 연속 · 토너먼트 2위 20,547 XP · 1위와 -9,251</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 20,287 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 20,547 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 20,287 XP · 1위와 9,511 차 🦉'", "'토너먼트 2위 20,547 XP · 1위와 9,251 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-20 01:26 확인</div>', '<div class="cap">연속 스트릭 · 12-20 01:57 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(17시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 7 유닛 13</b> 점프 링크(코스 맵에 「유닛 13(으)로 건너뜁니다」 링크 · 예상 경로 <code>/lesson/unit/166/test</code>, 유닛 8~12 잠금 해제) · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(17시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 7 유닛 18</b> 점프 링크(코스 맵에 「유닛 18(으)로 건너뜁니다」 링크 · 예상 경로 <code>/lesson/unit/171/test</code>, 유닛 13~17 잠금 해제) · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 20,287 XP · 826일 · 12-20 01:26 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 20,547 XP · 826일 · 12-20 01:57 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-20 01:26 확인 토너먼트 2위 20,287 XP</b>(00:56 정기 회차 체스 무료 점프 테스트 5회 통과 +250 XP — 섹션 7 유닛 8~12 잠금 해제) · 1위 Margo Bog 29,798(<b>-9,511</b>) · 3위 MTD 9,463(<b>+10,824</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>826일</b> · 다음은 체스 섹션 7 유닛 13 점프 링크</li>',
    '<li><b>@꿍이</b> — <b>12-20 01:57 확인 토너먼트 2위 20,547 XP</b>(01:30 정기 회차 체스 무료 점프 테스트 5회 통과 +260 XP — 섹션 7 유닛 13~17 잠금 해제) · 1위 Margo Bog 29,798(<b>-9,251</b>) · 3위 MTD 9,463(<b>+11,084</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>826일</b> · 다음은 체스 섹션 7 유닛 18 점프 링크</li>')

# 18) STATUS_VER
rep("var STATUS_VER = '20261220_0126';", "var STATUS_VER = '20261220_0157';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('20,547:', s.count('20,547'), '| 20,287:', s.count('20,287'))
print('-9,251:', s.count('-9,251'), '| +11,084:', s.count('+11,084'))
print('826일:', s.count('826일'))
print('리더보드_0130:', s.count('리더보드_0130'))
print('/lesson/unit/171/test:', s.count('/lesson/unit/171/test'))
print('width:69%:', s.count('width:69%'))
