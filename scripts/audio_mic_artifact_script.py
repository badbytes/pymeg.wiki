
import os
from pdf2py import pdf
from meg import filtfilt
from numpy import squeeze,array
def run():
    ti = 1293900000 #jan 2011
    ti = 263300000

    d = os.listdir('/home/danc/tmp')
    d = os.listdir('/media/DROBO2/backups/4D_data/raw_data')
    #for i in d:
    ddict = {}
    n = os.walk('/home/danc/tmp2/2TB/4D_exported/sad/')
    n = os.walk('/media/DROBO2/backups/4D_data/raw_data/')
    datafn = 'c,rfhp0.1Hz'
    datafn = 'c,rfDC'
    ch = 'MCyA'
    while True:
        try:
            l = n.next()
            ct = os.stat(l[0])[-1]
            #print l,ct,n
            try:
                if ct > ti and l[2].index(datafn):
                    #print l[0]
                    p = pdf.read(l[0]+'/'+datafn)
                    p.data.setchannellabels([ch])
                    p.data.getdata(0,5000)
                    x = p.data.data_block#[1500::]
                    xf=filtfilt.calc(x,p.data.srate,Wn=[59.,61.],order=2,band='stop')
                    xf=filtfilt.calc(xf,p.data.srate,Wn=[170.,190.],order=2,band='stop')
                    xff = filtfilt.calc(xf,p.data.srate,Wn=[1],order=2,band='high')
                    x = p.data.session
                    print 'SES',x
                    try:
                        date = x.split('%')[2][:2]+x.split('%')[0]+x.split('%')[1]
                    except IndexError:
                        try:
                            date = x.split('@-')[2][:2]+x.split('@-')[0]+x.split('@-')[1]
                        except IndexError:
                            break
                    id = date+'.'+p.data.pid+'.'+p.data.scan+'.'+p.data.session+'.'+p.data.run
                    ddict[id] = xff[500:2000]
                    print l[0]#,xff
            except ValueError:
                pass
        except StopIteration:
            break
    s = ddict.keys()
    s.sort()
    a = []
    for i in s:
        a.append(ddict[i])
    a = squeeze(array(a))
    return ddict, a,s

if __name__ == '__main__':
    run()

    #s=d.keys()
    #s.sort()
    a = []
    for i in s:
        a.append(d[i])

    a = squeeze(array(a))
    megplot.display(a.T,labels=s)

