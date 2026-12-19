name = input("Enter file:")
if len(name) < 1:
    name = "mbox-short.txt"
handle = open(name)

counts = dict()
for line in handle:
    ly = line.strip()
    words = ly.split()
    
    if len(words) < 3 or words[0] != 'From':
        continue
    counts[words[1]] = counts.get(words[1],0)+1


largestSender = None
largest = None

for key,value in counts.items():
    if largest is None or value>largest:
        largest = value
        largestSender = key

print(largestSender, largest)
    
    