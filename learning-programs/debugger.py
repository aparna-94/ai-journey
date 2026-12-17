fhand = open("C:/wamp64/www/ai-journey/learning-programs/mbox-short.txt")
for line in fhand:
    ly = line.rstrip()
    wds = ly.split()
    #guardian
    if len (wds)<3 or wds[0] != "From":
        continue
    print(wds[2])