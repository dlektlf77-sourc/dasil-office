#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 17:55 정기 회차(체스 유닛 3·4·5 점프 + 섹션 6 건너뛰기 통과, 18:18 리더보드 확인 · 17:00 회차 미반영분 포함)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 16,967 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 17,267 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 17:20 확인 <b>토너먼트 2위</b> · 16,967 XP<br>1위 Margo Bog 22,015(<b>-5,048</b>) · 3위 MTD 8,468(<b>+8,499</b>) · 하트 5/5 · 보석 777 · 825일</div>',
    '<div class="m">12-19 18:18 확인 <b>토너먼트 2위</b> · 17,267 XP<br>1위 Margo Bog 23,755(<b>-6,488</b>) · 3위 MTD 8,963(<b>+8,304</b>) · 하트 5/5 · 보석 777 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 18:18 확인 <b>토너먼트 2위 · 17,267 XP</b>'
            '(16:30 16,967 → <b>+300</b> = 17:00 회차 미반영 섹션 5 건너뛰기 +50 · 유닛 2 점프 +50 + 이번 회차 유닛 3·4·5 점프 150 · 섹션 6 건너뛰기 +50) · '
            '1위와 <b>-6,488</b> · 3위와 <b>+8,304</b>예요. 1위 Margo Bog 23,755 · 3위 MTD 8,963 · 4위 Lena Filyanova 7,016 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '17:55 정기 회차로 <b>유닛 3 「승리를 위한 희생」</b>(<code>/lesson/unit/84/test</code> · 8퍼즐) · '
            '<b>유닛 4 「언제 거래할지 결정하기」</b>(<code>/lesson/unit/85/test</code> · 8퍼즐) · '
            '<b>유닛 5 「오프닝에서 전술을 사용하세요」</b>(<code>/lesson/unit/86/test</code> · 8퍼즐) 점프 테스트 3회와 '
            '<b>섹션 6 건너뛰기 테스트</b>(<code>/lesson/section/6/test</code> · 8퍼즐)를 통과해 <b>유닛 3~5와 섹션 6 전체가 열렸어요</b>(+200 XP). '
            '다음은 <b>체스 섹션 6 유닛 1</b> 시작 노드(남은 점프 링크는 섹션 5 유닛 6), 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 16,967 XP</span>', '<span>토너먼트 2위 · 17,267 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 17:20 · 토너먼트 2위 16,967 XP · 825일 · 하트 5/5</small>',
    '<small>12.19 18:18 · 토너먼트 2위 17,267 XP · 825일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>17:20 확인 · 16,967 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>18:18 확인 · 17,267 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>16,967 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>17,267 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,015(<b>-5,048</b>) · 3위 MTD 8,468(<b>+8,499</b>) · 4위 Lena Filyanova 5,910 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 23,755(<b>-6,488</b>) · 3위 MTD 8,963(<b>+8,304</b>) · 4위 Lena Filyanova 7,016 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (16:30 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">16:30 정기 회차('
new_line = ('<p class="chk-li"><span class="mu">17:55 정기 회차(17:56~18:14 학습 · 18:18 리더보드 확인): '
            '17:00 회차에서 크레딧 소진으로 미반영이던 <b>섹션 5 건너뛰기 테스트</b>(<code>/lesson/section/5/test</code> · 9퍼즐)와 '
            '<b>유닛 2 점프 테스트</b>(<code>/lesson/unit/83/test</code> · 8퍼즐)가 함께 반영되고, '
            '이번 회차에서 체스 무료 점프 테스트 <b>4회 통과</b>(보석 0 · +50 × 4 = +200 XP) — '
            '① <b>유닛 3 「승리를 위한 희생」</b>(<code>/lesson/unit/84/test</code> · 8퍼즐 — 17:00 회차 4/8에서 이어 완주) → <b>유닛 3 잠금 해제</b> '
            '② <b>유닛 4 「언제 거래할지 결정하기」</b>(<code>/lesson/unit/85/test</code> · 8퍼즐) → <b>유닛 4 잠금 해제</b> '
            '③ <b>유닛 5 「오프닝에서 전술을 사용하세요」</b>(<code>/lesson/unit/86/test</code> · 8퍼즐) → <b>유닛 5 잠금 해제</b> '
            '④ <b>섹션 6 건너뛰기 테스트</b>(<code>/lesson/section/6/test</code> · 8퍼즐) → <b>섹션 6 전체 잠금 해제</b>. '
            '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
            '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 18:18 리더보드 확인 · <b>토너먼트 2위 17,267 XP</b>(16:30 16,967 → <b>+300</b>) · '
            '1위 Margo Bog 23,755(<b>-6,488</b>) · 3위 MTD 8,963(<b>+8,304</b>) · 4위 Lena Filyanova 7,016 · 5위 shizuka 3,734 · '
            '6위 けっけ 2,080 · 7위 조성호 1,938 · 8위 Kei 1,791 · 9위 Yıldız 1,683 · 10위 Jenny He 851 · '
            '보석 <b>777</b>(0 소모) · <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + '            ' + anchor, 1)
else:
    miss.append('16:30 회차 줄 앵커')

# 8) 상세 노트 추가 (16:30 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 17:55 정기 회차</b>(17:56~18:14 학습 · 18:18 리더보드 확인) — 토요일 오후 5시 55분 정기 회차예요. '
          '크레딧 충전 직후 이어 달려 16:30 16,967 → <b>17,267 XP</b>(<b>+300</b>)를 냈어요 — '
          '17:00 회차에서 완주했지만 크레딧 소진으로 리더보드·오피스에 반영되지 못했던 '
          '<b>섹션 5 건너뛰기 테스트</b>(<code>/lesson/section/5/test</code> · 9퍼즐 · +50 XP)와 '
          '<b>유닛 2 점프 테스트</b>(<code>/lesson/unit/83/test</code> · 8퍼즐 · +50 XP)가 함께 반영되고(17:00 회차 미반영분 +100 XP), '
          '이번 회차에서 체스 무료 점프 테스트 <b>4회를 통과</b>(+200 XP)했어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
          '① <b>유닛 3 「승리를 위한 희생」 점프 테스트</b>(<code>/lesson/unit/84/test</code> · 8퍼즐) — 17:00 회차에서 5번째 퍼즐(Kf2·Kd3 킹·폰 엔드게임) 도중 멈춘 것을 처음부터 다시 풀어 완주 → <b>유닛 3 잠금 해제</b>(+50 XP) — '
          'c6-c7→Bxc7→d6xc7→a3-a2→c7-c8=Q · b6-b7→Ra7→b7-b8=Q→Kg7→Qxa7 · h4-h5→h6→h7→h8=Q · e6-e7→Bxe7→d6xe7→Bc7→e7xf8=Q · '
          'Kf3→Kc4→Kxf4→Kb4→Kg5→Ka4→Kxh5 · Nd2-f3→Kf2→Kxf4 · f5-f6→e3→f6xe7→e2→e7-e8=Q · d5-d6→h2→d6-d7→h1=Q→d7xc8=Q. '
          '② <b>유닛 4 「언제 거래할지 결정하기」 점프 테스트</b>(<code>/lesson/unit/85/test</code> · 8퍼즐) → <b>유닛 4 잠금 해제</b>(+50 XP) — '
          'Rd1xd4→c5xd4→Bc1xb2 · Rc6xf6→g6xf6→Ke3xd4 · Rd4-c4→d5xc4→Kf2xe3 · Re1xe8→Rxe8→Rc7xd7 · '
          'Qf6xe6→Rxe6→Ng6-f8→Kh7→Nf8xe6 · Qc2xc8→Qxc8→Nd5-e7→Kh7→Ne7xc8 · Re2xe5→Kxe5→Rf1-e1→Kd6→Re1xe8 · Rh8xe8→Kxe8→Rh4-h8→Kd7→Rh8xb8. '
          '③ <b>유닛 5 「오프닝에서 전술을 사용하세요」 점프 테스트</b>(<code>/lesson/unit/86/test</code> · 8퍼즐) → <b>유닛 5 잠금 해제</b>(+50 XP) — '
          'Rf7xc7 · Qh8xd8→Kxd8→g5xh6 · Rc1xc8→Kxc8→Ka4→Kd7 · Qe2xb5→axb5 · Qc3-c4 · Qc3xc6 · Nd5-f6→Rxf6→Rxf6 · Qb3-c3. '
          '④ <b>섹션 6 건너뛰기 테스트</b>(<code>/lesson/section/6/test</code> · 8퍼즐) → <b>섹션 6 전체 잠금 해제</b>(+50 XP) — '
          'Bf3xd5→c6xd5→Rb1xb5 · Bf1xa6→bxa6→Qf3xc6 · Nb5xd6→c7xd6→Ra6xb6 · Ne4xc5→d6xc5→Bb2xe5 · '
          'Na4xc5→d6xc5→Nf3xe5 · Nc3xd5→e6xd5→Qg4xf5 · Re1xe4→d5xe4→Qb3xc4 · Re1xe4→d5xe4→Qc2xc4. '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 45초 이상 대기한 뒤 18:18 리더보드 확인 결과 <b>2위 17,267 XP</b>(16:30 16,967 → <b>+300</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 23,755(<b>-6,488</b>) · 3위 <b>MTD</b> 8,963(<b>+8,304</b>) · 4위 <b>Lena Filyanova</b> 7,016 · 5위 <b>shizuka</b> 3,734 · '
          '6위 けっけ 2,080 · 7위 조성호 1,938 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,683 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 347 · '
          '13위 naorion 268 · 14위 Janice 226 · 15위 cuevas 222 (마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 준결승). '
          '<b>825일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 오늘의 퀘스트 3종 완료(50/50 · 3/3 · 4/4). '
          '다음 시작점은 <b>체스 섹션 6 유닛 1</b> 시작 노드(새로 잠금 해제 · 남은 점프 링크는 섹션 5 유닛 6) · '
          '영어는 <b>유닛 180 스토리</b> 노드. 리더보드 <code>downloads/duolingo/2026-12-19/리더보드_1755.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 16:30 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 16:30 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 16,967 XP 🦉</div>', '<div class="head-note">2위 · 17,267 XP 🦉</div>')
rep('현재 <b>2위 16,967 XP</b>(1위 Margo Bog 22,015와 <b>-5,048</b>, 3위 MTD 8,468와 <b>+8,499</b>)',
    '현재 <b>2위 17,267 XP</b>(1위 Margo Bog 23,755와 <b>-6,488</b>, 3위 MTD 8,963와 <b>+8,304</b>)')

# 10) 리더보드 표: 1위 + 내 행 + 3·4위
rep('''              <div class="nm">Margo Bog минхоша and Lixx</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">22,005<small>XP</small></div>''',
    '''              <div class="nm">Margo Bog минхоша and Lixx</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">23,755<small>XP</small></div>''')
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:75%"></i></div>
            </div>
            <div class="xp">16,967<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:73%"></i></div>
            </div>
            <div class="xp">17,267<small>XP</small></div>''')
rep('''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:39%"></i></div>
            </div>
            <div class="xp">8,468<small>XP</small></div>''',
    '''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:38%"></i></div>
            </div>
            <div class="xp">8,963<small>XP</small></div>''')
rep('''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:28%"></i></div>
            </div>
            <div class="xp">5,910<small>XP</small></div>''',
    '''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:30%"></i></div>
            </div>
            <div class="xp">7,016<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 16,967 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 17,267 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 16,967 XP · 1위와 -5,048</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 17,267 XP · 1위와 -6,488</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 16,967 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 17,267 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 16,967 XP · 1위와 5,048 차 🦉'", "'토너먼트 2위 17,267 XP · 1위와 6,488 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 17:20 확인</div>', '<div class="cap">연속 스트릭 · 12-19 18:18 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 4 유닛 3</b> 「포획의 순서」 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 6 유닛 1</b> 시작 노드(섹션 6 잠금 해제) · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 16,967 XP · 825일 · 12-19 17:20 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 17,267 XP · 825일 · 12-19 18:18 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 17:20 확인 토너먼트 2위 16,967 XP</b>(16:30 정기 회차 체스 섹션 4 건너뛰기 + 유닛 3 「포획의 순서」 점프 통과 +100 XP · 유닛 4 테스트는 포획 순서 오답으로 미완료) · 1위 Margo Bog 22,015(<b>-5,048</b>) · 3위 MTD 8,468(<b>+8,499</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 4 유닛 3</li>',
    '<li><b>@꿍이</b> — <b>12-19 18:18 확인 토너먼트 2위 17,267 XP</b>(17:55 정기 회차 체스 유닛 3·4·5 점프 + 섹션 6 건너뛰기 통과 +200 XP · 17:00 회차 미반영 +100 XP) · 1위 Margo Bog 23,755(<b>-6,488</b>) · 3위 MTD 8,963(<b>+8,304</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 6 유닛 1</li>')

# 18) STATUS_VER
rep("var STATUS_VER = '20261219_1720';", "var STATUS_VER = '20261219_1818';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('17,267:', s.count('17,267'), '| 16,967:', s.count('16,967'))
print('23,755:', s.count('23,755'), '| -6,488:', s.count('-6,488'), '| +8,304:', s.count('+8,304'))
print('8,963:', s.count('8,963'), '| 7,016:', s.count('7,016'))
print('18:18:', s.count('18:18'), '| 17,267 XP:', s.count('17,267 XP'))
print('17:55 정기 회차:', s.count('17:55 정기 회차'))
