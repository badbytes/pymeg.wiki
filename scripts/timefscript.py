from meg import makesine, timef
from numpy import *
from gui.gtk import filechooser
from pdf2py import pdf
from scipy.linalg import norm

num = 1000
srate = 678
freq = 40
s = makesine.create(num,srate,freq)[:,0]
nse = array([random.randn(num)]).T
sn = s+(nse[:,0]/2)




t.calc(s,frames=num,srate=srate,trials=1,cycles=[3,.5],freqrange=[2,30])



fn = ['/opt/msw_danc/data/spartan_data0/SAD-1139/ContAud/01%05%11@11:19/1/c,rfhp0.1Hz,o,d2']#['/opt/msw_danc/data/spartan_data0/SAD-1139/SAD-Cont40/12%20%10@13:19/1/c,rfhp0.1Hz']

p = pdf.read(fn[0])
p.data.setchannels('meg')
p.data.getdata(0, p.data.pnts_in_file)

#------------Python Epoching and Averaging------------
trig = pdf.read(fn[0])
trig.data.setchannels('trig')
trig.data.getdata(0, trig.data.pnts_in_file)
from meg import trigger
uvals,nzind,nz=trigger.vals(trig.data.data_block)
uvals = array([uvals[0]]) #4176
ind=trigger.ind(uvals, nzind,nz)
win = ind[1] - ind[0]
#lastpnt = i[-1] + win + 1
#triggerind = trig.data.channels.labellist.index('TRIGGER')
#numofepochs = (lastpnt - i[0])/win
z = zeros((win,len(ind),p.data.numofchannels))
for j in range(0,win):
    z[j] = p.data.data_block[ind+j]
epoched = z
#epoched = p.data.data_block[ind[0]:lastpnt].reshape((win,numofepochs,1),order='F')
avg = mean(epoched,axis=1)
avg = avg-avg[0] #dc offset
peakind = (mean(avg,axis=1)).argmax()
a = avg[peakind]
#-----------------------------------------------------------

avg = pdf.read('/opt/msw_danc/data/spartan_data0/SAD-1132b/SAD-Cont40/12%20%10@13:19/1/e,rfhp0.1Hz,baha001-1LR40,oSelection')
avg.data.setchannels('meg')
avg.data.getdata(0, avg.data.pnts_in_file)
a = avg.data.data_block[10]

ap = dot(p.data.data_block, a/norm(a))
trials = p.data.numofepochs
frames = p.data.data_block.shape[0]/p.data.numofepochs
srate = 1/p.hdr.header_data.sample_period
t = timef.initialize()
t.calc(ap, frames=frames, trials=trials, srate=srate,freqrange=[20.0, 90],cycles=[10,.5],timesout=100)


frames=num
trials=1
t.calc(sn, frames=frames, trials=trials, srate=srate,freqrange=[3.0, 50],cycles=[30,.5],timesout=num)

from meg import nearest
n = nearest.nearest(t.freqs,40);a = (angle(t.Ptrials[n].T));c = (cos(a)*pi)[:,0]
T = t.timevect[1]
f = fftmeg.calc(c,1000/T)

from meg import peaksandvalleys
n = nearest.nearest(t.freqs,40); peaks,valleys = peaksandvalleys.detect(t.Ptrials[n].T)
pt = t.timevals[peaks];
ptr = roll(pt,1);
ptr[0] = ptr[1];
f = 1000/(pt - ptr)
f[0] = 0

time = t.timevals
ind = []
for i in range(0,len(time)):
    #print time[i]
    if i == 0:
        #print 'y'
        z = time[i]
    else:
        #print 'z',z,'time',time[i]
        if time[i] == z:
            #print time[i]
            #time = delete(time,i)
            ind.append(i)
        z = time[i]

v = [t.timevals,t.timevect,t.timeindices]
w = [t.Plog, t.P, t.Ptrials, t.itcvals]
for i in v:
    i = delete(i,ind)
for i in w:
    i = delete(w,ind,axis=1)







