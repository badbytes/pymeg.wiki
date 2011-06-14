from meg import leadfield,simsource,makesine,sourcespaceprojection,timef
from pdf2py import readwrite,pdf
from numpy import *

t = timef.initialize()

fn=['/opt/msw_danc/data/spartan_data0/SIM-1132/SAD-AUDSEF/07%27%10@10:27/2/e,rfDC,bahe001-1PP,f.1hp,o,x,baha003-1RA40,f35-45bp,o']
p = pdf.read(fn[0])
p.data.setchannels('meg')
p.data.getdata(0,p.data.pnts_in_file)

xyz=array([[0,50,50],[-10,60,50],[10,70,50]])
qxqyqz=array([[-1.72,0.38,-1.97],[-1.72,0.38,-1.97],[-1.72,0.38,-1.97]])
#367.974    0.03  5.74  4.87   0.80   -0.17    0.89   7.53    1.21      3.0     0.995338  0.990927   4

n = random.randn(679,1)

def sim_source(xyz,qxqyqz,n,sf):
    d = {}
    ssp = {}
    #for i in range(0, size(xyz,0)):
    lf = leadfield.calc(fn,p.data.channels,grid=xyz,centerofsphere=[0,0,40])
    s = simsource.calc(lf,xyz,qxqyqz)
    srate = 1/p.data.hdr.header_data.sample_period
    epochwidth = len(p.data.eventtime)
    si = makesine.create(epochwidth,srate,40)
    #n = random.randn(679,1)
    scalefact = (n.max()-n.min())/(si.max()-si.min())
    #scalefact = (n.max()-n.min())/(lf.leadfield.max()-lf.leadfield.min())
    n = (n/scalefact)/sf #scale noise to factor of 10 of signal
    si[0:246] = 0 #zero out beginning
    sn = si*2#+n
    for i in range(0, size(s,0)):
        sd = dot(array([s[i]]).T,sn.T)+n[:,0]
        sd = sd.T#(sd / ((sd.max()-sd.min())/(p.data.data_block.max()-p.data.data_block.min()))).T
        d[i] = sd
        ssp[i] = sourcespaceprojection.calc(sd, L=lf.leadfield[i], qn=qxqyqz[i])
    return d,ssp

'''

frames=679
srate = 1/p.data.hdr.header_data.sample_period
trials = p.data.numofepochs

xyz=array([[0,50,50],[-10,60,50],[10,70,50]])
qxqyqz=array([[-1.72,0.38,-1.97],[-1.72,0.38,-1.97],[-1.72,0.38,-1.97]])
d,ssp = sim_source(xyz,qxqyqz,n,1)

sspa = mean(ssp.values(),axis=0)
t.calc(sspa,frames=frames, trials=trials, srate=srate,freqrange=[20.0, 90],cycles=[7,.5],timesout=100)
sspaP = copy(t.P[15])
epsspa = sspaP[43::]/mean(sspaP[0:15])
sdm = mean(d.values(),axis=0)
maxind = si.argmax()

pdf.write(p, sdm, 'Sim40hz_multi')

#best fitting dipole
xyz = array([0.03,5.74,-4.87])*10
qxqyqz = array([0.80,-0.17,0.89])
lf = leadfield.calc(fn,p.data.channels,grid=xyz,centerofsphere=array([0,0,40]))
sspm = sourcespaceprojection.calc(sdm, L=lf.leadfield, qn=qxqyqz)
t.calc(sspm,frames=frames, trials=trials, srate=srate,freqrange=[20.0, 90],cycles=[7,.5],timesout=100)
sspmP = copy(t.P[15])
epsspm = sspmP[43::]/mean(sspmP[0:15])

#Signal Space Projection
a = sdm[si.argmax()]
a = avg[sum(abs(sdm),axis=1).argmax()]
ap = dot(sdm, a/norm(a)) #WH projection
t.calc(ap,frames=frames, trials=trials, srate=srate,freqrange=[20.0, 90],cycles=[7,.5],timesout=100)
apP = t.P[15]
epap = apP[43::]/mean(apP[0:15])


x = ssp[0] / (ssp[0].max()-ssp[0].min()) * (s.max()-s.min())
'''
