-- Leel Roll / Options.lua
-- 설정 창: 르엘 UI 허브의 「주사위 창」 칸과 같은 항목 (르엘 UI가 없을 때 이 창으로)

local ADDON, ns = ...
if ns.OFF then return end
local L = function(s) return ns.L and ns.L(s) or s end
local C = ns.C
local W, ROW = 460, 30

local function D() return ns.RollDB and ns.RollDB() end
local ITEMS = {
    { t = "head", label = "르엘 주사위" },
    { t = "toggle", label = "르엘 주사위 창", hint = "끄면 게임 기본 창",
      get = function() return D().on end, set = function(v) D().on = v and true or false; if ns.RollApply then ns.RollApply() end end },
    { t = "toggle", label = "토끼 추천", hint = "더 좋은 템 = 입찰 추천 · 못 쓰거나 다른 특성용 = 차비 추천",
      get = function() return D().rec end, set = function(v) D().rec = v and true or false; if ns.RollApply then ns.RollApply() end end },
    { t = "toggle", label = "파티원 착용 보기", hint = "펼친 카드 아래 · 같은 부위에 파티원이 지금 낀 템",
      get = function() return D().gear ~= false end, set = function(v) D().gear = v and true or false; if ns.RollGearChanged then ns.RollGearChanged() end end },
    { t = "seg", label = "내 역할", hint = "추천 기준 · 곰 탱을 할 땐 탱커로",
      options = { { "자동", "auto" }, { "탱커", "tank" }, { "근접", "melee" }, { "원거리", "ranged" }, { "주문", "caster" }, { "힐러", "healer" } },
      get = function() return (ns.GearDB and ns.GearDB().role) or "auto" end,
      set = function(v) if ns.GearSetRole then ns.GearSetRole(v ~= "auto" and v or nil) end; if ns.RollApply then ns.RollApply() end end },
    { t = "toggle", label = "블리자드 획득 알림 숨기기", hint = "르엘 \"획득!\" 알림과 겹쳐서",
      get = function() return D().hideWon ~= false end, set = function(v) D().hideWon = v and true or false; if ns.RollBlizzWon then ns.RollBlizzWon() end end },
    { t = "seg", label = "결과 보드", hint = "고른 뒤 알약 아래로 파티원 숫자",
      options = { { "끔", "off" }, { "마우스 올리면", "mine" }, { "항상 펼치기", "all" } },
      get = function() return D().board or "mine" end, set = function(v) D().board = v; if ns.RollApply then ns.RollApply() end end },
    { t = "seg", label = "주사위 창 · 토끼 단추 크기", options = { { "80%", 80 }, { "90%", 90 }, { "100%", 100 }, { "115%", 115 }, { "130%", 130 } },
      get = function() return D().scale or 100 end, set = function(v) if ns.RollSetScale then ns.RollSetScale(v) end end },
    { t = "toggle", label = "토끼 단추 항상 보이기", hint = "끄면 파티 · 공격대에서만",
      get = function() return D().badgeAlways end, set = function(v) D().badgeAlways = v and true or false; if ns.RollPaintBadge then ns.RollPaintBadge() end end },
    { t = "seg", label = "파티 인사 말풍선", options = { { "끔", "off" }, { "짧게", "short" }, { "전부", "all" } },
      get = function() return D().greet or "all" end, set = function(v) D().greet = v end },
    { t = "toggle", label = "블랙리스트 굴림 알림", hint = "블랙리스트가 입찰 · 차비하면 빨간 띠 (나만 보여요)",
      get = function() return D().blackAlert ~= false end, set = function(v) D().blackAlert = v and true or false end },
    { t = "seg", label = "경고음", options = { { "르엘 경고", "warn" }, { "르엘 종", "chime" }, { "공격대 경보", "ding" }, { "끔", "off" } },
      get = function() return D().blackSound or "warn" end, set = function(v) D().blackSound = v; if ns.RollBlackSound then ns.RollBlackSound() end end },
    { t = "toggle", label = "미니맵 단추 보이기", hint = "르엘 UI가 켜져 있으면 르엘 UI 단추가 대신해요",
      get = function() return ns.db.button ~= false end,
      set = function(v) ns.db.button = v and true or false; local LL = LibStub and LibStub("LeelLauncher-1.0", true); if LL then LL:Update() end end },
    { t = "buttons", list = {
        { "미리 보기", function() if ns.RollTest then ns.RollTest() end end },
        { "기록장", function() if ns.RollLog then ns.RollLog(true) end end },
        { "블랙리스트", function() if ns.BlackOpen then ns.BlackOpen(true) end end },
        { "인사 미리 보기", function() if ns.RollGreetTest then ns.RollGreetTest() end end },
        { "자리 옮기기", function() if ns.RollUnlock then ns.RollUnlock(true) end end },
    } },
}

local win
local function Btn(p, text, on, w)
    local b = CreateFrame("Button", nil, p); b:SetSize(w or 80, 22)
    b.bg = ns.RoundRect(b, 6, on and C.acc or { 0.25, 0.2, 0.19 }, "BACKGROUND")
    b.t = ns.Font(b, 11, on and C.ink or C.tx); b.t:SetPoint("CENTER"); b.t:SetText(L(text))
    b.Set = function(self, v)
        self.bg:SetColor(v and C.acc or { 0.25, 0.2, 0.19 })
        local c = v and C.ink or C.tx; self.t:SetTextColor(c[1], c[2], c[3])
    end
    return b
end

local function Build()
    local f = CreateFrame("Frame", "LeelRollOptions", UIParent)
    f:SetFrameStrata("DIALOG"); f:SetClampedToScreen(true); f:EnableMouse(true); f:SetMovable(true)
    f:RegisterForDrag("LeftButton"); f:SetScript("OnDragStart", f.StartMoving); f:SetScript("OnDragStop", f.StopMovingOrSizing)
    f:SetPoint("CENTER")
    ns.RoundPlate(f, 14, { 0.11, 0.08, 0.075, 0.97 }, C.edge)
    tinsert(UISpecialFrames, "LeelRollOptions")
    local x = CreateFrame("Button", nil, f); x:SetSize(22, 22); x:SetPoint("TOPRIGHT", -8, -8)
    x.t = ns.Font(x, 14, C.acc); x.t:SetPoint("CENTER"); x.t:SetText("x"); x:SetScript("OnClick", function() f:Hide() end)
    local y = -16
    f.rows = {}
    for _, it in ipairs(ITEMS) do
        if it.t == "head" then
            local h = ns.Font(f, 15, C.acc); h:SetPoint("TOPLEFT", 18, y); h:SetText(L(it.label)); y = y - 30
        elseif it.t == "toggle" then
            local b = CreateFrame("Button", nil, f); b:SetPoint("TOPLEFT", 18, y); b:SetSize(W - 36, it.hint and 34 or 22)
            b.box = CreateFrame("Frame", nil, b); b.box:SetSize(16, 16); b.box:SetPoint("TOPLEFT", 0, -2)
            ns.RoundPlate(b.box, 4, { 0.06, 0.05, 0.05 }, C.edge)
            b.ck = ns.Font(b.box, 12, C.acc); b.ck:SetPoint("CENTER"); 
            b.t = ns.Font(b, 12.5); b.t:SetPoint("TOPLEFT", 24, -2); b.t:SetText(L(it.label))
            if it.hint then b.h = ns.Font(b, 10.5, C.tx2); b.h:SetPoint("TOPLEFT", 24, -18); b.h:SetText(L(it.hint)) end
            b.Paint = function() b.ck:SetText(it.get() and "v" or "") end
            b:SetScript("OnClick", function() it.set(not it.get()); b.Paint() end)
            f.rows[#f.rows + 1] = b; y = y - (it.hint and 40 or 28)
        elseif it.t == "seg" then
            local r = CreateFrame("Frame", nil, f); r:SetPoint("TOPLEFT", 18, y); r:SetSize(W - 36, 44)
            r.t = ns.Font(r, 12.5); r.t:SetPoint("TOPLEFT", 0, -2); r.t:SetText(L(it.label))
            r.bs = {}
            local px = 0
            for i, o in ipairs(it.options) do
                local b = Btn(r, o[1], false); b.t:SetText(L(o[1])); b:SetWidth(math.max(44, (b.t:GetStringWidth() or 30) + 16))
                b:SetPoint("TOPLEFT", px, -20); px = px + b:GetWidth() + 4
                b:SetScript("OnClick", function() it.set(o[2]); r.Paint() end)
                r.bs[i] = b
            end
            r.Paint = function() local v = it.get(); for i, o in ipairs(it.options) do r.bs[i]:Set(o[2] == v) end end
            f.rows[#f.rows + 1] = r; y = y - 50
        elseif it.t == "buttons" then
            local px = 18
            for _, e in ipairs(it.list) do
                local b = Btn(f, e[1], false); b:SetWidth(math.max(60, (b.t:GetStringWidth() or 40) + 18)); b:SetPoint("TOPLEFT", px, y - 4)
                b:SetScript("OnClick", e[2]); px = px + b:GetWidth() + 6
            end
            y = y - 36
        end
    end
    f:SetSize(W, -y + 14)
    f.Paint = function() for _, r in ipairs(f.rows) do r.Paint() end end
    f:SetScript("OnShow", f.Paint)
    f:Hide()
    return f
end

function ns.OpenOptions()
    local G = _G.LeelUI
    if G and G.ToggleHub then local ok = pcall(G.ToggleHub, G, "LeelUI_Roll"); if ok then return end end
    if not win then win = Build() end
    win:SetShown(not win:IsShown())
end
