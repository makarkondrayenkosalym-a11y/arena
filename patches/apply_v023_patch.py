#!/usr/bin/env python3
import json, sys
from pathlib import Path
r=Path(sys.argv[1]).resolve() if len(sys.argv)==2 else None
if r is None or not (r/'gradle.properties').is_file(): raise SystemExit('Usage: apply_v023_patch.py <project-dir>')
p=r/'gradle.properties'; s=p.read_text()
if 'mod_version=0.2.3' in s: print('v0.2.3 patch already applied'); raise SystemExit(0)
if 'mod_version=0.2.2' not in s: raise SystemExit('Expected v0.2.2 source archive')
a=r/'src/main/resources/assets/gladiators/models/item'
ctx=('thirdperson_righthand','thirdperson_lefthand','firstperson_righthand','firstperson_lefthand')
items={n:json.loads((a/f'{n}.json').read_text()) for n in ('bat','machete','sword2','sledgehammer','spear')}
for d in items.values():
 for c in ctx: d['display'][c]['rotation'][1]*=-1
for c in ctx[:2]:
 items['bat']['display'][c]['translation'][1]=2.8
 items['machete']['display'][c]['translation'][1]=2.65
 items['sword2']['display'][c]['translation'][1]=2.65
for c in ctx[2:]:
 items['bat']['display'][c]['translation'][1]=2.7
 items['machete']['display'][c]['translation'][1]=2.6
 items['sword2']['display'][c]['translation'][1]=2.6
for c in ctx[:2]: items['bat']['display'][c]['scale']=[1.18]*3
for c in ctx[2:]: items['bat']['display'][c]['scale']=[1.03]*3
sp=items['spear']
for e in sp['elements']:
 for q in ('from','to'): e[q][1]=round(8+(e[q][1]-8)*1.25,4)
for c in ctx[:2]: sp['display'][c]['scale']=[1.08]*3
for c in ctx[2:]: sp['display'][c]['scale']=[1.0]*3
sp['display']['gui']['scale']=[1.0]*3
sp['display']['fixed']['scale']=[.96]*3
sp['display']['ground']['scale']=[.58]*3
for n,d in items.items(): (a/f'{n}.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
p.write_text(s.replace('mod_version=0.2.2','mod_version=0.2.3'))
v=r/'tools/validate_assets.py'; t=v.read_text()
for old,new in {
 'machete["display"]["firstperson_righthand"]["rotation"][1] > -90':'machete["display"]["firstperson_righthand"]["rotation"][1] > 0',
 'dragon_sword["display"]["firstperson_righthand"]["rotation"][1] > -90':'dragon_sword["display"]["firstperson_righthand"]["rotation"][1] > 0',
 'hammer["display"]["thirdperson_righthand"]["rotation"][1] > 90':'hammer["display"]["thirdperson_righthand"]["rotation"][1] < 0',
 'bat["display"]["firstperson_righthand"]["scale"][0] >= 0.95':'bat["display"]["firstperson_righthand"]["scale"][0] >= 1.0',
 'spear["display"]["firstperson_righthand"]["scale"][0] >= 0.85':'spear["display"]["firstperson_righthand"]["scale"][0] >= 1.0',
 'max(spear_y) - min(spear_y) >= 27.0':'max(spear_y) - min(spear_y) >= 34.0',
 'PASS display: larger Bat/Machete, centered grips, extended Spear, outward yaw, larger F5 boss blade':'PASS display: reversed yaw, lowered grips, larger Bat, longer Spear, unchanged boss pose'
}.items():
 if old not in t: raise SystemExit('Missing expected validator text: '+old)
 t=t.replace(old,new)
anchor='    spear_y = [v for element in spear["elements"] for v in (element["from"][1], element["to"][1])]'
extra=('    assert bat["display"]["firstperson_righthand"]["rotation"][1] > 0\n'
       '    assert bat["display"]["firstperson_lefthand"]["rotation"][1] < 0\n'
       '    assert hammer["display"]["thirdperson_lefthand"]["rotation"][1] > 0\n'
       '    assert bat["display"]["thirdperson_righthand"]["translation"][1] < 3.4\n'
       '    assert machete["display"]["thirdperson_righthand"]["translation"][1] < 3.25\n'
       '    assert dragon_sword["display"]["thirdperson_righthand"]["translation"][1] < 3.25\n'
       '    assert bat["display"]["thirdperson_righthand"]["scale"][0] > 1.12\n')
if anchor not in t: raise SystemExit('Missing spear validator anchor')
t=t.replace(anchor,extra+anchor); v.write_text(t)
print('Applied Gladiators v0.2.3 weapon pose patch')
