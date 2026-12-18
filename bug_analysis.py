"""Trace deleted bug-fix lines through first-parent Git history using LHDiff."""
import argparse
import json
import re
import subprocess
from pathlib import Path
from difflib import SequenceMatcher
from src.tracker import track


def git(repo,*args):
    return subprocess.check_output(['git','-C',str(repo),*args]).decode('utf-8',errors='replace')


def snapshot(repo,commit,path):
    return git(repo,'show',f'{commit}:{path}').splitlines()


def analyze(repo,threshold=.55):
    commits=git(repo,'rev-list','--first-parent','--reverse','HEAD').splitlines()
    output=[]
    for index,fix in enumerate(commits[1:],1):
        message=git(repo,'show','-s','--format=%s',fix).strip()
        if not re.search(r'\b(fix(?:es|ed)?|bugfix|hotfix|resolve[sd]?)\b|closes?\s+#\d+',message,re.I): continue
        parent=commits[index-1]
        # Restrict to modified text source files; renames and merges are limitations.
        paths=git(repo,'diff','--name-only','--diff-filter=M','-z',parent,fix).split('\0')
        for path in filter(None,paths):
            if Path(path).suffix.lower() not in {'.py','.java','.js','.ts','.c','.cpp','.cs','.txt'}: continue
            old,new=snapshot(repo,parent,path),snapshot(repo,fix,path)
            deleted=[i+1 for tag,a,b,_,_ in SequenceMatcher(None,old,new,autojunk=False).get_opcodes() if tag in ('replace','delete') for i in range(a,b) if old[i].strip() and not old[i].lstrip().startswith(('#','//','/*','*'))]
            for line in deleted:
                current={line}; history=[]; candidate=parent
                for k in range(index-1,0,-1):
                    child,prev=commits[k],commits[k-1]
                    changed=git(repo,'diff','--name-only','-z',prev,child,'--',path).strip('\0')
                    if not changed: continue
                    try: before=snapshot(repo,prev,path)
                    except subprocess.CalledProcessError:
                        candidate=child;break
                    after=snapshot(repo,child,path)
                    rows=track(before,after,threshold)
                    predecessors={r['old'] for r in rows if r['old'] is not None and current.intersection(r['new'])}
                    history.append(dict(commit=child,lines=sorted(current),predecessors=sorted(predecessors)))
                    if not predecessors: candidate=child;break
                    # Stop at substantive text changes; continue through moves and exact splits.
                    from src.preprocessing import normalize
                    if normalize(''.join(before[i-1] for i in sorted(predecessors))) != normalize(''.join(after[i-1] for i in sorted(current))):
                        candidate=child;break
                    current=predecessors;candidate=prev
                baseline=git(repo,'blame','--porcelain','-L',f'{line},{line}',parent,'--',path).split()[0]
                output.append(dict(fix=fix,message=message,file=path,line=line,candidate=candidate,baseline=baseline,history=history))
    return output


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('repository',type=Path);p.add_argument('--threshold',type=float,default=.55);p.add_argument('--export',type=Path);a=p.parse_args()
    if not 0<=a.threshold<=1:p.error('threshold must be between 0 and 1')
    rows=analyze(a.repository,a.threshold)
    for r in rows:print(f"{r['message']} | {r['file']}:{r['line']} | candidate {r['candidate'][:12]} | blame {r['baseline'][:12]}")
    if a.export:a.export.parent.mkdir(parents=True,exist_ok=True);a.export.write_text(json.dumps(rows,indent=2),encoding='utf-8')

if __name__=='__main__':main()
