import bisect, glob
a,=glob.glob('/input/*')
for line in [*open(a)][2::2]:
    rows = []
    for value in [int(token) for token in line.split()]:
        start = bisect.bisect(rows, value - 1)
        rows[start:start + 1] = value,
    print(len(rows), file=open('/out'+a[3:-2]+'out','a'))