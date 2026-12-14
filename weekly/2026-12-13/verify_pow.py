"""Compare a replay directory with the two published reference sets."""
from pathlib import Path
from collections import Counter
import csv, hashlib, json, sys

if not __debug__:
    raise SystemExit("Assertions required")
root, work = map(Path, sys.argv[1:])
old = root/'weekly/2026-11-30-followup'
cert = root/'candidates/pow-three-halves'
modes = ['RN','RZ','RU','RD']


def rows(path):
    with path.open(encoding='ascii', newline='') as f:
        return list(csv.DictReader(f))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


inputs = []
for path in (old/'pow-input.txt', old/'pow-derived-input.txt', old/'target-reference.csv',
             cert/'certificates.json'):
    assert digest(path) == json.loads((path.parent/'SHA256SUMS.json').read_text())[path.name]
    if path.suffix == '.txt':
        inputs.extend(path.read_text().splitlines())
assert len(inputs) == 5726
reference = rows(old/'target-reference.csv')
assert len(reference) == len(inputs)*4
expect = {(x['x_bits'],x['y_bits'],x['mode']):x['reference_bits'] for x in reference}
assert len(expect) == len(reference)
fixed = json.loads((cert/'certificates.json').read_text())['rows']
assert len(fixed) == 644
for row in fixed:
    inputs.append(row['x']+' 3ff8000000000000 cert')
    for m, bits in zip(modes, row['expected'], strict=True):
        expect[row['x'],'3ff8000000000000',m] = bits
assert len(expect) == len(inputs)*4 == 25480
assert (work/'all.txt').read_text().splitlines() == inputs
assert (work/'cert.txt').read_text().splitlines() == inputs[-644:]
prior = {}
failed = set()
for suffix in ('pow','derived'):
    data = rows(old/('latest-'+suffix+'-observations.csv'))
    name = 'latest-'+suffix+'-observations.csv'
    assert digest(old/name) == json.loads((old/'SHA256SUMS.json').read_text())[name]
    failures = [x for x in data if x['match']=='0']
    keys = {(x['x_bits'], x['y_bits']) for x in failures}
    assert len(keys) == (33 if suffix=='pow' else 20)
    assert {(x['x_bits'], x['y_bits'], x['mode']) for x in failures} == {
        (u,v,m) for u,v in keys for m in modes}
    for u,v in keys:
        for m in modes:
            assert expect[u,v,m] == ('7ff0000000000000' if m in ['RN','RU'] else '7fefffffffffffff')
    failed.update(keys)
    prior[suffix] = dict(Counter(x['kind'] for x in data if x['match']=='0'))
assert prior == {'pow':{'supplied':132}, 'derived':{'derived':80}}
out = {}
for build in ('gcc-x86-64','gcc-x86-64-v3','clang-18-x86-64','clang-18-x86-64-v3'):
    summary = {}
    for fault in ('','-b','-r'):
        path = work/(build+fault+'.csv')
        group = inputs[-644:] if fault else inputs
        data = rows(path)
        assert len(data) == len(group)*4
        errors, flags, errnos = Counter(), Counter(), Counter()
        for i, obs in enumerate(data):
            x,y,k = group[i//4].split()
            mode = modes[i%4]
            assert (obs['x_bits'],obs['y_bits'],obs['kind'],obs['mode']) == (x,y,k,mode)
            target = expect[x,y,mode]
            assert obs['oracle']=='certified' and obs['expected_bits']==target
            actual = obs['result_bits']
            if fault=='-b':
                assert int(actual,16) == int(target,16)^1
            elif fault=='-r':
                assert actual == expect[x,y,'RN']
            else:
                assert actual == target
                if (x,y) in failed:
                    assert obs['flags']=='28' and k in ('derived','supplied')
            assert int(obs['match']) == int(actual==target)
            if actual != target:
                errors[mode] += 1
            flags[k+'/0x'+obs['flags']] += 1
            errnos[k+'/'+obs['errno']] += 1
        assert errors == {'':{},'-b':dict.fromkeys(modes,644),
                          '-r':{'RZ':509,'RU':28,'RD':509}}[fault]
        item = dict(sha256=digest(path), observations=len(data), differences=dict(errors))
        if not fault:
            item.update(flag_masks=dict(flags), errno=dict(errnos))
        summary[fault or 'native'] = item
    out[build] = summary
print(json.dumps(out, indent=2, sort_keys=True))
