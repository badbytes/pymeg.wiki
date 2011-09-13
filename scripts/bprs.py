'bprs parse

f = open('BPRS.csv')
d = f.readlines()
for i in d:
    if i.split(',')[0].strip('"') == 'vid':
        print i.split(',')[3]

r = {}
for i in d:
    for j in arange(285):
        if i == i.split(',')[0].strip('"')
        r[i] = append(r[i]
