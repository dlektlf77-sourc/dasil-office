#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-16 06:00 듀오링고 정기 회차 (06:31 리더보드 확인)
import io

P = 'index.html'
s = io.open(P, encoding='utf-8').read()
orig = s
miss = []


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n < count:
        miss.append(old[:80])
        return False
    s = s.replace(old, new, count)
    return True


def between(a, b, new):
    global s
    i = s.find(a)
    j = s.find(b, i + 1) if i >= 0 else -1
    if i < 0 or j < 0:
        miss.append('between:' + a[:50])
        return False
    s = s[:i] + new + s[j:]
    return True


STAMP = '12.16 06:31'

# 1) 헤더·버전
rep('SNAPSHOT · 12.15 21:12', 'SNAPSHOT · ' + STAMP)
rep("var STATUS_VER = '20261215_2112';", "var STATUS_VER = '20261216_0631';")
rep('<span>5개 방 · 12.15 21:12 기준</span>', '<span>5개 방 · 12.16 06:31 기준</span>')

# 2) 히어로 칩
rep('<span class="chip p"><i></i>토너먼트 2위 · 5,819 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 6,125 XP</span>')

# 3) 대표 카드
rep('<div class="m">12-15 21:12 확인 <b>토너먼트 2위</b> · 5,819 XP<br>1위 Margo Bog 13,110(<b>-7,291</b>) · 3위 Lena Filyanova 2,579(<b>+3,240</b>) · 하트 5/5 · 보석 443 · 821일</div>',
    '<div class="m">12-16 06:31 확인 <b>토너먼트 2위</b> · 6,125 XP<br>1위 Margo Bog 14,664(<b>-8,539</b>) · 3위 Lena Filyanova 2,579(<b>+3,546</b>) · 하트 4/5 · 보석 448 · 822일</div>')

between('🦉 <b>오늘의 핵심</b> · 21:12 리더보드', '</p>',
        '🦉 <b>오늘의 핵심</b> · 06:31 확인 <b>토너먼트 2위 · 6,125 XP</b>(21:12 5,819 → <b>+306</b>, 06시 회차 영어 점프 <b>5회</b> 완주) · 1위와 <b>-8,539</b> · 3위와 <b>+3,546</b>예요. 1위 Margo Bog 14,664는 밤사이 <b>+1,554</b> 올라 다시 달리기 시작했고, 3위 Lena Filyanova 2,579 · 4위 MTD 2,057로 3위권은 여유가 커요 — 12-20 19:00 마감까지 <b>4일</b>, 1위 탈환은 <b>-8,539 ≈ 점프 171회</b>라 사실상 어려워 <b>2위·상위 10위 준결승 사수</b>가 목표예요. <b>822일 연속</b> · 보석 <b>448</b>(결제 0 · 퀘스트 보상 +5) · 하트 <b>4/5</b>. 영어 점프는 <b>섹션 8 유닛 21</b>까지 완료돼 다음은 <b>유닛 22</b>예요.</p>')

# 4) kv 칩
rep('<span>토너먼트 2위 · 5,819 XP</span>', '<span>토너먼트 2위 · 6,125 XP</span>')
rep('<span>하트 5/5 · 12-20 마감</span>', '<span>하트 4/5 · 12-20 마감</span>')

# 5) 점검 요약
rep('<small>12.15 21:12 · 토너먼트 2위 5,819 XP · 821일 · 하트 5/5</small>',
    '<small>12.16 06:31 · 토너먼트 2위 6,125 XP · 822일 · 하트 4/5</small>')
rep('<h3><span class="n">4</span>듀오링고<small>21:12 확인</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>06:31 확인</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>5,819 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>6,125 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 13,110(<b>-7,291</b>) · 3위 Lena Filyanova 2,579(<b>+3,240</b>) · 4위 MTD 2,057 · 5위 shizuka 1,640</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 14,664(<b>-8,539</b>) · 3위 Lena Filyanova 2,579(<b>+3,546</b>) · 4위 MTD 2,057 · 5위 shizuka 1,640</p>')
rep('<p class="chk-li"><b>821일</b> 연속 · 보석 <b>443</b> · 하트 <b>5/5</b> · 마감 <b>12-20 19:00</b>(4일 남음 · 상위 10위 준결승)</p>',
    '<p class="chk-li"><b>822일</b> 연속 · 보석 <b>448</b>(퀘스트 보상 +5) · 하트 <b>4/5</b> · 마감 <b>12-20 19:00</b>(4일 남음 · 상위 10위 준결승)</p>')
rep('<p class="chk-li"><span class="mu">21:00 회차: 영어 점프 테스트 1회 완주(+50 XP — 섹션 8 유닛 16) · 2위 5,819 XP(+65) · 보석 443 그대로(결제 0) · 하트 5/5 · 마감 「계속하기」 로딩 정지로 1차 시도는 XP 미반영, 재도전으로 완주 · 학습 뒤 일본어 코스 복귀 확인 · 오늘의 퀘스트 3종 완료</span></p>',
    '<p class="chk-li"><span class="mu">06:00 회차: 영어 점프 테스트 5회 완주(+250 XP — 섹션 8 유닛 17·18·19·20·21) · 2위 6,125 XP(+306) · 보석 443→448(퀘스트 보상) · 결제 0 · 하트 4/5 · 학습 뒤 일본어 코스 복귀 확인 · 오늘의 퀘스트 「50 XP 획득하기」 완료 · 1위 Margo 밤사이 +1,554</span></p>\n            <p class="chk-li"><span class="mu">21:00 회차: 영어 점프 테스트 1회 완주(+50 XP — 섹션 8 유닛 16) · 2위 5,819 XP(+65) · 보석 443 그대로(결제 0) · 하트 5/5 · 마감 「계속하기」 로딩 정지로 1차 시도는 XP 미반영, 재도전으로 완주 · 학습 뒤 일본어 코스 복귀 확인 · 오늘의 퀘스트 3종 완료</span></p>')

# 6) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 5,819 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 6,125 XP!</span>')
rep('<span class="desc">821일 연속 · 토너먼트 2위 5,819 XP · 1위와 -7,291</span>',
    '<span class="desc">822일 연속 · 토너먼트 2위 6,125 XP · 1위와 -8,539</span>')

# 7) 듀오링고 탭
rep('<div class="head-note">2위 · 5,819 XP 🦉</div>', '<div class="head-note">2위 · 6,125 XP 🦉</div>')
rep('현재 <b>2위 5,819 XP</b>(1위 Margo Bog 13,110와 <b>-7,291</b>, 3위 Lena Filyanova 2,579와 <b>+3,240</b>)',
    '현재 <b>2위 6,125 XP</b>(1위 Margo Bog 14,664와 <b>-8,539</b>, 3위 Lena Filyanova 2,579와 <b>+3,546</b>)')

# 리더보드 표 (1~10위)
rep('''              <div class="nm">Margo Bog минхоша and Lixx</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">13,110<small>XP</small></div>''',
    '''              <div class="nm">Margo Bog минхоша and Lixx</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">14,664<small>XP</small></div>''')
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:45%"></i></div>
            </div>
            <div class="xp">5,819<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:42%"></i></div>
            </div>
            <div class="xp">6,125<small>XP</small></div>''')
rep('''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:20%"></i></div>''',
    '''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:18%"></i></div>''')
rep('''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:16%"></i></div>''',
    '''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:14%"></i></div>''')
# 5~7위 재정렬: 5위 shizuka 1,640 · 6위 けっけ 1,101 · 7위 조성호 1,043
rep('''              <div class="nm">けっけ</div>
              <div class="bar"><i style="width:8%"></i></div>
            </div>
            <div class="xp">1,101<small>XP</small></div>''',
    '''              <div class="nm">shizuka</div>
              <div class="bar"><i style="width:11%"></i></div>
            </div>
            <div class="xp">1,640<small>XP</small></div>''')
rep('''              <div class="nm">조성호</div>
              <div class="bar"><i style="width:7%"></i></div>
            </div>
            <div class="xp">988<small>XP</small></div>''',
    '''              <div class="nm">けっけ</div>
              <div class="bar"><i style="width:8%"></i></div>
            </div>
            <div class="xp">1,101<small>XP</small></div>''')
rep('''              <div class="nm">shizuka</div>
              <div class="bar"><i style="width:7%"></i></div>
            </div>
            <div class="xp">974<small>XP</small></div>''',
    '''              <div class="nm">조성호</div>
              <div class="bar"><i style="width:7%"></i></div>
            </div>
            <div class="xp">1,043<small>XP</small></div>''')
rep('''              <div class="nm">Kei</div>
              <div class="bar"><i style="width:3%"></i></div>
            </div>
            <div class="xp">443<small>XP</small></div>''',
    '''              <div class="nm">Kei</div>
              <div class="bar"><i style="width:3%"></i></div>
            </div>
            <div class="xp">478<small>XP</small></div>''')
rep('''              <div class="nm">sumaiya mahdia</div>
              <div class="bar"><i style="width:2%"></i></div>
            </div>
            <div class="xp">223<small>XP</small></div>''',
    '''              <div class="nm">Yıldız</div>
              <div class="bar"><i style="width:3%"></i></div>
            </div>
            <div class="xp">474<small>XP</small></div>''')
rep('''              <div class="nm">Yıldız · 준결승 마지노선</div>
              <div class="bar"><i style="width:1%"></i></div>
            </div>
            <div class="xp">198<small>XP</small></div>''',
    '''              <div class="nm">sumaiya mahdia · 준결승 마지노선</div>
              <div class="bar"><i style="width:2%"></i></div>
            </div>
            <div class="xp">223<small>XP</small></div>''')

rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 443개 · 토너먼트 2위 5,819 XP · 12-15 21:12 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 448개 · 토너먼트 2위 6,125 XP · 12-16 06:31 기준</p>')

# 8) 회차 노트 추가
NEW_NOTE = ('<p class="note">🆕 <b>12-16 06:00 정기 회차</b>(06:01~06:31) — <b>영어 점프 테스트</b>를 <b>보석 0개</b>로 <b>5회</b> 완주했어요'
            '(+250 XP — <code>/lesson/unit/842/test</code>(<b>섹션 8 유닛 17</b>) · <code>/843/test</code>(<b>유닛 18</b>) · <code>/844/test</code>(<b>유닛 19</b>) · '
            '<code>/845/test</code>(<b>유닛 20</b>) · <code>/846/test</code>(<b>유닛 21</b>)). 5회 모두 <b>+50 XP · 유닛 잠금 해제</b>로 끝났고, 이제 <b>유닛 22 점프</b>까지 열렸어요. '
            '스토어·퀘스트에 <b>무료 2배 XP 부스트는 없었고</b>, 오늘의 퀘스트 <b>「50 XP 획득하기」</b>가 완료되며 <b>보석 +5</b>(443→448)를 받았어요. '
            '06:31 리더보드 확인 결과 <b>2위 6,125 XP</b>(21:12 5,819 → <b>+306</b> — 점프 250 + 퀘스트·기타 56) · '
            '1위 <b>Margo Bog минхоша and Lixx</b> 14,664(<b>-8,539</b>, 밤사이 13,110 → <b>+1,554</b>로 다시 상승) · '
            '3위 <b>Lena Filyanova</b> 2,579(<b>+3,546</b>) · 4위 MTD 2,057 · 5위 shizuka 1,640 · 6위 けっけ 1,101 · 7위 조성호 1,043 · 8위 Kei 478 · 9위 Yıldız 474 · 10위 sumaiya mahdia 223(마감 12-20 19:00, <b>4일</b>). '
            '<b>822일 연속 스트릭</b>(오늘 첫 학습으로 갱신) · <b>보석 448</b>(결제 0) · 하트 <b>4/5</b>. '
            '학습 뒤 <code>/courses</code>에서 <b>일본어 코스로 복귀 확인</b>(제목 「… 일본어 과정을 배워보세요」· 사이드바 「문자」· 섹션 8 유닛 199 화면). '
            '다음 후보: <b>섹션 8 유닛 22 점프</b>(<code>/learn</code> «유닛 22(으)로 건너뜁니다») · 유닛 23 · 체스 점프. '
            '이번 회차 영작·조립 확인분: «남에게 기대는 것을 부끄러워하지 마세요»=<b>Don’t be ashamed of relying on others.</b> · «아기가 그 소리를 듣고 웃었어요!»=<b>The baby heard the sound and laughed!</b> · '
            '«이 레시피로 요리하면 김이 올라와요»=<b>Steam rises when you cook with this recipe.</b> · «It’s a slow process.»=<b>느린 과정이에요.</b> · '
            '«Don’t feed the deer!»=<b>사슴에게 먹이를 주지 마십시오!</b> 리더보드 <code>downloads/duolingo/2026-12-16/리더보드_0600.png</code>.</p>n        ')
rep('<p class="note">🆕 <b>12-15 21:00 정기 회차</b>', NEW_NOTE + '<p class="note">🆕 <b>12-15 21:00 정기 회차</b>')

# 9) 셋톡 요약 카드
rep('<small>2026-12-15 21:12 기준 · @꿍이 최신</small>', '<small>2026-12-16 06:31 기준 · @꿍이 최신</small>')
rep('<li><b>@꿍이</b> — <b>12-15 21:12 확인 토너먼트 2위 5,819 XP</b>(21:02~21:12 영어 점프 테스트 <b>1회</b> 완주 · 섹션 8 유닛 16 · +50) · <b>821일 연속 스트릭</b> · 1위 13,110(<b>-7,291</b>) · 3위 Lena Filyanova 2,579(<b>+3,240</b>) · 보석 <b>443</b>(결제 0) · 하트 <b>5/5</b> · 마감 12-20 19:00(4일)</li>',
    '<li><b>@꿍이</b> — <b>12-16 06:31 확인 토너먼트 2위 6,125 XP</b>(06:01~06:31 영어 점프 테스트 <b>5회</b> 완주 · 섹션 8 유닛 17~21 · +250) · <b>822일 연속 스트릭</b> · 1위 14,664(<b>-8,539</b>) · 3위 Lena Filyanova 2,579(<b>+3,546</b>) · 보석 <b>448</b>(결제 0) · 하트 <b>4/5</b> · 마감 12-20 19:00(4일)</li>')

# 10) 우편함 로테이션
rep("['owl', '821일 연속 스트릭! 토너먼트는 2위 5,819 XP · 3위와 +3,240 · 보석 443 🦉', 45],",
    "['owl', '822일 연속 스트릭! 토너먼트는 2위 6,125 XP · 3위와 +3,546 · 보석 448 🦉', 42],")

# 11) 미니 카드
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 5,819 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 6,125 XP</div>')

io.open(P, 'w', encoding='utf-8').write(s)
print('changed:', s != orig)
print('missing:', len(miss))
for m in miss:
    print('  MISS', m)
print('leftover 5,819:', s.count('5,819'), 'leftover 13,110:', s.count('13,110'), 'leftover 821일:', s.count('821일'))
