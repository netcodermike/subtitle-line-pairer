from math import isfinite
from decimal import Decimal

def intervals(values):
    if not isinstance(values, list):
        raise ValueError('Cue tracks must be arrays')
    parsed = []
    for cue in values:
        if not isinstance(cue, list) or len(cue) != 2:
            raise ValueError('Each cue needs a start and end')
        start, end = cue
        if not all(type(x) in (int,float) and isfinite(x) for x in (start,end)) or not 0 <= start < end:
            raise ValueError('Invalid cue')
        parsed.append((Decimal(str(start)), Decimal(str(end))))
    return parsed

def analyze(data):
    reference = intervals(data['reference'])
    candidate = intervals(data['candidate'])
    minimum = data.get('minimumOverlapSeconds', 0)
    if type(minimum) not in (int, float) or not isfinite(minimum) or minimum < 0:
        raise ValueError('minimumOverlapSeconds must be a nonnegative number')
    minimum = Decimal(str(minimum))
    available = set(range(len(candidate)))
    pairs, missing = [], []
    for i,(a,b) in enumerate(reference,1):
        overlap = {j:min(b,candidate[j][1])-max(a,candidate[j][0]) for j in available}
        best = max(overlap,key=lambda j:(overlap[j],-j),default=None)
        if best is None or overlap[best] <= 0 or overlap[best] < minimum:
            missing.append(i)
            continue
        available.remove(best)
        pairs.append({'reference':i,'candidate':best+1,'overlapSeconds':round(float(overlap[best]),6)})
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
