-- Verwijdert <details class="gm-only"> ... </details> uit de PUBLIEKE build (spelers-editie).
-- GM-tekst blijft in de bronbestanden (privé), maar komt niet in docs/ of search.json.
local function count(s, pat)
  local n = 0
  for _ in s:gmatch(pat) do n = n + 1 end
  return n
end

local function raw_text(el)
  if el.t == "RawBlock" and el.format:match("html") then return el.text end
  local txt = ""
  if el.t == "Para" or el.t == "Plain" then
    for _, i in ipairs(el.content) do
      if i.t == "RawInline" and i.format:match("html") then txt = txt .. i.text end
    end
  end
  return txt
end

-- plain <details> zonder class: kijk of de samenvatting (volgende blokken) met "GM" begint
local function summary_starts_with_gm(blocks, i)
  local acc = ""
  for k = i + 1, math.min(i + 3, #blocks) do
    acc = acc .. " " .. pandoc.utils.stringify(blocks[k])
  end
  return acc:match("^%s*[Gg][Mm][ %-:]") ~= nil
end

function Blocks(blocks)
  local out, depth = {}, 0
  for i, b in ipairs(blocks) do
    local t = raw_text(b)
    if depth == 0 then
      if t:match('<details[^>]*class="[^"]*gm%-only')
         or t:match('<details[^>]*>%s*<summary>%s*[Gg][Mm][ %-:]')
         or (t:match('^%s*<details[^>]*>%s*$') and summary_starts_with_gm(blocks, i)) then
        depth = count(t, "<details") - count(t, "</details>")
        if depth < 0 then depth = 0 end
      else
        table.insert(out, b)
      end
    else
      depth = depth + count(t, "<details") - count(t, "</details>")
      if depth < 0 then depth = 0 end
    end
  end
  return out
end
