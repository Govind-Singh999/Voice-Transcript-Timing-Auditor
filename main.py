"""Measure gaps, overlapping intervals and speech coverage in fictional timestamped voice transcripts; no audio processing or personal data required."""
def run(rows):
    if not isinstance(rows,list): raise ValueError('expected list')
    intervals=[]
    for row in rows:
        if not isinstance(row,dict) or set(row)!={'start_ms','end_ms'}: raise ValueError('schema')
        a,b=row['start_ms'],row['end_ms']
        if type(a) is not int or type(b) is not int or not 0<=a<b: raise ValueError('interval')
        intervals.append((a,b))
    end=covered=gaps=overlap=0
    for a,b in sorted(intervals):
        gaps+=max(0,a-end); overlap+=max(0,min(end,b)-a); covered+=max(0,b-max(a,end)); end=max(end,b)
    return {'segments':len(intervals),'covered_ms':covered,'gap_ms':gaps,'overlap_ms':overlap,'duration_ms':end}


if __name__ == '__main__':
    import argparse,json
    from pathlib import Path
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    try:
        if not args.input.is_file(): raise ValueError('regular file required')
        with args.input.open('rb') as f: raw=f.read(2000001)
        if len(raw)>2000000: raise ValueError('input too large')
        print(json.dumps(run(json.loads(raw)),indent=2,allow_nan=False))
    except (ValueError,TypeError,KeyError,OverflowError,RecursionError,OSError) as exc:
        parser.exit(2,f'Invalid input: {type(exc).__name__}\n')
