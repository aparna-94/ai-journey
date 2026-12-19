name = input("Enter file:")
if len(name) < 1:
    name = "mbox-short.txt"
    
lst = dict()
handle = open(name)
for line in handle:
    ly = line.strip()
    wds = ly.split()
    
    if len(wds)<3 or wds[0]!= 'From':
        continue
    
    times = wds[5].split(':')
    lst[times[0]] = lst.get(times[0], 0)+ 1
    
rs = dict(sorted(lst.items()))

for k,v in rs.items():
    print(k,v)