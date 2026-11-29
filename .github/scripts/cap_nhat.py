# Lay du lieu moi tu Google Sheet (qua Apps Script) va nhung vao index.html + data.json
import json, re, sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
assert isinstance(d.get('da'), list)
s = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
open('data.json', 'w', encoding='utf-8').write(s)
html = open('index.html', encoding='utf-8').read()
nhung = s.replace('<', chr(92) + 'u003c').replace(chr(0x2028), chr(92) + 'u2028').replace(chr(0x2029), chr(92) + 'u2029')
moi, n = re.subn(r'/\*DL\*/.*?/\*DL\*/', lambda m: '/*DL*/' + nhung + '/*DL*/', html, count=1, flags=re.S)
assert n == 1
open('index.html', 'w', encoding='utf-8').write(moi)
