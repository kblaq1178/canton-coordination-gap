"""Build the offline explorer from authoritative Python research fixtures."""
import csv, json, sys, shutil
from pathlib import Path
root=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root))
from study import fixture
from exact import random_fixture
rows=list(csv.DictReader((root/'exact_summary.csv').open()))
summary=[{k:(v if k=='design' else float(v)) for k,v in r.items()} for r in rows]
graphs={k:[{'edges':e,'unavailable':u} for e,u in (fn(i) for i in range(100))] for k,fn in [('cycle',fixture),('random',random_fixture)]}
data={'summary':summary,'graphs':graphs}
base=root/'docs'
(base/'data.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
html=(base/'template.html').read_text().replace('/*__ENGINE__*/',(base/'engine.js').read_text()).replace('/*__DATA__*/',json.dumps(data,separators=(',',':')))
(base/'index.html').write_text(html)
print('Built self-contained docs/index.html')

research=base/"research"
(research/"figures").mkdir(parents=True,exist_ok=True)
for name in ("ARTICLE.md","exact.py","study.py","sensitivity.py","exact_results.csv","exact_summary.csv","results.csv","sensitivity_results.csv"):
    shutil.copyfile(root/name,research/name)
for p in (root/"figures").glob("*.png"):
    shutil.copyfile(p,research/"figures"/p.name)

# Mirror local evidence and prototype documentation for static site readers.
for folder in ("verification", "daml-experiment"):
    (research/folder).mkdir(exist_ok=True)
for name in ("DAML_VERIFICATION.md", "explorer-results.txt"):
    shutil.copyfile(root/"verification"/name,research/"verification"/name)
for name in ("README.md", "daml.yaml"):
    shutil.copyfile(root/"daml-experiment"/name,research/"daml-experiment"/name)
shutil.copytree(root/"daml-experiment"/"daml",research/"daml-experiment"/"daml",dirs_exist_ok=True)
article=research/"ARTICLE.md"
article.write_text(article.read_text().replace("(docs/index.html)","(../index.html)"), encoding="utf-8")
