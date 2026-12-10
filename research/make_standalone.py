import sys
root=sys.argv[1]
lines=open(f"{root}/index.html",encoding="utf-8").read().split("\n")
end=next(i for i,l in enumerate(lines) if l.strip()=="</style>")
head="\n".join(lines[:end+1]); body="\n".join(lines[end+1:])
data=open(f"{root}/data.js",encoding="utf-8").read().replace("</script", "<" + "\\" + "/script")
tag='<script src="data.js"></script>'
assert body.count(tag)==1
body=body.replace(tag,"<script>\n"+data+"</script>")
out=('<!doctype html>\n<html lang="vi">\n<head>\n<meta charset="utf-8">\n'
     '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
     +head+"\n</head>\n<body>\n"+body+"\n</body>\n</html>\n")
open(f"{root}/deliverables/Luat_Y_te_Dong_Nam_A_standalone.html","w",encoding="utf-8").write(out)
print(len(out))
