-- Leel Roll / BlackMark.lua
-- 블리자드 파티 · 공격대 창에 블랙리스트 표시 (르엘 UI 파티 창은 르엘 UI가 따로 표시해요)

local ADDON, ns = ...
if ns.OFF then return end
local MEDIA = ns.MEDIA
local marks = {}

local function NameOf(unit)
    if not (unit and UnitExists(unit) and UnitIsPlayer(unit)) then return nil end
    local ok, n = pcall(UnitName, unit)
    if not ok or type(n) ~= "string" or (issecretvalue and issecretvalue(n)) then return nil end
    return n
end

local function Mark(frame, unit)
    if not frame or (frame.IsForbidden and frame:IsForbidden()) then return end
    local n = NameOf(unit)
    local on = n and ns.IsBlack and ns.IsBlack(n) or false
    local b = marks[frame]
    if on and not b then
        local ok, t = pcall(frame.CreateTexture, frame, nil, "OVERLAY", nil, 7)
        if not ok or not t then return end
        t:SetTexture(MEDIA .. "roll_ban"); t:SetSize(14, 14); t:SetPoint("TOPRIGHT", -2, -2)
        t:SetVertexColor(1, 0.42, 0.5)
        marks[frame] = t; b = t
    end
    if b then b:SetShown(on and true or false) end
end

local function Frames()
    local out = {}
    for i = 1, 4 do
        local f = _G["PartyMemberFrame" .. i] or (PartyFrame and PartyFrame["MemberFrame" .. i])
        if f then out[#out + 1] = { f, f.unit or ("party" .. i) } end
    end
    for i = 1, 5 do local f = _G["CompactPartyFrameMember" .. i]; if f then out[#out + 1] = { f, f.displayedUnit or f.unit } end end
    for i = 1, 40 do local f = _G["CompactRaidFrame" .. i]; if f then out[#out + 1] = { f, f.displayedUnit or f.unit } end end
    return out
end

function ns.BlackMarkPaint()
    for _, p in ipairs(Frames()) do Mark(p[1], p[2]) end
end

if hooksecurefunc and CompactUnitFrame_UpdateName then
    hooksecurefunc("CompactUnitFrame_UpdateName", function(f) if f then Mark(f, f.displayedUnit or f.unit) end end)
end

local ev = CreateFrame("Frame")
ev:RegisterEvent("GROUP_ROSTER_UPDATE")
ev:RegisterEvent("PLAYER_ENTERING_WORLD")
ev:SetScript("OnEvent", function() C_Timer.After(0.5, ns.BlackMarkPaint) end)
