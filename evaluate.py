"""Evaluate the tracker against independent XML reference mappings."""
import argparse
import csv
import json
from pathlib import Path
import xml.etree.ElementTree as ET
from src.preprocessing import read_lines
from src.tracker import track


def evaluate(root, threshold=0.55, include_unchecked=False):
    details, skipped = [], []
    for xml in sorted(Path(root).rglob('*.xml')):
        tree = ET.parse(xml).getroot()
        if tree.tag == 'TEST':
            stem = Path(tree.attrib['FILE']).stem
            pairs = []
            for v in tree.findall('VERSION'):
                n = int(v.attrib['NUMBER'])
                if n == 1:
                    continue
                if v.get('CHECKED') != 'TRUE' and not include_unchecked:
                    skipped.append(f'{xml.name}: version {n} unchecked')
                    continue
                pairs.append((xml.parent / f'{stem}_1.java', xml.parent / f'{stem}_{n}.java', [(int(x.attrib['ORIG']), int(x.attrib['NEW'])) for x in v.findall('LOCATION')]))
        elif tree.tag == 'mappings':
            pairs = [(xml.parent / tree.attrib['old'], xml.parent / tree.attrib['new'], [(int(x.attrib['old']), int(x.attrib['new'])) for x in tree.findall('mapping')])]
        else:
            raise ValueError(f'Unknown XML format: {xml}')
        for old, new, expected in pairs:
            a, b = read_lines(old), read_lines(new)
            predictions = {old_index: r['new'] or [-1] for r in track(a, b, threshold) if r['old'] is not None for old_index in r['old']}
            for i,j in expected:
                if not 1 <= i <= len(a) or not (j == -1 or 1 <= j <= len(b)):
                    raise ValueError(f'Invalid reference {xml}: {i}, {j}')
                pred = predictions.get(i, [])
                details.append(dict(pair=str(xml.relative_to(root)), version=new.name, old=i, expected=j, predicted=','.join(map(str,pred)), correct=j in pred, error='' if j in pred else ('missing' if not pred else 'spurious' if j == -1 else 'eliminated' if pred == [-1] else 'wrong target')))
    if not details:
        raise ValueError('No reference mappings found')
    correct = sum(r['correct'] for r in details)
    return dict(total=len(details),correct=correct,incorrect=len(details)-correct,accuracy=100*correct/len(details),pairs=len({(r['pair'],r['version']) for r in details}),skipped=skipped),details


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--dataset',type=Path,required=True)
    p.add_argument('--threshold',type=float,default=.55)
    p.add_argument('--include-unchecked',action='store_true')
    p.add_argument('--export',type=Path)
    a=p.parse_args()
    if not 0<=a.threshold<=1: p.error('threshold must be between 0 and 1')
    summary,rows=evaluate(a.dataset,a.threshold,a.include_unchecked)
    print(json.dumps(summary,indent=2))
    if a.export:
        a.export.parent.mkdir(parents=True,exist_ok=True)
        with a.export.open('w',newline='',encoding='utf-8') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
        a.export.with_suffix('.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')

if __name__=='__main__': main()
