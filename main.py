import bisect, glob
a, = glob.glob('/input/*')
for line in list(open(a))[2::2]:
    rows = []
    for n in [int(token) for token in line.split()]:
        start = bisect.bisect(rows, n - 1)
        rows[start:start + 1] = n,
    print(len(rows), file=open('/out' + a[3:-2] + 'out', 'a'))