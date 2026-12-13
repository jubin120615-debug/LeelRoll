-- Leel Roll / Compat.lua
-- 르엘 UI(통합판)가 없어도 돌게: 통합판이 주던 공용 부품을 여기서 채워요
--   * 르엘 UI가 켜져 있고 그 안에 주사위 기능이 아직 있으면 → 이 애드온은 쉬어요 (ns.OFF)
--   * 르엘 UI가 켜져 있지만 던전 기능이 빠졌으면 → 언어 · 글꼴을 르엘 UI 것으로 따라가요
--   * 르엘 UI가 없으면 → 혼자 돌아요

local ADDON, ns = ...
local G = _G.LeelUI          -- OptionalDeps: LeelUI 라서 먼저 불러져 있어요

-- 통합판 안에 주사위 기능이 그대로 있으면 겹치지 않게 쉬어요
ns.OFF = (G and G.RollTest) and true or false
ns.LeelUIOn = G ~= nil

ns.MEDIA = "Interface\\AddOns\\" .. ADDON .. "\\media\\"
ns.WHITE = "Interface\\Buttons\\WHITE8X8"
ns.FONT = (G and G.FONT) or STANDARD_TEXT_FONT or "Fonts\\2002.TTF"
ns.NUM = ns.MEDIA .. "BarlowCondensed-ExtraBoldItalic.ttf"
ns.NUM_B = ns.NUM
if G and G.TrackText then ns.TrackText = function(...) return G.TrackText(...) end end

local function Print(msg)
    DEFAULT_CHAT_FRAME:AddMessage("|cfff2b3c2[" .. (ns.L and ns.L("르엘 주사위") or "르엘 주사위") .. "]|r " .. tostring(msg))
end
ns.Print = Print

function ns.IsSecret(v)
    if issecretvalue then
        local ok, res = pcall(issecretvalue, v)
        return ok and res or false
    end
    return false
end
function ns.Try(fn, ...)
    local ok, res = pcall(fn, ...)
    if not ok then return false end
    local ok2, b = pcall(function() return res and true or false end)
    return ok2 and b or false
end

-- 던전 목록: 르엘 지도(LeelMap)가 있으면 그 자료 · 없으면 이 애드온에 든 목록 (DungeonList.lua)
function ns.LD() return _G.LeelMapDungeonData or ns.LDF end

-- 르엘 UI에서 쓰던 자료를 한 번만 가져와요 (원본은 그대로 둬요)
--   이 단독판이 실제로 일할 때만 (르엘 UI가 이 기능을 아직 맡고 있으면 그쪽 자료가 계속 바뀌니까 기다려요)
--   이미 단독판에 자료가 있으면 그대로 두고, 블랙리스트처럼 사람 목록은 없는 사람만 더해요
local function DeepCopy(t)
    if type(t) ~= "table" then return t end
    local o = {}
    for k, v in pairs(t) do o[k] = DeepCopy(v) end
    return o
end
function ns.MigrateFromLeelUI(keys, merge)
    local U = _G.LeelUIDB
    if ns.OFF or type(U) ~= "table" or not ns.db or ns.db.fromLeelUI then return end
    local n = 0
    for _, k in ipairs(keys) do
        local src = U[k]
        if src ~= nil then
            if ns.db[k] == nil then
                ns.db[k] = DeepCopy(src); n = n + 1
            elseif merge and merge[k] and type(src) == "table" and type(ns.db[k]) == "table" then
                for kk, vv in pairs(src) do if ns.db[k][kk] == nil then ns.db[k][kk] = DeepCopy(vv) end end
                n = n + 1
            end
        end
    end
    ns.db.fromLeelUI = time()
    if n > 0 then DEFAULT_CHAT_FRAME:AddMessage("|cfff2b3c2[" .. (ns.TAG or ADDON) .. "]|r 르엘 UI에서 쓰던 자료를 가져왔어요") end
end
ns.TAG = "르엘 주사위"

-- 설정 저장 (LeelRollDB): 파일들이 불러질 때는 아직 없어서 ADDON_LOADED 에서 채워요
local ev = CreateFrame("Frame")
ev:RegisterEvent("ADDON_LOADED")
ev:SetScript("OnEvent", function(self, _, name)
    if name ~= ADDON then return end
    self:UnregisterEvent("ADDON_LOADED")
    LeelRollDB = LeelRollDB or {}
    ns.db = LeelRollDB
    -- 언어: 르엘 UI가 있으면 그쪽 설정을 따라가요
    if G and G.db and G.db.lang then ns.db.lang = G.db.lang end
    ns.MigrateFromLeelUI({ "roll", "rollLog", "black", "gear" }, { black = true })
end)

-- 선입은 Leel Dungeon 몫: 깔려 있으면 그 문(LeelDungeon_Sunip)으로
--   토끼 단추의 선입 보드 · 주사위 카드의 선입 추천 · 공격대 선입 확인이 같이 돼요
local SB = _G.LeelDungeon_Sunip
if not ns.OFF and SB then
    ns.SunipToggle = function(...) return SB.Toggle(...) end
    ns.SunipRollRec = function(...) return SB.RollRec(...) end
    ns.SunipRaidConfirm = function(...) return SB.RaidConfirm(...) end
    ns.SunipRaidGuessOf = function(...) return SB.RaidGuessOf(...) end
    ns.SunipPeek = function(...) return SB.Peek(...) end
    ns.SunipPeekOver = function(...) return SB.PeekOver(...) end
elseif not ns.OFF and SlashCmdList and SlashCmdList.LEELSUNIP then
    ns.SunipToggle = function() SlashCmdList.LEELSUNIP("") end   -- 예전 판 Leel Dungeon
end
