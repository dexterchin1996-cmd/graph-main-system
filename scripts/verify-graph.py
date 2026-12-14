#!/usr/bin/env python3
import argparse,json,pathlib,sys
ap=argparse.ArgumentParser();ap.add_argument('--graph',default='./graph');a=ap.parse_args();b=pathlib.Path(a.graph);errs=[]
def load(n):
 p=b/n
 return json.loads(p.read_text()) if p.exists() else errs.append('missing '+n) or {}
g,ly,ru,en=load('graph.json'),load('layers.json'),load('edge-rules.json'),load('node-entry.json')
nodes=g.get('nodes',[]) if isinstance(g,dict) else [];edges=g.get('edges',[]) if isinstance(g,dict) else [];ids=set()
for n in nodes:
 if not n.get('id') or not n.get('name'):errs.append(f"bad node {n}")
 if n.get('id') in ids:errs.append('dup '+str(n.get('id')))
 ids.add(n.get('id'))
for e in edges:
 if e.get('from') not in ids or e.get('to') not in ids or not e.get('rel'):errs.append(f"bad edge {e}")
print(f"nodes={len(nodes)} edges={len(edges)} layers={len(ly)}")
[print('FAIL:',x) for x in errs];print('RESULT:','FAIL' if errs else 'PASS');sys.exit(1 if errs else 0)
