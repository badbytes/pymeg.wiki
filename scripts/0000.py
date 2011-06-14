#0000 script
from pdf2py import pdf,readwrite
from numpy import *
from gui.wx import file
from meg import sourcespaceprojection, offset, megcontour, leadfield, timef
from scipy.linalg import *
from pylab import figure,plot,show,title,clf,ion


'''0000 run 1'''
#fn = file.open()
fn = ['/opt/msw_danc/data/spartan_data0/0000/PIEZ/10%27%10@11:18/1/e,rfDC,bahe002-1LSEF25hz']
p = pdf.read(fn[0])
p.data.setchannels('meg')
p.data.getdata(0, p.data.pnts_in_file)
qxqyqz = array([ 2.7568,  0.8517,  0.8539])
xyz = array([ -1.6, -45.1,  73.7])
lf = leadfield.calc(fn[0],p.data.channels, grid=xyz)
s = sourcespaceprojection.calc(p.data.data_block, L=lf.leadfield, qn=qxqyqz)
trials = p.data.numofepochs
frames = p.data.data_block.shape[0]/p.data.numofepochs
srate = 1/p.hdr.header_data.sample_period
t1 = timef.initialize()
t1.calc(s, frames=frames, trials=trials, srate=srate,freqrange=[10.0, 160],cycles=[3.0, 0.5], padratio=2,timesout=100)


'''0000 run 2'''
fn = file.open()
fn = ['/opt/msw_danc/data/spartan_data0/0000/PIEZ/10%27%10@11:18/2/e,rfDC,bahe002-1LSEF25hz']
p = pdf.read(fn[0])
p.data.setchannels('meg')
p.data.getdata(0, p.data.pnts_in_file)
#xyz = readwrite.readdata('0000xyz_Wglove.pym')*10
xyz = array([ -0.2, -40.9,  83.3])
qxqyqz = array([ 1.4551,  0.8326,  0.6645])
lf = leadfield.calc(fn[0],p.data.channels, grid=xyz)
s = sourcespaceprojection.calc(p.data.data_block, L=lf.leadfield, qn=qxqyqz)
trials = p.data.numofepochs
frames = p.data.data_block.shape[0]/p.data.numofepochs
srate = 1/p.hdr.header_data.sample_period
t2 = timef.initialize()
t2.calc(s, frames=frames, trials=trials, srate=srate,freqrange=[10.0, 160],cycles=[3.0, 0.5], padratio=2,timesout=100)


#0000 cleaned
fn = ['/opt/msw_danc/data/spartan_data0/0000/PIEZ/10%27%10@11:18/2/ASP.SEF.epoch25hz']
p = pdf.read(fn[0])
p.data.setchannels('meg')
p.data.getdata(0, p.data.pnts_in_file)
xyz = array([ -0.2, -40.9,  83.3])
qxqyqz = array([ 1.4551,  0.8326,  0.6645])
lf = leadfield.calc(fn[0],p.data.channels, grid=xyz)
s = sourcespaceprojection.calc(p.data.data_block, L=lf.leadfield, qn=qxqyqz)
trials = p.data.numofepochs
frames = p.data.data_block.shape[0]/p.data.numofepochs
srate = 1/p.hdr.header_data.sample_period
tc = timef.initialize()
tc.calc(s, frames=frames, trials=trials, srate=srate,freqrange=[10.0, 160],cycles=[3.0, 0.5], padratio=2,timesout=100)


#0000 cleaning
#qxqyqzWG = array([1.4551,0.8326,0.6645])
#xyzWG = array([-0.02,-4.09,8.33])
#lfWG = leadfield.calc(p, p.data.channels, xyzWG)
#sWG = sourcespaceprojection.calc(p.data.data_block, L=lfWG.leadfield, qn = qxqyqzWG)
#tWG.calc(sWG, frames=frames, trials=trials, srate=srate,freqrange=[10.0, 100],cycles=[3.0, 0.5], padratio=2,timesout=100)


p = pdf.read(j)
p.data.setchannels('meg')
p.data.getdata(0, p.data.pnts_in_file)

reshapeddata = p.data.data_block.reshape((p.data.numofepochs,len(p.data.wintime),p.data.numofchannels))
avgdata = mean(reshapeddata, axis=0)
aind = nearest.nearest(p.data.eventtime,.005)[0]
avgdata = offset.correct(avgdata, start=100,end=203)


#---------------------Multiprojector
ind = [207,208,209,221,222]
#aind3ms = nearest.nearest(p.data.eventtime,.003)[0]
#aind29ms = nearest.nearest(p.data.eventtime,.029)[0]
#a = avgdata[aind3ms:aind29ms].T
a = avgdata[ind].T
ap = dot(p.data.data_block, a/norm(a))
avgp = dot(avgdata, a/norm(a))
x = squeeze(dot(array([a]),ap.T)/norm(a))
avgx = squeeze(dot(array([a]),avgp.T)/norm(a))
d = p.data.data_block - x.T
avgd = avgdata - avgx.T

xyz = array([ -0.2, -40.9,  83.3])
qxqyqz = array([ 1.4551,  0.8326,  0.6645])
lf = leadfield.calc(fn[0],p.data.channels, grid=xyz)
sc = sourcespaceprojection.calc(d, L=lf.leadfield, qn=qxqyqz)
tc = timef.initialize()
trials = p.data.numofepochs
frames = p.data.data_block.shape[0]/p.data.numofepochs
srate = 1/p.hdr.header_data.sample_period
tc.calc(sc, frames=frames, trials=trials, srate=srate,freqrange=[10.0, 160],cycles=[3.0, 0.5], padratio=2,timesout=100)


t125 = mean(abs(t1.itcvals[5:7,:]),axis=0)
t225 = mean(abs(t2.itcvals[5:7,:]),axis=0)

tc25 = mean(abs(tc.itcvals[5:7,:]),axis=0)
plot(tc.timevals,tc25)
#--------------------

a = avgdata[206]
ap = dot(p.data.data_block, a/norm(a))
x = dot(array([a]).T,array([ap]))/norm(a)
d = p.data.data_block - x.T
avgd = average(d.reshape((p.data.numofepochs,len(p.data.wintime),p.data.numofchannels)),axis=0)
avgd = offset.correct(avgd, start=0,end=203)

a = avgd[208]
ap = dot(d, a/norm(a))
x = dot(array([a]).T,array([ap]))/norm(a)
d2 = d - x.T
avgd = average(d2.reshape((p.data.numofepochs,len(p.data.wintime),p.data.numofchannels)),axis=0)
avgd = offset.correct(avgd, start=0,end=203)


a = avgd[208]
ap = dot(d, a/norm(a))
x = dot(array([a]).T,array([ap]))/norm(a)
d3 = d2 - x.T
avgd = average(d3.reshape((p.data.numofepochs,len(p.data.wintime),p.data.numofchannels)),axis=0)
avgd = offset.correct(avgd, start=0,end=203)



#ch 114
t.calc(p.data.data_block[:,112], frames=frames, trials=trials, srate=srate,freqrange=[10.0, 100],cycles=[3.0, 0.5], padratio=2,timesout=200)
