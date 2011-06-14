#get all epoch files

from misc import getpaths
from pdf2py import pdf,readwrite
from numpy import *
from meg import nearest,offset, timef
from scipy.linalg import *
from pylab import figure,plot,subplot,show


paths,files = getpaths.getpathtofiles('/opt/msw_danc/data/spartan_data0','bahe.*bahe.*25$')
paths,files = getpaths.getpathtofiles('/opt/msw_danc/data/spartan_data0','bahe.*baha.*25$')



filelist = []
for i in enumerate(files):
    filelist.append(paths[i[0]]+'/'+i[1])

filelist.sort()

filelist = ['/opt/msw_danc/data/spartan_data0/SAD-1135/SAD_AUDSEF/09%30%10@13:45/2/e,rfDC,bahe001-1PP,f.1hp,o,bahe002-1LS25']

#fl = filelist[-6:]
for j in filelist:
    p = pdf.read(j)
    p.data.setchannels('meg')
    p.data.getdata(0, p.data.pnts_in_file)
    reshapeddata = p.data.data_block.reshape((p.data.numofepochs,len(p.data.wintime),p.data.numofchannels))
    avgdata = mean(reshapeddata, axis=0)
    avgdata = offset.correct(avgdata, start=100,end=203)
    ind = [207,208,220,221]#[207,208,209,220,221,222]
    #curdata = copy(p.data.data_block)#(avgdata)
    curavg = copy(avgdata)
    allproj = zeros((size(curavg,0),len(ind)))
    #figure();subplot(len(ind)+1,1,1);plot(curavg)
    for k in range(0, len(ind)):
        a = curavg[ind[k]]
        avgp = dot(curavg, a/norm(a))
        allproj[:,k] = avgp
        avgx = dot(array([a]).T,array([avgp]))/norm(a)
        #x = tile(avgx,p.data.numofepochs)
        #curdata = curdata - x.T
        curavg = curavg - avgx.T
        #del x
        #subplot(len(ind)+1,1,k+2);plot(curavg)
    #pdf.write(p, curdata, 'ASP.SEF.epoch.'+p.data.filename[-4:])
    p.data.hdr.epoch_data = [p.hdr.epoch_data[0]]
    p.data.hdr.header_data.total_epochs = array([1])
    pdf.write(p, curavg, 'ASP.SEF.avg.'+p.data.filename[-4:])
    p.data.hdr.channel_ref_data = p.data.hdr.channel_ref_data[0:len(ind)]
    p.data.hdr.header_data.total_chans = array([len(ind)])
    pdf.write(p, allproj, 'ASP.SEF.proj.'+p.data.filename[-4:])
    readwrite.writedata(curavg, p.data.pid+'_'+p.data.filename+'_'+'ASP.SEF.avg')
    readwrite.writedata(allproj, p.data.pid+'_'+p.data.filename+'_'+'ASP.SEF.proj')



#---------TFT and SSP stuff-------------
    xyz = array([ -0.2, -40.9,  83.3])
    qxqyqz = array([ 1.4551,  0.8326,  0.6645])
    lf = leadfield.calc(fn[0],p.data.channels, grid=xyz)
    sc = sourcespaceprojection.calc(d, L=lf.leadfield, qn=qxqyqz)

    t = timef.initialize()
    trials = p.data.numofepochspaths,files = getpaths.getpathtofiles('/opt/msw_danc/data/spartan_data0','auto_con.*lA')
filelist = []
for i in enumerate(files):
    filelist.append(paths[i[0]]+'/'+i[1])

filelist.sort()
    frames = p.data.data_block.shape[0]/p.data.numofepochs
    srate = 1/p.hdr.header_data.sample_period
    trials = p.data.numofepochs
    t.calc(s, frames=frames, trials=trials, srate=srate,freqrange=[10.0, 90],cycles=[3.0, 0.5], padratio=2,timesout=100)

#plotting all projections-----------------
paths,files = getpaths.getpathtofiles('../','SAD.*proj.pym$')
filelist = []
for i in enumerate(files):
    filelist.append(paths[i[0]]+'/'+i[1])

filelist.sort()

rowcol = ceil(sqrt(len(filelist)))
for j in enumerate(filelist):
    f = readwrite.readdata(j[1])
    subplot(rowcol,rowcol,j[0]+1)
    plot(f);axis('off');
    try:
        j[1].index('RS25')
        title(j[1][11:18]+'R')
    except ValueError:
        title(j[1][11:18]+'L')


#----------PCA Projections---------
pca = mdp.nodes.PCANode(output_dim = 10)
pca.train(p.data.data_block)
pca.execute(p.data.data_block)



#----Dipole analysis---------
paths,files = getpaths.getpathtofiles('/opt/msw_danc/data/spartan_data0','auto_con.*lA')
paths,files = getpaths.getpathtofiles('/opt/msw_danc/data/spartan_data0','auto_con.*25,.*lA')

filelist = []
for i in enumerate(files):
    filelist.append(paths[i[0]]+'/'+i[1])

filelist.sort()










