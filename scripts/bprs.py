'bprs parse

f = open('BPRS.csv')
d = f.readlines()
cnt = 0
r = {}
for i in d:
    if i.split(',')[0].strip('"') == 'vid':
        cat = i.split(',')[3]
        r[cat] = {}
    if i.split(',')[0].strip('"') != 'vid':
        
        id = int(i.split(',')[0].strip('"'))
        r[cat][srt(id)+'delta'] = append(
        

r = {}
for i in d:
    if i == i.split(',')[0].strip('"') == 
        r[i] = append(r[i]
        
        
        
        
f = open('BPRS.csv')
fw = open('BPRS_spread.cvs')
d = f.readlines()
for i in d:
    if i.split(',')[0].strip('"') == 'vid':
        cat = i.split(',')[3]
        
        
        
f = open('diag.csv')
diag = f.readlines()
ids = array([],dtype=int)
for i in diag:
    ids = append(ids,int(i.split(',')[0]))
