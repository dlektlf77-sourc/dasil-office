#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 18:20 정기 회차(체스 섹션 6 유닛 2~6 무료 점프 테스트 5회 통과, 18:48 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 17,267 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 17,517 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 18:18 확인 <b>토너먼트 2위</b> · 17,267 XP<br>1위 Margo Bog 23,755(<b>-6,488</b>) · 3위 MTD 8,963(<b>+8,304</b>) · 하트 5/5 · 보석 777 · 825일</div>',
    '<div class="m">12-19 18:48 확인 <b>토너먼트 2위</b> · 17,517 XP<br>1위 Margo Bog 26,764(<b>-9,247</b>) · 3위 MTD 8,963(<b>+8,554</b>) · 하트 5/5 · 보석 777 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 18:48 확인 <b>토너먼트 2위 · 17,517 XP</b>'
            '(17:55 17,267 → <b>+250</b> = 이번 회차 체스 무료 점프 테스트 5회 × +50) · '
            '1위와 <b>-9,247</b> · 3위와 <b>+8,554</b>예요. 1위 Margo Bog 26,764 · 3위 MTD 8,963 · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '18:20 정기 회차로 체스 섹션 6 점프 테스트 5회 — <b>유닛 2 「캐슬링 전략」</b>(<code>/lesson/unit/107/test</code> · 8퍼즐) · '
            '<b>유닛 3 「퀸 메이트」</b>(<code>/lesson/unit/108/test</code> · 8퍼즐) · '
            '<b>유닛 4 「역공」</b>(<code>/lesson/unit/109/test</code> · 8퍼즐) · '
            '<b>유닛 5 「이중 공격」</b>(<code>/lesson/unit/110/test</code> · 8퍼즐) · '
            '<b>유닛 6 「오프닝에서의 폰 공격」</b>(<code>/lesson/unit/111/test</code> · 8퍼즐) — 를 통과해 <b>유닛 2~6이 열렸어요</b>(+250 XP). '
            '다음은 <b>체스 섹션 6 유닛 7 「종반전 킹 활동」</b> 점프 링크(섹션 7 건너뛰기 링크도 남음), 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 17,267 XP</span>', '<span>토너먼트 2위 · 17,517 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 18:18 · 토너먼트 2위 17,267 XP · 825일 · 하트 5/5</small>',
    '<small>12.19 18:48 · 토너먼트 2위 17,517 XP · 825일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>18:18 확인 · 17,267 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>18:48 확인 · 17,517 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>17,267 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>17,517 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 23,755(<b>-6,488</b>) · 3위 MTD 8,963(<b>+8,304</b>) · 4위 Lena Filyanova 7,016 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 26,764(<b>-9,247</b>) · 3위 MTD 8,963(<b>+8,554</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (17:55 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">17:55 정기 회차('
new_line = ('<p class="chk-li"><span class="mu">18:20 정기 회차(18:21~18:47 학습 · 18:48 리더보드 확인): '
            '체스 무료 점프 테스트 <b>5회 통과</b>(보석 0 · +50 × 5 = +250 XP) — '
            '① <b>유닛 2 「캐슬링 전략」</b>(<code>/lesson/unit/107/test</code> · 8퍼즐) → <b>유닛 2 잠금 해제</b> '
            '② <b>유닛 3 「퀸 메이트」</b>(<code>/lesson/unit/108/test</code> · 8퍼즐) → <b>유닛 3 잠금 해제</b> '
            '③ <b>유닛 4 「역공」</b>(<code>/lesson/unit/109/test</code> · 8퍼즐) → <b>유닛 4 잠금 해제</b> '
            '④ <b>유닛 5 「이중 공격」</b>(<code>/lesson/unit/110/test</code> · 8퍼즐) → <b>유닛 5 잠금 해제</b> '
            '⑤ <b>유닛 6 「오프닝에서의 폰 공격」</b>(<code>/lesson/unit/111/test</code> · 8퍼즐) → <b>유닛 6 잠금 해제</b>. '
            '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
            '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 18:48 리더보드 확인 · <b>토너먼트 2위 17,517 XP</b>(17:55 17,267 → <b>+250</b>) · '
            '1위 Margo Bog 26,764(<b>-9,247</b>) · 3위 MTD 8,963(<b>+8,554</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,734 · '
            '6위 けっけ 2,080 · 7위 조성호 1,938 · 8위 Kei 1,791 · 9위 Yıldız 1,683 · 10위 Jenny He 851 · '
            '보석 <b>777</b>(0 소모) · <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + '            ' + anchor, 1)
else:
    miss.append('17:55 회차 줄 앵커')

# 8) 상세 노트 추가 (17:55 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 18:20 정기 회차</b>(18:21~18:47 학습 · 18:48 리더보드 확인) — 토요일 저녁 6시 20분 정기 회차예요. '
          '체스 섹션 6의 무료 점프 테스트 <b>5회를 통과</b>해 17,267 → <b>17,517 XP</b>(<b>+250</b>)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
          '① <b>유닛 2 「캐슬링 전략」 점프 테스트</b>(<code>/lesson/unit/107/test</code> · 8퍼즐) → <b>유닛 2 잠금 해제</b>(+50 XP) — '
          'Bxf4 exf4 Qxd4 · Na4xc5 dxc5 Nxe5 · Ba7xb6 cxb6 Rxd6 · Nf3xe5 fxe5 Bxg5 · Na3xb5 Qxb5 Qxa8 · Be3xg5 Qxg5 Rxc3 · Nc3xd5 Qxd5 Qxf6 · Bxd4 Rxd4 Qxa8 Rd8 Qxd8. '
          '② <b>유닛 3 「퀸 메이트」 점프 테스트</b>(<code>/lesson/unit/108/test</code> · 8퍼즐) → <b>유닛 3 잠금 해제</b>(+50 XP) — '
          'O-O · O-O-O · O-O · O-O · Nd4-e6 · Bc1-h6 · Bc1-a3 · Nd4-e6. '
          '③ <b>유닛 4 「역공」 점프 테스트</b>(<code>/lesson/unit/109/test</code> · 8퍼즐) → <b>유닛 4 잠금 해제</b>(+50 XP) — '
          'Qxg8 Bf8 Qxf8 Be8 Qxe8 · Qxe6 Bf7 Qc8 Be8 Qxe8 · Rd8 Rxd8 Qxd8 · Rxh7 Rxh7 Rxh5 gxh5 Qxh5 · Nh7+ Ke7 f8=Q · Rxe5 Kf7 Qe6 · Qd8 Re8 Qxe8 Kg7 Qh8 · Rxa7 Kxa7 Ra1 Kb7 Qa8. '
          '④ <b>유닛 5 「이중 공격」 점프 테스트</b>(<code>/lesson/unit/110/test</code> · 8퍼즐) → <b>유닛 5 잠금 해제</b>(+50 XP) — '
          'Bd3 Nxa1 Bxg6 · Qb3 exd5 Qxc2 · Ne5 axb5 Nxd7 · Rf1 gxh3 Rxf6 · Qe3 h6g5 Qxe7 · Bh6 fxe5 Qxg7 · Bf6 Nxe1 Rd8 · Nc5 Nxc4 Qa8. '
          '⑤ <b>유닛 6 「오프닝에서의 폰 공격」 점프 테스트</b>(<code>/lesson/unit/111/test</code> · 8퍼즐) → <b>유닛 6 잠금 해제</b>(+50 XP) — '
          'Nxf8 Kxf8 Bxh7 · Nxd4 Qxd4 Bxg4 · Bxe4 dxe4 Qd4 · Nxg4 fxg4 Rxe6 · Nd5 Qh4 Bxd4 · Ng5 Qh5 Rxe5 · Nb5 Qb8 Bxh8 · Nxd3 Qc3 Qxd4. '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 45초 이상 대기한 뒤 18:48 리더보드 확인 결과 <b>2위 17,517 XP</b>(17:55 17,267 → <b>+250</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 26,764(<b>-9,247</b>) · 3위 <b>MTD</b> 8,963(<b>+8,554</b>) · 4위 <b>Lena Filyanova</b> 7,096 · 5위 <b>shizuka</b> 3,734 · '
          '6위 けっけ 2,080 · 7위 조성호 1,938 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,683 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 347 · '
          '13위 naorion 268 · 14위 Janice 226 · 15위 cuevas 222 (마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 준결승). '
          '<b>825일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 오늘의 퀘스트 3종 완료(50/50 · 3/3 · 4/4). '
          '다음 시작점은 <b>체스 섹션 6 유닛 7 「종반전 킹 활동」</b> 점프 링크(섹션 7 건너뛰기 링크도 남음) · '
          '영어는 <b>유닛 180 스토리</b> 노드. 리더보드 <code>downloads/duolingo/2026-12-19/리더보드_1820.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 17:55 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 17:55 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 17,267 XP 🦉</div>', '<div class="head-note">2위 · 17,517 XP 🦉</div>')
rep('현재 <b>2위 17,267 XP</b>(1위 Margo Bog 23,755와 <b>-6,488</b>, 3위 MTD 8,963와 <b>+8,304</b>)',
    '현재 <b>2위 17,517 XP</b>(1위 Margo Bog 26,764와 <b>-9,247</b>, 3위 MTD 8,963와 <b>+8,554</b>)')

# 10) 리더보드 표: 1위 + 내 행 + 3·4위
rep('''              <div class="nm">Margo Bog минхоша and Lixx</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">23,755<small>XP</small></div>''',
    '''              <div class="nm">Margo Bog минхоша and Lixx</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">26,764<small>XP</small></div>''')
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:73%"></i></div>
            </div>
            <div class="xp">17,267<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:65%"></i></div>
            </div>
            <div class="xp">17,517<small>XP</small></div>''')
rep('''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:38%"></i></div>
            </div>
            <div class="xp">8,963<small>XP</small></div>''',
    '''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:34%"></i></div>
            </div>
            <div class="xp">8,963<small>XP</small></div>''')
rep('''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:30%"></i></div>
            </div>
            <div class="xp">7,016<small>XP</small></div>''',
    '''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:27%"></i></div>
            </div>
            <div class="xp">7,096<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 17,267 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 17,517 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 17,267 XP · 1위와 -6,488</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 17,517 XP · 1위와 -9,247</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 17,267 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 17,517 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 17,267 XP · 1위와 6,488 차 🦉'", "'토너먼트 2위 17,517 XP · 1위와 9,247 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 18:18 확인</div>', '<div class="cap">연속 스트릭 · 12-19 18:48 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 6 유닛 1</b> 시작 노드(섹션 6 잠금 해제) · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 6 유닛 7</b> 「종반전 킹 활동」 점프 링크(유닛 2~6 잠금 해제 · 섹션 7 건너뛰기 링크도 남음) · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 17,267 XP · 825일 · 12-19 18:18 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 17,517 XP · 825일 · 12-19 18:48 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 18:18 확인 토너먼트 2위 17,267 XP</b>(17:55 정기 회차 체스 유닛 3·4·5 점프 + 섹션 6 건너뛰기 통과 +200 XP · 17:00 회차 미반영 +100 XP) · 1위 Margo Bog 23,755(<b>-6,488</b>) · 3위 MTD 8,963(<b>+8,304</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 6 유닛 1</li>',
    '<li><b>@꿍이</b> — <b>12-19 18:48 확인 토너먼트 2위 17,517 XP</b>(18:20 정기 회차 체스 섹션 6 유닛 2~6 무료 점프 테스트 5회 통과 +250 XP · 유닛 2~6 잠금 해제) · 1위 Margo Bog 26,764(<b>-9,247</b>) · 3위 MTD 8,963(<b>+8,554</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 6 유닛 7 「종반전 킹 활동」 점프 링크</li>')

# 18) STATUS_VER
rep("var STATUS_VER = '20261219_1818';", "var STATUS_VER = '20261219_1848';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('17,517:', s.count('17,517'), '| 17,267:', s.count('17,267'))
print('26,764:', s.count('26,764'), '| -9,247:', s.count('-9,247'), '| +8,554:', s.count('+8,554'))
print('8,963:', s.count('8,963'), '| 7,096:', s.count('7,096'), '| 7,016:', s.count('7,016'))
print('18:48:', s.count('18:48'), '| 17,517 XP:', s.count('17,517 XP'))
print('18:20 정기 회차:', s.count('18:20 정기 회차'))
