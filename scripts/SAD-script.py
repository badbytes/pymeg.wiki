from gui.wx import file
from numpy import *
from pylab import *
fn = file.open()
from pdf2py import pdf
p = pdf.read(fn[0])
p.data.setchannels('meg')
p.data.getdata(0, p.data.pnts_in_file)

trials = p.data.numofepochs
frames = p.data.data_block.shape[0]/p.data.numofepochs
srate = 1/p.hdr.header_data.sample_period
from meg import timef
t = timef.initialize()
from meg import nearest
avg = average(p.data.data_block.reshape((p.data.numofepochs,len(p.data.wintime),p.data.numofchannels)),0)
aind = nearest.nearest(p.data.eventtime,0)+3 #3 sample into data
a = avg[aind:aind+4].T # ?sample artifact projector

ap = dot(p.data.data_block, a/norm(a))
x = dot(array([a]).T,array([ap]))/norm(a)
#OR
x = squeeze(dot(array([a]),ap.T)/norm(a))

d = p.data.data_block - x.T

davg = average(d.reshape((p.data.numofepochs,len(p.data.wintime),p.data.numofchannels)),0)

from misc import getpaths
path,file = getpaths.getpathtofiles('/opt/msw_danc/data/spartan_data0','baha002-1LS25$')
from pdf2py import pdf
from pylab import show,plot,subplot,figure,title,axis
figure()

for i in range(0, len(file)):
        p = pdf.read(path[i]+'/'+file[i])
        if p.data.pid[0] == 'S':
            p.data.setchannels('meg')
            p.data.getdata(0, p.data.pnts_in_file)
            subplot(7,7,i+1)
            p.filter(band='high',Wn=1, order=2)
            plot(p.filtereddata)
            title(p.data.pid+p.data.filename[-16:-10], fontsize=10)
            axis('off')
            if i == 1:
                pass#break



