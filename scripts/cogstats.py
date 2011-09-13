
f = open('prosity.csv')
f.seek(0)
l = f.readlines()
l.pop(0)
keys = ['ids','diag','proid','proidpercent','german','germanpercent','eyes','eyespercent','wasiv','wasip','wasioa','wasipercent']
vals = ['proid','proidpercent','german','germanpercent','eyes','eyespercent','wasiv','wasip','wasioa','wasipercent']
d = {}
for i in keys:
    d[i] = []

for i in arange(size(l,0)):
    s = l[i].split(',')
    s[11] = s[11].strip('\n')
    for j in arange(size(s,0)):
        try:
            d[keys[j]] = append(d[keys[j]],float(s[j]))
        except ValueError:
            if j == 1:
                d[keys[j]] = append(d[keys[j]],s[j])
            else:
                d[keys[j]] = append(d[keys[j]],float(s[j]))

cs = {};
ca = {};
for i in vals:
    cs[i] = []
    ca[i] = []
for i in vals:
    data = d[i][~isnan(d[i])]
    diag = d['diag'][~isnan(d[i])]
    cs[i] = stats.ttest_ind(data[diag == 'c'],data[diag == 's'])
    ca[i] = stats.ttest_ind(data[diag == 'c'],data[diag == 'a'])


    #cs[i] = stats.ttest_ind(d[i][d['diag'] == 'c'],d[i][d['diag'] == 's'])
    #ca[i] = stats.ttest_ind(d[i][d['diag'] == 'c'],d[i][d['diag'] == 'a'])









