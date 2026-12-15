#!/usr/bin/env python3
# 다실 오피스 동기화 — 2026-12-15 09:00 듀오링고 회차 (09:58 리더보드 확인)
import io

P = 'index.html'
s = io.open(P, encoding='utf-8').read()
orig = s
miss = []

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n < count:
        miss.append(old[:70])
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

# ── 1) 헤더·버전 ───────────────────────────────────────────
rep('SNAPSHOT · 12.15 09:00', 'SNAPSHOT · 12.15 09:58')
rep("var STATUS_VER = '20261215_0900';", "var STATUS_VER = '20261215_0958';")
s = s.replace('2026.12.15 09:00 기준', '2026.12.15 09:58 기준')
rep('<span>5개 방 · 12.15 09:00 기준</span>', '<span>5개 방 · 12.15 09:58 기준</span>')

# ── 2) 히어로 칩·카드 ─────────────────────────────────────
rep('<span class="chip p"><i></i>토너먼트 2위 · 4,543 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 4,807 XP</span>', 2)
rep('<div class="m">12-15 09:00 확인 <b>토너먼트 2위</b> · 4,543 XP<br>1위 Margo Bog 13,100(<b>-8,557</b>) · 3위 Lena Filyanova 1,265(<b>+3,278</b>) · 하트 4/5 · 보석 434 · 821일</div>',
    '<div class="m">12-15 09:58 확인 <b>토너먼트 2위</b> · 4,807 XP<br>1위 Margo Bog 13,100(<b>-8,293</b>) · 3위 Lena Filyanova 1,265(<b>+3,542</b>) · 하트 4/5 · 보석 434 · 821일</div>')

between('🦉 <b>오늘의 핵심</b> · 09:00 확인', '</p>',
        '🦉 <b>오늘의 핵심</b> · 09:58 확인 <b>토너먼트 2위 · 4,807 XP</b>(06:16 4,543 → <b>+264</b>, 09시 회차 영어 점프 4회 완주)이고 1위와 <b>-8,293</b> · 3위와 <b>+3,542</b>예요. 1위(Margo 13,100)는 새벽 급증 뒤 <b>09시까지 그대로</b>라 이번 주 1위 탈환은 사실상 어려워요 — 목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 5일</b>. <b>821일 연속 · 보석 434</b>(결제 0) · 하트 <b>4/5</b> — 점프 테스트는 <b>보석 0 · +50 XP</b>로 계속 돌릴 수 있고, 다음은 <b>유닛 14 점프</b>·<b>섹션 8 점프</b>예요.')

# ── 3) 상단 kv 칩 ────────────────────────────────────────
rep('<span>토너먼트 2위 · 4,543 XP</span>', '<span>토너먼트 2위 · 4,807 XP</span>')

# ── 4) 점검 요약 헤더·듀오 칸 ────────────────────────────
rep('<small>12.15 09:00 · 토너먼트 2위 4,543 XP · 821일 · 하트 4/5</small>',
    '<small>12.15 09:58 · 토너먼트 2위 4,807 XP · 821일 · 하트 4/5</small>')
rep('<div class="chk-duo"><b>2위</b><span>4,543 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>4,807 XP</span></div>')
rep('<p class="chk-li"><span class="mu">06:00 회차: 영어 점프 테스트 3회 완주',
    '<p class="chk-li"><span class="mu">09:00 회차: 영어 점프 테스트 4회 완주(+200 XP — 섹션 7 유닛 8·10·11·13) · 보석 434 그대로(결제 0) · 하트 4/5 · 2위 4,807 XP(+264) · 다음은 유닛 14·섹션 8</span></p>\n            <p class="chk-li"><span class="mu">06:00 회차: 영어 점프 테스트 3회 완주')

# ── 5) 우편함 말풍선·방 설명 ────────────────────────────
rep('<span class="t">🦉 토너먼트 2위 · 4,543 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 4,807 XP!</span>')
rep('<span class="desc">821일 연속 · 토너먼트 2위 4,543 XP · 1위와 -8,557</span>',
    '<span class="desc">821일 연속 · 토너먼트 2위 4,807 XP · 1위와 -8,293</span>')
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 4,543 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 4,807 XP</div>')

# ── 6) 듀오링고 탭 ───────────────────────────────────────
rep('<div class="head-note">2위 · 4,543 XP 🦉</div>', '<div class="head-note">2위 · 4,807 XP 🦉</div>')
rep('현재 <b>2위 4,543 XP</b>(1위 Margo Bog 13,100와 <b>-8,557</b>, 3위 Lena Filyanova 1,265와 <b>+3,278</b>)',
    '현재 <b>2위 4,807 XP</b>(1위 Margo Bog 13,100와 <b>-8,293</b>, 3위 Lena Filyanova 1,265와 <b>+3,542</b>)')
rep('<div class="xp">4,543<small>XP</small></div>', '<div class="xp">4,807<small>XP</small></div>')

# 리더보드 행 (3~10위 실제 순위로 교체)
OLD_LB = s[s.find('<div class="lb">'):]
start = s.find('<div class="lb">')
end = s.find('</div>\n        </div>', start)
if start > 0 and end > start:
    lb_new = '''<div class="lb">
          <div class="lb-row">
            <div class="rk">1</div>
            <div class="who">
              <div class="nm">Margo Bog минхоша and Lixx</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">13,100<small>XP</small></div>
          </div>
          <div class="lb-row me">
            <div class="rk">2</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:37%"></i></div>
            </div>
            <div class="xp">4,807<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:10%"></i></div>
            </div>
            <div class="xp">1,265<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">4</div>
            <div class="who">
              <div class="nm">MTD</div>
              <div class="bar"><i style="width:9%"></i></div>
            </div>
            <div class="xp">1,235<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">5</div>
            <div class="who">
              <div class="nm">けっけ</div>
              <div class="bar"><i style="width:8%"></i></div>
            </div>
            <div class="xp">999<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">6</div>
            <div class="who">
              <div class="nm">shizuka</div>
              <div class="bar"><i style="width:7%"></i></div>
            </div>
            <div class="xp">974<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">7</div>
            <div class="who">
              <div class="nm">조성호</div>
              <div class="bar"><i style="width:7%"></i></div>
            </div>
            <div class="xp">948<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">8</div>
            <div class="who">
              <div class="nm">Kei</div>
              <div class="bar"><i style="width:3%"></i></div>
            </div>
            <div class="xp">443<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">9</div>
            <div class="who">
              <div class="nm">sumaiya mahdia</div>
              <div class="bar"><i style="width:2%"></i></div>
            </div>
            <div class="xp">223<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">10</div>
            <div class="who">
              <div class="nm">Yıldız · 준결승 마지노선</div>
              <div class="bar"><i style="width:1%"></i></div>
            </div>
            <div class="xp">198<small>XP</small></div>
          </div>
        '''
    s = s[:start] + lb_new + s[end:]
else:
    miss.append('lb block')

# ── 7) 회차 노트 추가 ───────────────────────────────────
NEW_NOTE = ('<p class="note">🆕 <b>12-15 09:00 정기 회차</b>(09:02~09:47) — 다실 님 <b>"계속해줘"·"1,2위유지"·"무조건"</b> 지시대로 '
            '<b>영어 점프 테스트</b>를 <b>보석 0개</b>로 <b>4회</b> 완주했어요. <code>/lesson/unit/653/test</code>(<b>섹션 7 유닛 8</b>) · '
            '<code>/lesson/unit/655/test</code>(<b>유닛 10</b> — 유닛 9·10 통과) · <code>/lesson/unit/656/test</code>(<b>유닛 11</b>) · '
            '<code>/lesson/unit/658/test</code>(<b>유닛 13</b>), 각 <b>+50 XP</b>이고 유닛 8~13이 잠금 해제됐어요(학습 화면에서 현재 유닛 13 확인). '
            '09:58 리더보드 확인 결과 <b>2위 4,807 XP</b>(06:16 4,543 → <b>+264</b>) · 1위 <b>Margo Bog минхоша and Lixx</b> 13,100(<b>-8,293</b>, 09:41까지 변화 없음) · '
            '3위 <b>Lena Filyanova</b> 1,265(<b>+3,542</b>) · 4위 MTD 1,235 · 5위 けっけ 999 · 6위 shizuka 974 · 10위 Yıldız 198(<b>5일 남음</b>). '
            '<b>보석 434 그대로</b>(결제 0) · <b>821일 연속 스트릭</b> · 하트 <b>4/5</b>. '
            '<b>웹 장애</b>: 테스트 마지막 「계속하기」가 로딩으로 굳고 «유닛을 잠금 해제하지 못했지만, 나중에 다시 시도할 수 있어요»가 5회 떴어요 — '
            '다만 <b>XP와 유닛 잠금 해제는 서버에 반영</b>됐고(리더보드 숫자·학습 화면으로 확인), 유닛 9·12는 <b>통과는 확인됐지만 XP 반영은 확인하지 못했어요</b>. '
            '다음 후보: <b>유닛 14 점프</b>(<code>/lesson/unit/659/test</code>) · <b>섹션 8 점프</b>(<code>/lesson/section/8/test</code>). '
            '리더보드 <code>downloads/duolingo/2026-12-15/리더보드_0900.png</code>. 이번 회차 영작·조립 확인분: '
            '«낮 동안 물을 더 마시겠어요»=<b>I&#39;d drink more water during the day.</b> · '
            '«당근은 <b>더</b> 잘 보게 해 준다고 한다»(«더»를 빠뜨리면 오답) · '
            '«듣자 하니 바나나를 너무 많이 먹는 건 좋지 않대»=<b>Apparently, it&#39;s not good to eat too many bananas.</b>(«eating too many bananas isn&#39;t good for you» 오답) · '
            '«그는 나가도 되는 줄 알았다»=<b>He was under the impression that he could leave.</b> · '
            '«그가 운동을 시작했다고 했지만, 난 <b>그게</b> 믿기지 않는다»(«그게» 필요) · '
            '«사무실 근처에 사는 게 더 편하지 않을까요?»=<b>Wouldn&#39;t it be easier to live near the office?</b></p>\n        ')
rep('<p class="note">🆕 <b>12-15 06:00 회차</b>', NEW_NOTE + '<p class="note">🆕 <b>12-15 06:00 회차</b>')

io.open(P, 'w', encoding='utf-8').write(s)
print('changed:', s != orig)
print('missing:', len(miss))
for m in miss:
    print('  MISS', m)
