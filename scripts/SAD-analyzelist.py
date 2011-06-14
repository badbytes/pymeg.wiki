#get all epoch files

from misc import getpaths
from pdf2py import pdf,readwrite
from numpy import *
from meg import nearest
from scipy.linalg import *

paths,files = getpaths.getpathtofiles('/opt/msw_danc/data/spartan_data0','bahe.*bahe.*25$')


filelist = []
for i in enumerate(files):
    filelist.append(paths[i[0]]+'/'+i[1])

filelist.sort()
fl = filelist[-6:]
for j in fl:#filelist:
    p = pdf.read(j)
    p.data.setchannels('meg')
    p.data.getdata(0, p.data.pnts_in_file)
    reshapeddata = p.data.data_block.reshape((p.data.numofepochs,len(p.data.wintime),p.data.numofchannels))
    avgdata = mean(reshapeddata, axis=0)
    avgdata = offset.correct(avgdata, start=100,end=203)
    ind = [207,208,209,220,221,222]
    a = avgdata[ind].T
    #ap = dot(p.data.data_block, a/norm(a))
    #avgp = dot(avgdata, a/norm(a))
    curdata = copy(avgdata)
    figure()
    for k in range(0, size(a,1)):
        a = curdata[k,:]
        avgp = dot(curdata, a/norm(a))
        avgx = dot(array([a]).T,array([avgp]))/norm(a)
        avgd = curdata - avgx.T
        curdata = avgd
        subplot(len(ind),1,k+1);plot(curdata)















    aind = nearest.nearest(p.data.eventtime,.005)#0)[0]+3 #3 sample into data
    aind2 = nearest.nearest(p.data.eventtime,.026) #second peak in
    aind3ms = nearest.nearest(p.data.eventtime,.003)[0]
    aind29ms = nearest.nearest(p.data.eventtime,.029)[0]
    #a = avgdata[aind-2:aind+2].T #[207] ?sample artifact projector
    #a = vstack((avgdata[aind],avgdata[aind2])).T
    a = avgdata[aind3ms:aind29ms].T
    ind = [207,208,209,221,222]
    a = avgdata[ind].T
    ap = dot(p.data.data_block, a/norm(a))
    avgp = dot(avgdata, a/norm(a))
    #if len(ap.shape) == 1:
        #avgp = average(ap.reshape(p.data.numofepochs,len(p.data.wintime),1),axis=0)
    #else:
        #avgp = average(ap.reshape(p.data.numofepochs,len(p.data.wintime),size(avgp,1)),axis=0)
    #x = dot(array([a]).T,array([ap]))/norm(a)
    x = squeeze(dot(array([a]),ap.T)/norm(a))
    d = p.data.data_block - x.T
    pdf.write(p, d, 'ASP.SEF.epoch'+p.data.filename[-4:])
    avgd = average(d.reshape((p.data.numofepochs,len(p.data.wintime),p.data.numofchannels)),axis=0)
    pavg = average(x.T.reshape((p.data.numofepochs,len(p.data.wintime),p.data.numofchannels)),axis=0)
    p.data.hdr.epoch_data = [p.data.hdr.epoch_data[0]]
    p.data.hdr.header_data.total_epochs = array([1])

    pdf.write(p, avgd, 'ASP.SEF.avg'+p.data.filename[-4:])
    pdf.write(p, pavg, 'ASP.SEF.pavg'+p.data.filename[-4:])

    #AVG PROJ
    aind = nearest.nearest(p.data.eventtime,.005)[0]
    a = avgdata[aind]
    avgp = dot(avgdata, a/norm(a))
    avgx = dot(array([a]).T,array([avgp]))/norm(a)
    avgd = avgdata - avgx.T

    #largest art amps 4,5,7,24,26,27
    #4ms + 3 samples
    #24ms + 3 samples
    aind1 = nearest.nearest(p.data.eventtime,.005)[0]
    aind2 = nearest.nearest(p.data.eventtime,.025)[0]

    #a = vstack((avgdata[aind1:aind1+4],avgdata[aind2:aind2+4])).T
    inds = hstack((arange(aind1,aind1+2),arange(aind2,aind2+2)))
    inds = [ 207,221 ]
    curdata = copy(avgdata)
    for i in inds:
        a = curdata[i]
        avgp = dot(curdata, a/norm(a))
        avgx = dot(array([a]).T,array([avgp]))/norm(a)
        avgd = curdata - avgx.T
        curdata = avgd



figure();plot(avgdata, 'r')
aind = nearest.nearest(p.data.eventtime,.005)[0]
a = avgdata[aind]
avgp = dot(avgdata, a/norm(a))
avgx = dot(array([a]).T,array([avgp]))/norm(a)
avgd = avgdata - avgx.T
figure();plot(avgd, 'r')
a = avgd[209]
avgp = dot(avgd, a/norm(a))
avgx = dot(array([a]).T,array([avgp]))/norm(a)
avgd2 = avgd - avgx.T
figure();plot(avgd2, 'r')
a = avgd[221]
avgp = dot(avgd, a/norm(a))
avgx = dot(array([a]).T,array([avgp]))/norm(a)
avgd3 = avgd2 - avgx.T
figure();plot(avgd3, 'r')


