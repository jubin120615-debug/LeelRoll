#!/usr/bin/env python3
# Leel Roll 만들기: 르엘 UI(통합판) 소스에서 주사위 기능만 뽑아 단독판을 만들어요
#   python3 tools/build.py [../leelui]
#   * 통합판을 고친 뒤 다시 돌리면 단독판이 따라와요 (손으로 고친 파일은 tools/src/ 에)
#   * 넣는 것: 주사위 창 · 결과 보드 · 토끼 추천(장비 비교 판정만) · 기록장 · 블랙리스트 · 인사 말풍선
import os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
SRC = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(OUT, '..', 'leelui'))
ADDON = 'LeelRoll'


def rd(p):
    return open(os.path.join(SRC, p), encoding='utf-8').read()


def wr(p, s):
    with open(os.path.join(OUT, p), 'w', encoding='utf-8', newline='\n') as f:
        f.write(s)


def sub(s, old, new, count=1, name=''):
    n = s.count(old)
    if n != count:
        raise SystemExit(f'[{name}] 찾는 글이 {count}번이 아니라 {n}번: {old[:80]!r}')
    return s.replace(old, new)


def between(s, start, end, name=''):
    a = s.find(start)
    if a < 0:
        raise SystemExit(f'[{name}] 시작을 못 찾음: {start[:60]!r}')
    b = s.find(end, a + len(start))
    if b < 0:
        raise SystemExit(f'[{name}] 끝을 못 찾음: {end[:60]!r}')
    return s[a:b]


def guard(s, name):
    # 파일 맨 위 `local ..., ns = ...` 바로 뒤에: 통합판이 던전 기능을 갖고 있으면 쉬기
    m = re.search(r'^local [^\n]*ns = \.\.\.\n', s, re.M)
    if not m:
        raise SystemExit(f'[{name}] ns 줄을 못 찾음')
    return s[:m.end()] + 'if ns.OFF then return end\n' + s[m.end():]


def common(s, name):
    s = s.replace('_G.LeelMapDungeonData', 'ns.LD()')
    s = s.replace('"Interface\\\\AddOns\\\\LeelUI\\\\media\\\\"', f'"Interface\\\\AddOns\\\\{ADDON}\\\\media\\\\"')
    s = re.sub(r'^-- LeelUI / ', f'-- {ADDON} / (르엘 UI에서 자동으로 옮김 · tools/build.py) ', s, count=1, flags=re.M)
    return guard(s, name)


files = {}

# ---------------------------------------------------------------- 공용 부품
loc = rd('Locale.lua')
loc = sub(loc, 'local v = ns.db and ns.db.lang', 'local v = (_G.LeelUI and _G.LeelUI.db and _G.LeelUI.db.lang) or (ns.db and ns.db.lang)', name='Locale')
loc = sub(loc, 'local KFONT = "Interface\\\\AddOns\\\\LeelUI\\\\media\\\\fonts\\\\NanumGothic.ttf"',
          f'local KFONT = "Interface\\\\AddOns\\\\{ADDON}\\\\media\\\\fonts\\\\NanumGothic.ttf"', name='Locale')
loc = sub(loc, 'return f and (f:find("LeelUI[\\\\/]media[\\\\/]fonts") ~= nil)',
          f'return f and (f:find("LeelUI[\\\\/]media[\\\\/]fonts") ~= nil or f:find("{ADDON}[\\\\/]media[\\\\/]fonts") ~= nil)', name='Locale')
loc = loc[:loc.index('-- /leel lang en')]          # /leel 명령 · 통합판 안내는 빼요 (/르엘던전 lang)
files['Locale.lua'] = common(loc, 'Locale')

wd = rd('Widgets.lua')
wd = wd[:wd.index('-- 마우스 툴팁 (C안)')]   # 툴팁 겉모양 바꾸기는 통합판 몫이라 빼요 (단독판은 툴팁을 건드리지 않아요)
files['Widgets.lua'] = common(wd, 'Widgets')

# 장비 비교 판정 (토끼 추천): Gear.lua 앞부분 (툴팁 줄 · 말풍선 · /장비 명령은 빼요)
gear = rd('Gear.lua')
eng = gear[:gear.index('-- 보여 주기: 툴팁 줄')]
eng = sub(eng, 'local _, ns = ...\n', 'local _, ns = ...\n', name='Gear')
eng = re.sub(r'^-- LeelUI / Gear.lua.*?\n', '-- Leel Roll / Gear.lua (르엘 UI Gear.lua 에서 판정 엔진만 옮김 · 툴팁은 건드리지 않아요 · tools/build.py)\n', eng, count=1, flags=re.M)
eng += """
-- 장비 · 특성을 바꾸면 다시 계산
local ev = CreateFrame("Frame")
ev:RegisterEvent("PLAYER_EQUIPMENT_CHANGED")
ev:RegisterEvent("CHARACTER_POINTS_CHANGED")
for _, e in ipairs({ "PLAYER_LOGIN", "PLAYER_TALENT_UPDATE", "ACTIVE_TALENT_GROUP_CHANGED", "PLAYER_SPECIALIZATION_CHANGED", "TRAIT_CONFIG_UPDATED", "PLAYER_LEVEL_UP" }) do
    pcall(ev.RegisterEvent, ev, e)
end
ev:SetScript("OnEvent", function(_, e)
    if e == "PLAYER_LOGIN" and ns.db then DB() end
    wipe(cache); wCache = nil; ns.GearRoleForget()
end)
function ns.GearSetRole(r)
    DB().role = r; wipe(cache); wCache = nil
    print(ns.L("|cfff2b3c2[르엘 주사위]|r ") .. ns.L("이제 " .. (r and ROLE_NAME[r] or ("자동 (" .. (ROLE_NAME[GuessRole()] or "") .. ")")) .. " 기준으로 추천해요."))
end
"""
files['Gear.lua'] = common(eng, 'Gear')

# 주사위 창
rl = common(rd('Roll.lua'), 'Roll')
N = 'Roll'
rl = sub(rl, '''    { tex = "roll_sub_gear", tip = "설정 (허브)", run = function()
        if ns.ToggleHub then ns:ToggleHub("LeelUI_Roll") elseif SlashCmdList.LEELUI then SlashCmdList.LEELUI("") end
    end },
}''', '''    { tex = "roll_sub_gear", tip = "설정", run = function() if ns.OpenOptions then ns.OpenOptions() end end },
}
-- 선입 보드는 Leel Dungeon 이 있을 때만
if not ns.SunipToggle then table.remove(FAN, 1) end''', name=N)
files['Roll.lua'] = rl

# ---------------------------------------------------------------- 손으로 만든 파일
for f in ('Compat.lua', 'Options.lua', 'Launcher.lua', 'BlackMark.lua'):
    files[f] = open(os.path.join(HERE, 'src', f), encoding='utf-8').read()

# ---------------------------------------------------------------- 영어 번역: 이 애드온 글에 쓰인 것만
alltxt = '\n'.join(files.values())
HAN = re.compile(r'[가-힣]{2,}')
E, P, F = [], [], []
STR = r'"((?:[^"\\]|\\.)*)"'
for fn in sorted(os.listdir(SRC)):
    if not (fn.startswith('Locale_en') and fn.endswith('.lua')):
        continue
    for line in open(os.path.join(SRC, fn), encoding='utf-8'):
        for k, v in re.findall(r'\bE\[' + STR + r'\]\s*=\s*' + STR, line):
            if f'"{k}"' in alltxt or (len(k) > 3 and k in alltxt):
                E.append(f'E["{k}"] = "{v}"')
        for k, v in re.findall(r'\bF\[' + STR + r'\]\s*=\s*' + STR, line):
            if k in alltxt:
                F.append(f'F["{k}"] = "{v}"')
        m = re.match(r'\s*P\[#P \+ 1\] = \{ ' + STR + r', ' + STR + r' \}', line)
        if m:
            runs = HAN.findall(m.group(1))
            if runs and all(r in alltxt for r in runs):
                P.append(line.strip())
en = ('-- Leel Dungeon / Locale_en.lua (르엘 UI 영어 번역에서 이 애드온 글만 · tools/build.py)\nlocal _, ns = ...\n'
      'local E, P, F = ns.EN, ns.EN_PAT, ns.EN_FRAG\n'
      + '\n'.join(dict.fromkeys(E)) + '\n' + '\n'.join(dict.fromkeys(F)) + '\n' + '\n'.join(dict.fromkeys(P)) + '\n'
      + 'E["르엘 주사위"] = "Leel Roll"; E["입찰 · 차비 · 토끼 추천 주사위 창"] = "Need · greed · bunny tips loot roll window"\n'
      + 'E["주사위 기록장"] = "Roll log"; E["르엘 주사위 창"] = "Leel roll window"; E["끄면 게임 기본 창"] = "Off = default game frame"\n'
      + 'E["토끼 추천"] = "Bunny tips"; E["파티원 착용 보기"] = "Show party gear"; E["내 역할"] = "My role"; E["추천 기준 · 곰 탱을 할 땐 탱커로"] = "Used for tips · pick tank for bear tanking"\n'
      + 'E["자동"] = "Auto"; E["탱커"] = "Tank"; E["근접"] = "Melee"; E["원거리"] = "Ranged"; E["주문"] = "Caster"; E["힐러"] = "Healer"\n'
      + 'E["결과 보드"] = "Result board"; E["끔"] = "Off"; E["마우스 올리면"] = "On hover"; E["항상 펼치기"] = "Always open"; E["짧게"] = "Short"; E["전부"] = "All"\n'
      + 'E["주사위 창 · 토끼 단추 크기"] = "Roll window · bunny button size"; E["토끼 단추 항상 보이기"] = "Always show bunny button"; E["끄면 파티 · 공격대에서만"] = "Off = only in party / raid"\n'
      + 'E["파티 인사 말풍선"] = "Party greeting bubble"; E["블랙리스트 굴림 알림"] = "Blacklist roll alert"; E["경고음"] = "Alert sound"\n'
      + 'E["르엘 경고"] = "Leel alert"; E["르엘 종"] = "Leel chime"; E["공격대 경보"] = "Raid warning"; E["블리자드 획득 알림 숨기기"] = "Hide Blizzard loot-won alert"\n'
      + 'E["미리 보기"] = "Preview"; E["기록장"] = "Log"; E["블랙리스트"] = "Blacklist"; E["인사 미리 보기"] = "Preview greeting"; E["자리 옮기기"] = "Move"\n'
      + 'E["열기"] = "Open"; E["설정"] = "Settings"; E["미니맵 단추 보이기"] = "Show minimap button"\n'
      + 'E["르엘 UI가 켜져 있으면 르엘 UI 단추가 대신해요"] = "When LeelUI is on, its button is used instead"\n'
      + 'E["미니맵 단추를 숨겼어요"] = "Minimap button hidden"; E["미니맵 단추를 보여요"] = "Minimap button shown"\n'
)
files['Locale_en.lua'] = guard(en, 'Locale_en')

# ---------------------------------------------------------------- 쓰기
for name, s in files.items():
    wr(name, s)

# 그림: 이 애드온 파일에 쓰인 것만 media 로
media_out = os.path.join(OUT, 'media')
os.makedirs(os.path.join(media_out, 'fonts'), exist_ok=True)
used = set(re.findall(r'MEDIA\s*\.\.\s*"([A-Za-z0-9_]+)"', alltxt)) | set(re.findall(r'M2\s*\.\.\s*"([A-Za-z0-9_]+)"', alltxt))
used.discard('lsa_'); used.discard('roll_face_')
# 글자로만 적힌 그림 · 소리 (tex = "roll_sub_log" 꼴)
used |= set(re.findall(r'"((?:roll|pet|fx)_[a-z_]+)"', alltxt)) - {'roll_face_'}
used |= {f[:-4] for f in os.listdir(os.path.join(SRC, 'media')) if f.startswith('roll_face_')}
for snd in re.findall(r'"([a-z_]+\.ogg)"', alltxt):
    shutil.copy(os.path.join(SRC, 'media', snd), os.path.join(media_out, snd))
used |= {'circle', 'bunny'}
srcmedia = os.path.join(HERE, 'src', 'media')   # 단독판만 쓰는 그림 (아이콘 · 단추)
for f in os.listdir(srcmedia):
    shutil.copy(os.path.join(srcmedia, f), os.path.join(media_out, f))
    used.discard(f[:-4])
missing = []
for n in sorted(used):
    p = os.path.join(SRC, 'media', n + '.tga')
    if os.path.exists(p):
        shutil.copy(p, os.path.join(media_out, n + '.tga'))
    else:
        missing.append(n)
for f in ('BarlowCondensed-ExtraBoldItalic.ttf', 'OFL-BarlowCondensed.txt'):
    shutil.copy(os.path.join(SRC, 'media', f), os.path.join(media_out, f))
for f in ('NanumGothic.ttf', 'OFL-fonts.txt'):
    shutil.copy(os.path.join(SRC, 'media', 'fonts', f), os.path.join(media_out, 'fonts', f))
shutil.copy(os.path.join(SRC, 'LICENSE-WoWSims.txt'), os.path.join(OUT, 'LICENSE-WoWSims.txt'))
print('파일', len(files), '· 번역', len(E), len(F), len(P), '· 그림', len(used) - len(missing), '· 없는 그림', missing)
