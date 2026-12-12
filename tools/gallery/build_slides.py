# 갤러리 5장 (영어 먼저 · 한국어 아래) · 848x477
from playwright.sync_api import sync_playwright
from PIL import Image
S = [
 dict(pill="Leel Roll · 르엘 주사위", h="Need, greed or pass —<br>with a <em>bunny tip</em>", ko="템이 나오면 토끼가 골라 줘요",
      sub="A soft roll window that checks the drop against your gear.", subko="나온 템을 내 장비와 비교해 입찰 · 차비를 추천해요.",
      li=[("<b>Need · greed · pass</b> cards, one click","입찰 · 차비 · 포기 카드를 한 번에"),("<b>Bunny tip</b>: better than what you wear?","토끼 추천: 지금 낀 템보다 좋은지"),("<b>Result board</b>: who rolled what, who won","결과 보드: 누가 몇을 굴려 누가 가져갔는지")],
      shot='<div class="shot" style="left:830px;top:70px;width:500px"><img src="roll.png"></div><div class="shot" style="left:1170px;top:560px;width:470px"><img src="board.png"></div>'),
 dict(pill="02 · Roll log · 기록장", h="Every roll,<br><em>kept in a log</em>", ko="지나간 주사위도 다시 보기",
      sub="Up to 300 rolls, grouped by day and zone.", subko="날짜 · 지역별로 300개까지 남겨요.",
      li=[("Filter: <b>all · won · needed</b>","전부 · 내가 얻은 것 · 내가 입찰한 것"),("<b>Hover</b> to see everyone's roll","마우스를 올리면 모두의 숫자"),("<b>Shift+click</b> to link · right-click to blacklist","Shift+클릭 링크 · 오른쪽 클릭 블랙리스트")],
      shot='<div class="shot" style="left:880px;top:60px;width:760px"><img src="log.png"></div>'),
 dict(pill="03 · Blacklist · 블랙리스트", h="Know <em>who just<br>joined your group</em>", ko="같이 하기 싫은 사람, 미리 알려 줘요",
      sub="Your list is only visible to you.", subko="블랙리스트는 나만 보여요.",
      li=[("<b>Alert + sound</b> when they join your party","파티에 들어오면 알림 · 소리"),("Your <b>note</b> and how many times you met","메모와 몇 번째 만남인지"),("<b>Red mark</b> when they need or greed","입찰 · 차비하면 빨간 띠")],
      shot='<div class="shot" style="left:820px;top:60px;width:640px"><img src="black.png"></div><div class="shot" style="left:1090px;top:530px;width:550px"><img src="alert.png"></div>'),
 dict(pill="04 · Add in one click · 넣기", h="Add someone<br><em>from the menu</em>", ko="오른쪽 클릭 한 번으로 넣기",
      sub="Party frames, target, chat names and the roll board.", subko="파티 창 · 대상 · 채팅 이름 · 주사위 보드에서 바로.",
      li=[("<b>Right-click</b> → Add to blacklist","오른쪽 클릭 → 블랙리스트에 넣기"),("Add a <b>reason</b> — or leave it empty","이유는 비워도 돼요"),("Click a line later to <b>edit the reason</b>","줄을 누르면 이유 고치기")],
      shot='<div class="shot" style="left:810px;top:40px;width:620px"><img src="menu.png"><div class="ring" style="left:330px;top:538px;width:180px;height:38px"></div></div><div class="shot" style="left:1160px;top:668px;width:470px"><img src="ask.png"></div>'),
 dict(pill="05 · Settings · 설정", h="Make it<br><em>yours</em>", ko="크기 · 역할 · 알림을 내 마음대로",
      sub="Its own settings window and a minimap button.", subko="따로 설정 창과 미니맵 단추가 있어요.",
      li=[("<b>Role</b> for bunny tips · <b>size 80–130%</b>","토끼 추천 역할 · 창 크기 80–130%"),("<b>Greeting bubble</b> when a party forms","파티 인사 말풍선"),("<b>Alert sounds</b> · move the window anywhere","경고음 · 자리 옮기기")],
      shot='<div class="shot" style="left:930px;top:44px;width:640px"><img src="opts.png"></div>'),
]
CSS = '''*{box-sizing:border-box;margin:0;padding:0}body{background:#000;font-family:"Noto Sans CJK KR",sans-serif}
.s{width:1696px;height:954px;position:relative;overflow:hidden;background:radial-gradient(ellipse at 70% 40%,#2b2220 0%,#161211 60%,#0f0c0b 100%);color:#f6ece8;margin-bottom:10px}
.pill{position:absolute;left:84px;top:110px;padding:6px 20px;border-radius:99px;background:#f2b3c2;color:#3a1c24;font-weight:700;font-size:22px}
h1{position:absolute;left:84px;top:166px;font-size:56px;line-height:1.18;font-weight:800;letter-spacing:-.5px;width:680px}
h1 em{font-style:normal;color:#f2b3c2}
.ko{position:absolute;left:84px;top:310px;font-size:26px;font-weight:700;color:#d9b5bd}
.sub{position:absolute;left:84px;top:366px;font-size:23px;color:#e2d4d0;width:680px}.sub span{display:block;font-size:19px;color:#a99894;margin-top:4px}
ul{position:absolute;left:84px;top:480px;list-style:none;width:680px}
li{font-size:23px;margin-bottom:16px;color:#efe3df;padding-left:34px;position:relative}
li:before{content:"";position:absolute;left:0;top:9px;width:16px;height:16px;border-radius:50%;background:#f2b3c2;box-shadow:0 0 0 4px rgba(242,179,194,.25)}
li b{color:#fff}li span{display:block;font-size:19px;color:#a99894;margin-top:3px}
.foot{position:absolute;left:84px;bottom:42px;display:flex;align-items:center;gap:12px;font-size:22px;color:#f2b3c2;font-weight:700}.foot img{width:38px;height:38px}
.pg{position:absolute;right:60px;bottom:40px;font-size:26px;color:#d99aaa;font-style:italic;font-weight:700}
.shot{position:absolute;border:3px solid #e6a9b8;border-radius:18px;overflow:hidden;box-shadow:0 18px 50px rgba(0,0,0,.6)}.shot img{display:block;width:100%}
.mix{position:absolute;display:flex;align-items:center;gap:12px;font-size:22px;color:#f2b3c2;font-weight:800}
.tag{padding:8px 16px;border-radius:12px;font-weight:700;font-size:21px;white-space:nowrap}.tag i{font-style:normal;font-weight:500;font-size:16px;opacity:.8;margin-left:4px}
.ch{background:#3b2f22;color:#ffd36b;border:2px solid #a8894f}.bz{background:#1d2b44;color:#9cc4ff;border:2px solid #4f74a8}.one{background:#f2b3c2;color:#3a1c24}
.ring{position:absolute;border:3px solid #f2b3c2;border-radius:10px;box-shadow:0 0 14px rgba(242,179,194,.8)}
.rc{border-color:#ffd36b;box-shadow:0 0 14px rgba(255,211,107,.8)}.rb{border-color:#9cc4ff;box-shadow:0 0 14px rgba(156,196,255,.8)}'''
html = '<!DOCTYPE html><html><head><meta charset="utf-8"><style>' + CSS + '</style></head><body>'
for i, d in enumerate(S, 1):
    lis = ''.join(f'<li>{a}<span>{b}</span></li>' for a, b in d['li'])
    html += f'''<div class="s" id="s{i}"><div class="pill">{d["pill"]}</div><h1>{d["h"]}</h1><div class="ko">{d["ko"]}</div>
<div class="sub">{d["sub"]}<span>{d["subko"]}</span></div><ul>{lis}</ul>{d["shot"]}
<div class="foot"><img src="bunny.png">Leel Roll · 르엘 UI</div><div class="pg">{i} / 5</div></div>'''
html += '</body></html>'
open('slides.html', 'w', encoding='utf-8').write(html)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1696, 'height': 954})
    pg.goto('file:///home/claude/leelroll/tools/gallery/slides.html'); pg.wait_for_timeout(500)
    for i in range(1, 6): pg.locator(f'#s{i}').screenshot(path=f'/tmp/sl{i}.png')
    b.close()
ims = []
for i in range(1, 6):
    im = Image.open(f'/tmp/sl{i}.png').resize((848, 477), Image.LANCZOS); im.save(f'LeelRoll_{i}.png'); ims.append(im)
    im.convert('RGB').save(f'/mnt/user-data/outputs/LeelRoll_{i}.jpg', quality=90)
sh = Image.new('RGB', (848, 477 * 5)); [sh.paste(im, (0, 477 * k)) for k, im in enumerate(ims)]; sh.save('/tmp/all.png')
