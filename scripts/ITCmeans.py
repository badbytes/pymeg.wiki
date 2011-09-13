ws1=times > 50
we1=times < 75
ws2=times > 200
we2=times < 450

ca1 = mean(d['data'][0,15,ws1*we1]);ca2 = mean(d['data'][0,15,ws2*we2])

ad = {'win1': [],'win2': []}
side = d['sideofstim'] == 'L'
for i in d['data'][side]:
    ad['win1'] = append(ad['win1'],mean(i[15,ws1*we1]))
    ad['win2'] = append(ad['win2'],mean(i[15,ws2*we2]))

ad = {'win1': [],'win2': [],'id':[]}; cnt=0
side = d['sideofstim'] == 'R'
for i in d['data'][side]:
    ad['win1'] = append(ad['win1'],mean(i[15,ws1*we1]))
    ad['win2'] = append(ad['win2'],mean(i[15,ws2*we2]))
    ad['id'] = append(ad['id'],d['filenames'][side][cnt]);cnt=cnt+1

for i in ad['win2']:
    print i
