
#read spreadsheet for analysisloop
from numpy import *
import os
from meg import simsource,sourcespaceprojection,timef
from scipy.linalg import norm
from pdf2py import readwrite, pdf
from meg import fftmeg,nearest
from meg import offset
from meg import trigger
from meg import leadfield_parallel as leadfield

#f = open('SAD_40hz_HSCOS_20110110_contra.csv')
#f = open('SAD_25hz_HSCOS_20110110.csv')
#l = f.readlines()

#timef40hz.sadscript('SAD_25hz_HSCOS_20110110_test.csv',data_type=",f20-30bp,o",freq=25)
class sadscript():
    def __init__(self,pathtospreadsheet,data_type,freq):
        '''
        data_type=",f20-30bp,o"
        or
        data_type=",f35-45bp,o"
        and
        freq=40
        '''
        #f = open('SAD_40hz_HSCOS_20110110_contra.csv')
        f = open(pathtospreadsheet)
        l = f.readlines()
        methods = ['SSP_TFT','SigSpaceProjection_WH_TFT','SigSpaceProjection_Contralateral_TFT', 'SigSF_FFT_TFT']
        #methods = ['SigSF_FFT_TFT']

        self.runscript(l,data_type,freq, methods)

    def analysis(self,dataishere, xyz, qxqyqz, COS, freq, methods):

        #methods = ['SSP','SigSpaceProjection_WH','SigSpaceProjection_Contralateral','PeakChannel']

        result_dict = {}
        p = pdf.read(dataishere)
        p.data.setchannels('meg')
        p.data.getdata(0, p.data.pnts_in_file)
        print p.data.numofepochs
        trials = p.data.numofepochs#[0]
        result_dict['trials'] = trials
        #frames = (p.data.data_block.shape[0]/p.data.numofepochs)[0]
        frames = p.data.frames
        result_dict['frames'] = frames
        #srate = (1/p.hdr.header_data.sample_period)[0]
        srate = p.data.srate
        result_dict['srate'] = srate

        data = p.data.data_block
        filepath = dataishere
        numofchannels = p.data.numofchannels
        result_dict['numofchannels'] = numofchannels
        eventtime= abs(p.data.eventtime[0])*1000
        channels = p.data.channels
        chanlocs = p.data.channels.chanlocs
        result_dict['chanlocs'] = chanlocs
        filename = p.data.filename
        numofepochs = p.data.numofepochs


        def AvgData(data, filepath, srate, freq, numofchannels, frames, trials, result_dict):
            s = srate/freq #the number of samples to skip to align 40hz responses or 25hz
            cyclesper500ms = freq/2; print 'cyclesper500ms',cyclesper500ms
            trig = pdf.read(dataishere)
            trig.data.setchannels('trig')
            trig.data.getdata(0, trig.data.pnts_in_file)

            trigind = trig.data.channels.labellist.index('TRIGGER')
            if trig.data.data_block[:,trigind].min() != 0: #remove dc offset
                trig.data.data_block[:,trigind] = trig.data.data_block[:,trigind] - trig.data.data_block[:,trigind].min()
            uvals,nzind,nz=trigger.vals(trig.data.data_block[:,trigind])
            uvals = array([uvals[0]]) #4176
            ind,null = trigger.ind(uvals, nzind,nz)

            if (data.shape[0]-ind[-1])/s < cyclesper500ms:
                ind = ind[:-1] #chop off last index
            #readwrite.writedata(ind,'ind')
            win = int(ind[1] - ind[0]); print 'window1', win
            k = []
            for i in ind:
                for j in range(0,cyclesper500ms): #for each cycle in the window
                    k.append(round(s*j)+i) #k is the index for
            #readwrite.writedata(k,'k')
            win = int(k[1] - k[0]); print 'window',win
            k = array(k,dtype=int)
            z = zeros((win,len(k),numofchannels))
            for j in range(0,win):
                z[j] = data[k+j]
            avg = mean(z,axis=1)

            epoched_data = z

            avg = offset.correct(avg, start=0,end=win-1)
            a = avg[sum(abs(avg),axis=1).argmax()] #peak in response
            #b = sum(abs(avg),axis=0) #get total power across win
            result_dict['avg_mod'] = avg
            result_dict['weight'] = a
            result_dict['epoched_data'] = epoched_data
            result_dict['avg_trials'] = mean(data.reshape((frames, trials, numofchannels),order='F'), axis=1)

            return result_dict

        def SSP_TFT(data, xyz, qxqyqz, COS, channels, result_dict, frames, trials, srate,freqrange=[20.0, 90],cycles=[7,.5],timesout=100,eventtime=None):
            #SourceSpaceProjection info
            print 'Source Space Projection'
            print 'XYZ', xyz, 'COS', COS
            if isnan(xyz).max() == False and xyz != 'None':
                lf = leadfield.calc(channels, xyz, centerofsphere=COS)
                ssp = sourcespaceprojection.calc(data, L=lf.leadfield, qn=qxqyqz)
                sspfilter = dot(lf.leadfield,qxqyqz)[0]
                tssp = timef.initialize()

                print frames,trials,srate
                tssp.calc(ssp, frames=frames, trials=trials, srate=srate,freqrange=freqrange,cycles=cycles,timesout=timesout,eventtime=eventtime)

            elif isnan(xyz).max() == True or xyz == 'None':
                tssp = ['nodipoles']
                sspfilter = ['none']
                lf = ['none']
                COS = ['none']
                qxqyqz = ['none']
                xyz = ['none']
                ssp = ['none']

            result_dict['SSP'] = ssp
            result_dict['SSP_TFT'] = tssp
            result_dict['sspfilter'] = sspfilter
            result_dict['leadfield'] = lf
            return result_dict


        def SigSpaceProjection_WH_TFT(data, weights, result_dict, epoched_data, frames, trials, srate,freqrange=[20.0, 90],cycles=[7,.5],timesout=100,eventtime=None):
            print 'WH Projection'
            a = weights
            ap = dot(data, a/norm(a)) #WH projection
            #self.write_avg(p, avg) #write avg data into msi db
            #ape = dot(epoched_data,a/norm(a))
            tsfwh = timef.initialize()
            print 'eventoffset', eventtime
            tsfwh.calc(ap, frames=frames, trials=trials, srate=srate,freqrange=freqrange,cycles=cycles,timesout=timesout,eventtime=eventtime)
            result_dict['SigSpaceProjection_WH'] = ap
            #result_dict['SigSpaceProjection_WH_epochs'] = ape
            result_dict['SigSpaceProjection_WH_TFT'] = tsfwh
            result_dict['SigSpaceProjection_WH_Weight'] = a
            return result_dict

        def PeakChannel_TFT(data, weights, frames, trials, srate,freqrange=[20.0, 90],cycles=[7,.5],timesout=100):
            #single channel tft
            maxchannelind = abs(a).argmax()#abs(a.max(axis=0).argmax())
            print '-------peak channel-------', maxchannelind
            tpc = timef.initialize()
            tpc.calc(data[:,maxchannelind], frames=frames, trials=trials, srate=srate,freqrange=freqrange,cycles=cycles,timesout=timesout)
            result_dict['tpc'] = tpc
            result_dict['peak_channel'] = maxchannelind

            return result_dict

        def SigSpaceProjection_Contralateral_TFT(data, weights, frames, trials, srate, chanlocs, filename, freqrange=[20.0, 90],cycles=[7,.5],timesout=100,eventtime=None):
            ###----contralateral filter
            chinfo = chanlocs #p.data.channels.chanlocs
            if filename.split('-1')[-1][0] == 'R':
                chz = chinfo[1] > 0 #left side channels only
            if filename.split('-1')[-1][0] == 'L':
                chz = chinfo[1] < 0 #right side channels only
            a = weights
            ac = copy(a)
            ac[chz] = 0
            apc = dot(data, ac/norm(ac))
            tsfc = timef.initialize()
            tsfc.calc(apc, frames=frames, trials=trials, srate=srate,freqrange=freqrange,cycles=cycles,timesout=timesout)

            result_dict['SigSpaceProjection_Contralateral_TFT'] = tsfc
            result_dict['SigSpaceProjection_Contralateral'] = apc
            result_dict['SigSpaceProjection_Contralateral_Weight'] = ac

            return result_dict

        def SigSF_FFT_TFT(data, weights, result_dict, frames, trials, srate, numofepochs, freqrange=[20.0, 90],cycles=[7,.5],timesout=100, eventtime=None):
            ###---fft power filter
            fftr = fftmeg.calc(result_dict['avg_trials'], srate, numofepochs)
            freqind = nearest.nearest(fftr.freq, freq)[0]
            ffti = imag(fftr.comp[freqind])
            print ffti.shape, 'shape'
            fftip = dot(data, ffti/norm(ffti))
            tsffft = timef.initialize()
            tsffft.calc(fftip, frames=frames, trials=trials, srate=srate,freqrange=freqrange,cycles=cycles,timesout=timesout, eventtime=eventtime)

            result_dict['SigSF_FFT_TFT'] = tsffft
            result_dict['SigSF_FFT'] = fftip
            result_dict['SigSF_FFT_Weight'] = ffti
            return result_dict


        result_dict = AvgData(data, filepath, srate, freq, numofchannels, frames, trials, result_dict)
        weights = result_dict['weight']
        try:
            methods.index('SSP_TFT')
            print 'DEBUG', COS, COS[0], COS[1]
            result_dict = SSP_TFT(data, xyz, qxqyqz, COS, channels, result_dict, frames, trials, srate,timesout=100,eventtime=eventtime)
        except ValueError:
            print 'skipping SSP_TFT'
        try:
            methods.index('SigSpaceProjection_WH_TFT')
            epoched_data = result_dict['epoched_data']
            result_dict = SigSpaceProjection_WH_TFT(data, weights, result_dict, epoched_data, frames, trials, srate, timesout=100, eventtime=eventtime)
        except ValueError:
            print 'skipping SSF_WH_TFT'
        try:
            methods.index('SigSpaceProjection_Contralateral_TFT')
            result_dict = SigSpaceProjection_Contralateral_TFT(data, weights, frames, trials, srate, chanlocs, filename, timesout=100, eventtime=eventtime)
        except ValueError:
            print 'skipping SigSpaceProjection_Contralateral_TFT'
        try:
            methods.index('SigSF_FFT_TFT')
            result_dict = SigSF_FFT_TFT(data, weights, result_dict, frames, trials, srate, numofepochs=1, timesout=100,eventtime=eventtime)
        except ValueError:
            print 'skipping SigSF_FFT_TFT'



        result_dict['epoched_data'] = []
        return result_dict



        #SSP_results = {'COS':COS,'qxqyqz':qxqyqz,'xyz':xyz,\
        #'ssp_filter':sspfilter,'filepath':dataishere, \
          #'channelinfo':p.data.channels,'leadfield':lf}
        #SigSF_results = {'filepath':dataishere,'ssf_contra_filter':ac,'40hzavg':avg,'ssf_WH_filter':a,\
        #'ssf_WH_projection':ap,'channelinfo':p.data.channels,'projepochs':ape, 'ssf_contra_projection':apc, \
         #'fft_imag_projection':tsffft}

        ##SigSF_results = {'filepath':dataishere,'40hzavg':avg}
        ##SSP_results = {}
        ##SigSF_results = {}


        #d = dict(SSP_results, **SigSF_results)
        ##d = dict(**SigSF_results)

        ##return d, tssp, tsfwh, tsfc, tpc
        #return d, tsfwh, tsfc, tsffft
        ##avg,a,ap,chans,ape,t,sspt,ssp,lf,sspfilter,tc,ac
        ##return avg,a,ap,p.data.channels,ape,t,sspt,ssp,lf,sspfilter,tc,ac

    def runscript(self,l,data_type,freq, methods):

        path2data = os.environ['DATA0']
        for i in range(1, len(l)): #for each line (skipping header; 1st line)
            linelst = l[i].split(';')
            print 'linelst',linelst
            #for j in [0,5,10,11,12,13,14,15]:
            #parse path
            fpath = linelst[0].split('@')
            fpath[2] = fpath[2].replace('-','%') #reformat date
            fpath[2] = fpath[2].replace('_','@')
            fpath[2] = fpath[2].replace('.',':')
            fpath[4] = fpath[4].replace('baha','bahe') #reformat dataname
            fpath[4] = fpath[4].replace('_contralateral_lhem','')
            fpath[4] = fpath[4].replace('_contralateral_rhem','')
            fpath[4] = fpath[4].replace(data_type,'')
            fpath[4] = fpath[4].replace('"','')
            #fpath[4] = fpath[4].replace(',f20-30bp,o','')
            dataishere = path2data+'/'+fpath[0]+'/'+fpath[1]+'/'+fpath[2]+'/'+fpath[3]+'/'+fpath[4]
            dataishere = dataishere.replace('"', '')
            print('COS',linelst[5])
            COS = array(eval(eval(linelst[5])))*1000
            #readwrite.writedata(COS,'COS')
            #return
            #COS = 1000*float32(eval(linelst[5]))
            try:

                #xyz = 10*float32(eval(linelst[10]+','+linelst[11]+','+linelst[12]))
                xyz = 10*array(eval(linelst[10]+','+linelst[11]+','+linelst[12])); print 'xyz',xyz
                #qxqyqz = float32(eval(linelst[13]+','+linelst[14]+','+linelst[15]))
                qxqyqz = array(eval(linelst[13]+','+linelst[14]+','+linelst[15]))
            except (ValueError,SyntaxError,TypeError):
                print 'no coodinates'
                xyz = array([nan])
                qxqyqz = array([nan])
            #data analysis
            if os.path.isfile(dataishere) == True: #found data
                print 'Found target data'
                #t,sspt = self.analysis(dataishere, xyz, qxqyqz, COS)
                #avg,a,ap,chans,ape,t,sspt,ssp,lf,sspfilter,tc,ac = self.analysis(dataishere, xyz, qxqyqz, COS)
                #d, tssp, tsfwh, tsfc, tpc = self.analysis(dataishere, xyz, qxqyqz, COS,freq)
                result_dict = self.analysis(dataishere, xyz, qxqyqz, COS,freq, methods)
                #self.result_dict = result_dict

                #d, tsfwh, tsfc = self.analysis(dataishere, freq)
                #readwrite.writedata(tpc,fpath[0]+fpath[4]+'singlechannel_tft')
                filename_prefix = fpath[0]+fpath[4]; filename_prefix = filename_prefix.replace('"','')

                for i in methods:
                    print 'saving',i

                    try:
                        readwrite.writedata(result_dict[i],filename_prefix+i)
                        result_dict[i] = []
                    except:
                        print 'skipping save of method',i

                #readwrite.writedata(tssp,filename_prefix+'ssp_tft')
                #readwrite.writedata(tsfwh,filename_prefix+'sfwh_tft')
                #readwrite.writedata(tsfc,filename_prefix+'sfc_tft')
                #readwrite.writedata(tsffft,filename_prefix+'sffft_tft')

                #d = {'COS':COS,'qxqyqz':qxqyqz,'xyz':xyz,'ssfcontrafilter':ac,'sspfilter':sspfilter,'filename':fpath[0]+fpath[4],'filepath':dataishere, '40hzavg':avg, 'ssffilter':a, 'ssfprojection':ap, 'channelinfo':chans,'projepochs':ape, 'leadfield':lf}
                result_dict['filename'] = filename_prefix#fpath[0]+fpath[4]

                readwrite.writedata(result_dict,filename_prefix+'results')
                del result_dict
            else:
                print 'missing target data', dataishere
        print 'DONE'

    def write_avg(self, p, avg):
        p.data.hdr.event_data[0].start_lat = array([0],dtype=float32)
        p.data.hdr.epoch_data = [p.data.hdr.epoch_data[0]]
        p.data.hdr.epoch_data[0].expected_iti = array([.02])
        p.data.hdr.epoch_data[0].actual_iti = array([.02])
        p.data.hdr.epoch_data[0].epoch_duration = array([.02])
        p.data.hdr.epoch_data[0].pts_in_epoch = array([17])
        p.data.hdr.header_data.total_epochs = array([1])
        pdf.write(p,avg, p.data.filename+'_ModAvg')



def sim():
    #simulation to test wavelet
    from meg import simsource,sourcespaceprojection,leadfield
    p = pdf.read(dataishere)
    p.data.setchannels('meg')
    p.data.getdata(0, p.data.pnts_in_file)
    trials = p.data.numofepochs
    frames = p.data.data_block.shape[0]/p.data.numofepochs
    srate = 1/p.hdr.header_data.sample_period
    lf = leadfield.calc(p, p.data.channels, xyz, centerofsphere=COS)

    sim = simsource.calc(lf,xyz,qxqyqz)
    simA = array([tile(squeeze(makesine.create(679,srate,40)),trials)]).T
    n = random.randn(len(simA))*2 #noise a factor of 2 larger than 40hz response
    #n = n/(n.max()/sim.max())
    simB = squeeze(simA)+n
    si = sim*array([simB]).T
    sissp = sourcespaceprojection.calc(si, L=lf.leadfield, qn=qxqyqz)
    t.calc(sissp, frames=frames, trials=trials, srate=srate,freqrange=[20.0, 90],cycles=[7,.5],timesout=100)
    m = abs(t.itcvals).max()


if __name__ == "__main__":
    pathtospreadsheet = '/home/danc/python/data/SignalSpaceFilter/test.csv'
    sadscript(pathtospreadsheet)

'''
write avg
p.data.hdr.event_data[0].start_lat = array([0],dtype=float32)
p.data.hdr.epoch_data = [p.data.hdr.epoch_data[0]]
p.data.hdr.epoch_data[0].expected_iti = array([.02])
p.data.hdr.epoch_data[0].actual_iti = array([.02])
p.data.hdr.epoch_data[0].epoch_duration = array([.02])
p.data.hdr.epoch_data[0].pts_in_epoch = array([17])
p.data.hdr.header_data.total_epochs = array([1])

d = readwrite.readdata('SADpi-1113e,rfDC,bahe001-1PP,x,f.1hp,o,x,bahe001-1LA40results.pym')
p = d['projepochs']
a = mean(p,axis=1)
c = []
for i in range(size(p,1)):
    c.append(corrcoef(a,p[:,i])[0,1])
'''


def get_list():

    lst = []
    search4 = 'sf_tft'
    search4 = 'results'
    search4 = 'ssp_tft'

    for i in os.listdir('.'):
        if i.rfind(search4) != -1:
            lst.append(i)

    c = 1
    data = {}
    for i in lst:
        tmp = []
        d = readwrite.readdata(i)
        try:
            i.index('LA')
            S = 'L'
        except:
            S = 'R'
        try:
            #f = nearest.nearest(d.freqs,40)
            #tim = d.timevals - 300
            #ts = nearest.nearest(tim,0)
            #te = nearest.nearest(tim,150)
            #ss = nearest.nearest(tim,200)
            #se = nearest.nearest(tim,500)
            #t40 = mean(abs(d.itcvals[f[0],ts[0]:te[0]]))
            #s40 = mean(abs(d.itcvals[f[0],ss[0]:se[0]]))
            tmp.append(S)
            #tmp.append(t40)
            #tmp.append(s40)
            data[i] = tmp
            tmp.append(abs(d.itcvals))
            data[i] = tmp
        except AttributeError:
            tmp.append(S)
            tmp.append('na')
            tmp.append('na')
            data[i] = tmp
        c = c+1


        if c == 5:
            break

    f = open('file.csv', 'w')
    for i in data.keys():
        f.write(i+';')
        f.write(str(data[i][0])+';')
        f.write(str(data[i][1])+';')
        f.write(str(data[i][2])+'\n')

    f.close()

    scipy.stats.ttest_ind(r,r2,axis=1)

    c = 1
    data = {}
    for i in lst:
        d = readwrite.readdata(i)
        subplot(9,8,c)
        try:
            imshow(abs(d.itcvals),vmin=0,vmax=1)
        except:
            pass

        axis('off')
        j = i.index('e,')
        try:
            i.index('LA')
            S = 'L'
        except:
            S = 'R'
        title(i[j-4:j]+S)
        c = c+1


        if c == 5:
            break







'''


from meg import makesine, timef, nearest
from numpy import *

from pdf2py import pdf
from scipy.linalg import norm
from gui.gtk import filechooser
t = timef.initialize()

fn = filechooser.open('/opt/msw_danc/data/spartan_data0/SAD-1139/')
p = pdf.read(fn[0])
p.data.setchannels('meg')
p.data.getdata(0, p.data.pnts_in_file)

trig = pdf.read(fn[0])
trig.data.setchannels('trig')
trig.data.getdata(0, trig.data.pnts_in_file)
from meg import trigger
uvals,nzind,nz=trigger.vals(trig.data.data_block)
uvals = array([uvals[0]]) #4176
ind=trigger.ind(uvals, nzind,nz)
win = ind[1] - ind[0]

trials = p.data.numofepochs
frames = p.data.data_block.shape[0]/p.data.numofepochs
srate = 1/p.hdr.header_data.sample_period

#get each cycle of response for different Spatial Filter of every 40hz response.
s = srate/40 #the number of samples to skip to align 40hz responses
k = []
for i in ind:
    for j in range(0,20): #20 cycles per 500ms
        k.append(i+round((j+1)*s))

win = k[1] - k[0]
k = array(k,dtype=int)
z = zeros((win,len(k),p.data.numofchannels))
for j in range(0,win):
    z[j] = p.data.data_block[k+j]

avg = mean(z,axis=1)
#avg = avg-avg[0] #dc offset
from meg import offset
avg = offset.correct(avg, start=0,end=win-1)
a = avg[sum(abs(avg),axis=1).argmax()] #peak in response
b = sum(abs(avg),axis=0) #get total power across win
ap = dot(p.data.data_block, a/norm(a))

t.calc(ap, frames=frames, trials=trials, srate=srate,freqrange=[20.0, 90],cycles=[7,.5],timesout=100)


#ssp method
xyz = array([-1.0247*10,-5.005*10,5.0815*10])
qxqyqz = array([2.212,.1517,1.8337])
from meg import leadfield
lf = leadfield.calc(p, p.data.channels, xyz, centerofsphere=[0,0,40])
ssp = sourcespaceprojection.calc(p.data.data_block, L=lf.leadfield, qn=qxqyqz)

'''


'''
A   SAD-1134
A   SAD-1101
A   SAD-1105
A   SAD-1106
A   SAD-1115
A   SAD-1116
A   SAD-1125
A   SAD-1137
A   SADpi-1113
C   SAD-1102
C   SAD-1112
C   SAD-1114
C   SAD-1119
C   SAD-1120
C   SAD-1122
C   SAD-1123
C   SAD-1126
C   SAD-1127
C   SAD-1128
C   SAD-1129
C   SAD-1130
C   SAD-1132
C   SAD-1139
S   SAD-1100
S   SAD-1104
S   SAD-1109
S   SAD-1110
S   SAD-1117
S   SAD-1118
S   SAD-1124
S   SAD-1135
S   SAD-1136
'''
