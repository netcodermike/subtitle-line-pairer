from math import isfinite

def intervals(values):
    for start,end in values:
        if not all(type(x) in (int,float) and isfinite(x) for x in (start,end)) or not 0 <= start < end:
            raise ValueError('Invalid cue')
    return values

def analyze(data):
    reference = intervals(data['reference'])
    candidate = intervals(data['candidate'])
    available = set(range(len(candidate)))
    pairs, missing = [], []
    for i,(a,b) in enumerate(reference,1):
        overlap = {j:min(b,candidate[j][1])-max(a,candidate[j][0]) for j in available}
        best = max(overlap,key=lambda j:(overlap[j],-j),default=None)
        if best is None or overlap[best] <= 0:
            missing.append(i)
            continue
        available.remove(best)
        pairs.append({'reference':i,'candidate':best+1,'overlapSeconds':round(overlap[best],6)})
    return {'paired':len(pairs),'unmatchedReference':missing,'unmatchedCandidate':[j+1 for j in sorted(available)],'pairs':pairs}

if __name__ == "__main__":
    import json
    from pathlib import Path
    import sys
    try:
        path, = sys.argv[1:]
        result = analyze(json.loads(Path(path).read_text(encoding="utf-8")))
        print(json.dumps(result, ensure_ascii=True, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        sys.exit(2)
