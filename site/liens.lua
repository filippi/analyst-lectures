-- Les liens restent navigables dans les Markdown sur GitHub comme dans les HTML.
function Link(link)
  if link.target:match("^%a[%w+.-]*:") or link.target:match("^//") then return end
  local path, tail = link.target:match("^([^?#]*)(.*)$")
  -- Une édition partielle peut désigner explicitement la source française.
  for code in os.getenv("COURSE_LANGS"):gmatch("%S+") do
    path = path:gsub("/" .. code:upper() .. "/", "/" .. code .. "/")
  end
  link.target = path:gsub("%.md$", ".html") .. tail
  return link
end
