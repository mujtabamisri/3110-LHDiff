"""Create controlled Git histories with known bug origins and score candidates."""
import json
import tempfile
from pathlib import Path
from bug_analysis import git,analyze


def run():
    results=[]
    for name,good,bad,intermediate,fixed in [
        ('operator','return price * qty','return price - qty',None,'return price * qty'),
        ('comparison','return value >= 0','return value > 0',None,'return value >= 0'),
        ('move','return price * qty','return price - qty','\n    return price - qty','return price * qty'),
        ('rename','return price * qty','return price - qty','return price - quantity','return price * quantity'),
        ('constant','return value + 1','return value + 2',None,'return value + 1')]:
        with tempfile.TemporaryDirectory() as tmp:
            repo=Path(tmp);git(repo,'init','-q');git(repo,'config','user.name','Test');git(repo,'config','user.email','test@example.com')
            def commit(text,message):
                (repo/'app.py').write_text('def calculate(price=1, qty=1, quantity=1, value=1):\n    '+text+'\n',encoding='utf-8');git(repo,'add','app.py');git(repo,'commit','-qm',message);return git(repo,'rev-parse','HEAD').strip()
            commit(good,'Initial implementation');origin=commit(bad,'Change calculation')
            if intermediate:commit(intermediate,'Refactor calculation')
            commit(fixed,'Fix calculation bug')
            rows=analyze(repo);results.append(dict(scenario=name,expected=origin,predictions=rows,lhdiff_correct=any(r['candidate']==origin for r in rows),blame_correct=any(r['baseline']==origin for r in rows)))
    return results

if __name__=='__main__':
    rows=run();p=Path('results/bonus.json');p.parent.mkdir(exist_ok=True);p.write_text(json.dumps(rows,indent=2));print('LHDiff:',sum(r['lhdiff_correct'] for r in rows),'/',len(rows));print('Git blame:',sum(r['blame_correct'] for r in rows),'/',len(rows))
