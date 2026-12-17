# Use the file name mbox-short.txt as the file name
fname = input("Enter file name: ")
fh = open(fname)
count  = 0
tot = 0
for line in fh:
    if not line.startswith("X-DSPAM-Confidence:"):
        continue
    else:
        count += 1
        colonPos = line.find(':')
        subStr = line[colonPos+1:]
        tot += float(subStr)

print("Average spam confidence:", tot/count)
