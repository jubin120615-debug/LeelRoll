-- Leel Roll / Launcher.lua
-- 미니맵 단추 (LeelLauncher-1.0 · 르엘 단독판끼리 단추 하나): 왼쪽 = 주사위 기록장 · 오른쪽 = 설정
--   르엘 UI(통합판)가 켜져 있으면 단추는 르엘 UI 쪽이 맡아요 (LeelLauncher 가 알아서 안 만들어요)

local ADDON, ns = ...
if ns.OFF then return end
local L = function(s) return ns.L and ns.L(s) or s end
local MEDIA = ns.MEDIA

-- 주사위 기록장: Leel Dungeon 이 있으면 그 창의 「주사위 기록」 탭으로 붙어요
local tabbed = false
if _G.LeelDungeon_AddTab then
    tabbed = _G.LeelDungeon_AddTab({ id = "rolllog", label = L("주사위 기록"), frame = function()
        if ns.RollLog then ns.RollLog(true) end
        return _G.LeelUI_RollLog
    end }) and true or false
end
function ns.OpenLog()
    if tabbed and _G.LeelDungeon_Open then _G.LeelDungeon_Open("rolllog")
    elseif ns.RollLog then ns.RollLog(true) end
end

local ev = CreateFrame("Frame")
ev:RegisterEvent("PLAYER_LOGIN")
ev:SetScript("OnEvent", function()
    local db = ns.db; if not db then return end
    db.minimap = db.minimap or { hide = false, minimapPos = 180 }
    local LL = LibStub and LibStub("LeelLauncher-1.0", true)
    if not LL then return end
    LL:Register({
        id = "LeelRoll", title = "Leel Roll",
        icon = MEDIA .. "icon", groupIcon = MEDIA .. "leel", circle = MEDIA .. "circle", pill = MEDIA .. "pill22",
        db = db.minimap,
        T = L,
        desc = function() return L("입찰 · 차비 · 토끼 추천 주사위 창") end,
        state = function() return ns.RollDB and ns.RollDB().on ~= false end,
        wantButton = function() return db.button ~= false end,
        tipLeft = function() return L("주사위 기록장") end,
        tipRight = function() return L("설정") end,
        onLeft = function() ns.OpenLog() end,
        onRight = function() if ns.OpenOptions then ns.OpenOptions() end end,
    })
end)
