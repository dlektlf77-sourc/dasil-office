#!/usr/bin/env python3
# 다실 오피스 2차 동기화 — 2026-12-15 19:00 저녁 브리핑: @뮤즈 12-15 16:00 점검 확인 반영
import io

P = 'index.html'
s = io.open(P, encoding='utf-8').read()
orig = s
miss = []

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n < count:
        miss.append(old[:80]); return False
    s = s.replace(old, new, count); return True

rep('<div class="head-note">12-14 16:00 점검 · 변동 없음</div>',
    '<div class="head-note">12-15 16:00 점검 · 변동 없음</div>')
rep('<div class="head-note">@뮤즈 12-14 16:00 · 변동 없음</div>',
    '<div class="head-note">@뮤즈 12-15 16:00 · 변동 없음</div>')
rep('(12-13 08:38 확인 · 변동 없음)', '(12-15 16:00 확인 · 변동 없음)')
rep('<li><b>@뮤즈</b> — 12-14 16:00 <b>1372·소비자원·KB 변동 없음</b>(1372 조정 불성립 유지 · 소비자원 대기 10,272번 · KB 1차 진행) · 오늘 16시 점검은 18:53에 요청</li>',
    '<li><b>@뮤즈</b> — <b>12-15 16:00 점검 · 변동 없음</b>(1372 처리완료 유지 · 소비자원 검토중·배정 전 · KB 1차 진행) · 18:53 요청에 방에 확인 답장(#676)</li>')

# 타임라인에 12-15 항목 추가 (12-12 항목 뒤)
anchor = '<span>1372 처리완료(12-03 15:06 답변) · 소비자원 신청서 검토중·배정 전 · KB 1차 진행 중</span></div>\n          </div>'
newitem = anchor + '''
          <div class="tl-item on">
            <div class="d">12-15</div><div class="line"></div>
            <div class="c">16:00 점검 · <b>변동 없음</b><span>1372 처리완료(12-03 15:06 답변) · 소비자원 신청서 검토중·배정 전 · KB 해외이의제기 1차 진행 중 · 16:00 확인</span></div>
          </div>'''
rep(anchor, newitem)

io.open(P, 'w', encoding='utf-8').write(s)
print('changed:', s != orig)
print('missing:', len(miss))
for m in miss: print('  MISS', m)
