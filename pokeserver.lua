-- pokeserver.lua : serwer TCP w mGBA (Tools -> Scripting -> File -> Load script)
-- Protokół (linie tekstowe):
--   GET                       -> POS grp num x y
--   WARP grp num x y          -> OK
-- ADRESY: ustaw pod swoją grę/wersję (sprawdź w pokefirered / pokeemerald .map/.sym)
local PORT = 8888
local PTR_SB1 = 0x03005008      -- gSaveBlock1Ptr: FireRed US 1.0 (Emerald US: 0x03005D8C)

local function sb1()
  local b = emu:read32(PTR_SB1)
  if b < 0x02000000 or b > 0x0203FFFF then return nil end
  return b
end

local function getPos()
  local b = sb1()
  if not b then return nil end
  local x = emu:read16(b)
  local y = emu:read16(b + 2)
  if x >= 0x8000 then x = x - 0x10000 end
  if y >= 0x8000 then y = y - 0x10000 end
  return emu:read8(b + 4), emu:read8(b + 5), x, y
end

-- Adresy FireRed US 1.0 (BPRE): gMain, gFieldCallback, CB2_LoadMap (+1 = Thumb)
local GMAIN = 0x030030F0          -- gMain.callback2 jest pod GMAIN + 4
local GFIELDCB = 0x03005020
local CB2_LOADMAP = 0x0805671D

local function warp(grp, num, x, y)
  local b = sb1()
  if not b then return false end
  console:log(string.format("Warp: z %d.%d do %d.%d (%d,%d), callback2 przed: %08X",
    emu:read8(b + 4), emu:read8(b + 5), grp, num, x, y, emu:read32(GMAIN + 4)))
  -- cel zapisujemy w SaveBlock1, a potem każemy grze załadować mapę od nowa
  emu:write16(b, x & 0xFFFF)
  emu:write16(b + 2, y & 0xFFFF)
  emu:write8(b + 4, grp)
  emu:write8(b + 5, num)
  emu:write32(GFIELDCB, 0)
  emu:write32(GMAIN + 4, CB2_LOADMAP)
  return true
end

local clients, nextId = {}, 1

local function handle(sock, line)
  if not line:match("^GET") then console:log("Odebrano: " .. line) end
  local cmd, a, b, c, d = line:match("^(%a+)%s*(%-?%d*)%s*(%-?%d*)%s*(%-?%d*)%s*(%-?%d*)")
  if cmd == "GET" then
    local grp, num, x, y = getPos()
    if grp then sock:send(string.format("POS %d %d %d %d\n", grp, num, x, y))
    else sock:send("ERR no_save\n") end
  elseif cmd == "WARP" then
    sock:send(warp(tonumber(a), tonumber(b), tonumber(c), tonumber(d)) and "OK\n" or "ERR\n")
  end
end

local function onReceived(id)
  local sock = clients[id]
  if not sock then return end
  while true do
    local data, err = sock:receive(1024)
    if not data then break end
    for line in data:gmatch("[^\r\n]+") do handle(sock, line) end
  end
end

local function onAccept()
  local sock = server:accept()
  if not sock then return end
  local id = nextId; nextId = nextId + 1
  clients[id] = sock
  sock:add("received", function() onReceived(id) end)
  sock:add("error", function() sock:close(); clients[id] = nil end)
  console:log("Klient połączony: " .. id)
end

server = socket.bind(nil, PORT)
server:add("received", onAccept)
local ok, err = server:listen()
console:log("pokeserver nasłuchuje na porcie " .. PORT)
