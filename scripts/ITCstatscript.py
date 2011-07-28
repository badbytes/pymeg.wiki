import os
from pdf2py import readwrite
from numpy import *
from pylab import *
from meg import nearest
'''
#These are the ids for SSP, which has the fewest numbers
ids = [] #restrict analysis to only those who had data in normal dfa process
for i in range(0,len(data_dict['filenames'])):
    ids.append(data_dict['filenames'][i].split('40')[0])

search4 = 'ssp_tft'
datatype = 'itcvals' #'P'
lst = ITCstatscript.get_lst(search4);
diag = ITCstatscript.get_diag('SAD_diag.txt');
d = ITCstatscript.read_data(lst, diag, 'itcvals');
data_dict = ITCstatscript.build_dict(d)

datatype = 'itcvals' #'P'
methtype = 'ssp_tft'
lst = ITCstatscript.get_lst(methtype);
diag = ITCstatscript.get_diag('SAD_diag.txt');
d = ITCstatscript.read_data(lst, diag, datatype); #or for power d = ITCstatscript.read_data(lst, diag, 'P')
data_dict = ITCstatscript.build_dict(d)
readwrite.writedata(data_dict, methtype+'_'+datatype+'_datadict')

#Get ids that match SSP process
curids = [] #get current ids

for i in range(0,len(data_dict['filenames'])):
    curids.append(data_dict['filenames'][i].split('40')[0])

ind = []
for i in ids:
    try:
        ind.append(curids.index(i))
    except ValueError:
        print 'skipping', i
avg??? = mean(data_dict['data'][ind][:,15],axis=0)
readwrite.writedata(ind, 'ssp_sigsp_index_to_compare')
###readwrite.writedata(data_dict, 'sfc_tft_data_dict')

ITCstatscript.plot_data(data_dict)



-------------------
from scripts import ITCstatscript
search4 = '0SigSF_FFT_TFT'
datatype = 'itcvals' #'P'
diag = 'SAD_diag.txt'
dd = ITCstatscript.script_all('0SigSF_FFT_TFT', 'itcvals', 'SAD_diag.txt')



'''
<<<<<<< Updated upstream
def script_all(search4, datatype, diag_txt):
    lst = get_lst(search4);
    diag = get_diag(diag_txt);
    d = read_data(lst, diag, datatype);
=======
def script_all(search4):
    lst = get_lst(search4);
    diag = get_diag('SAD_diag.txt');
    d = read_data(lst, diag, 'itcvals');
>>>>>>> Stashed changes
    data_dict = build_dict(d)
    return data_dict


def get_lst(searchstring):
    lst = []
    search4 = searchstring
    #search4 = 'sf_tft'
    #search4 = 'results'
    #search4 = 'ssp_tft'

    for i in os.listdir('.'):
        if i.rfind(search4) != -1:
            lst.append(i)

    return lst


def get_diag(diagfile):
#get diagnosis dict
    f = open(diagfile) #('../SAD_diag.txt')
    diag = {}
    for j in f.readlines():
        diag[j.split()[1]] = j.split()[0]
    return diag

def read_data(lst,diag, data_type):
    '''data_type="itcvals"
    or
    data_type = "power"
    or
    data_type = "plog"    '''

    c = 1
    data = {}
    for i in lst:
        tmp = []
        d = readwrite.readdata(i)
        print 'reading file',i
        try:
            i.index('LA')
            S = 'L'
        except:
            S = 'R'
        try:

            tmp.append(diag[i.split('e,')[0]])
            tmp.append(S)
            if data_type == 'itcvals':
                tmp.append(abs(d.itcvals))
            else:
                try:
                    tmp.append(eval('d.'+data_type))

                except:
                    try:
                        tmp.append(eval('d["'+data_type+'"]'))
                    except TypeError:
                        #no data
                        pass

            data[i] = tmp
        except AttributeError:
            print 'cant find anything'
            tmp.append(diag[i.split('e,')[0]])
            tmp.append(S)
            tmp.append('na')
            tmp.append('na')
            data[i] = tmp
        c = c+1
        #if c == 5:
            #break
    return data
            #f = nearest.nearest(d.freqs,40)
            #tim = d.timevals - 300
            #ts = nearest.nearest(tim,0)
            #te = nearest.nearest(tim,150)
            #ss = nearest.nearest(tim,200)
            #se = nearest.nearest(tim,500)
            #t40 = mean(abs(d.itcvals[f[0],ts[0]:te[0]]))
            #s40 = mean(abs(d.itcvals[f[0],ss[0]:se[0]]))
            #tmp.append(t40)
            #tmp.append(s40)


#GET ITC
def build_dict(d):
    try: #3D
        a = zeros((len(d.keys()),size(d[d.keys()[0]][2],0),size(d[d.keys()[0]][2],1)))
    except IndexError:
        #2D
        a = zeros((len(d.keys()),size(d[d.keys()[0]][2],0)))
    print 'init array size', a.shape
    j = 0
    DIAG = [];SIDE = []; FILENAME = []
    for i in d.keys():
        print i
        try:
            a[j] = d[i][2]
            FILENAME.append(i)
            DIAG.append(d[i][0])
            SIDE.append(d[i][1])
            j = j +1
        except (ValueError,IndexError):
            print 'error'
            a = delete(a,j,0)

    ind = argsort(FILENAME)
    fn = array(FILENAME)[ind]
    si = array(SIDE)[ind]
    di = array(DIAG)[ind]
    da = a[ind]

    data_dict = {'data':da, 'filenames':fn,'sideofstim':si,'diagnosis':di}
    return data_dict

def build_avg(data_dict):
    t = readwrite.readdata(data_dict['filenames'][0])
    f = nearest.nearest(t.freqs,40)
    #get 40hz data only
    row_data = data_dict['data'][:,f]

    return row_data


def plot_data(data_dict):
    s = ceil(sqrt(len(data_dict['data'])));
    figure()
    for i in range(0,len(data_dict['data'])):
        subplot(s,s,i+1)
        imshow(flipud(data_dict['data'][i]),vmin=0, vmax=1)
        axis('off')
        title(data_dict['filenames'][i][4:10]+data_dict['sideofstim'][i]+data_dict['diagnosis'][i])
    show()

def plot_megcontour(data_dict):
    pass
    #for i in data_dict['data']

'''
#get 40hz data only
for i in range(0,size(data_dict['data'],0)):
    f = nearest.nearest(t.freqs,40)
    itc40[i] = data_dict['data'][0][f]
#FFA500
avgsinglechannelitc40hz = mean(data_dict['data'][:,15],axis=0)

'''



'''
#STATS
S = []
for jj in data.keys():
    if data[jj][0] == 'S':
        S.append(data[jj][2])
sh = S[0].shape
Ss = zeros((len(S),sh[0],sh[1]))
for jj in range(0, len(S)):
    Ss[jj] = S[jj]


x = []
results = {}
diagkey = ['C','S','A']
for k in diagkey:
    x = []
    for m in data.keys():
        if data[m][0] == k:
            x.append(data[m][2])
    sh = x[0].shape
    ss = zeros((len(x),sh[0],sh[1]))
    for n in range(0, len(x)):
        ss[n] = x[n]
    results[k] = ss

#STATS

#looping
lst = [sspitc,ssfwhitc,ssfcontitc,ssffftitc]
titles = ['sspitc','ssfwhitc','ssfcontitc','ssffftitc']

diag_compared = ['C','S']
diag_compared = ['C','A']

sides = ['L','R']

x = readwrite.readdata('SADpi-1113e,rfDC,bahe001-1PP,x,f.1hp,o,x,bahe003-1RA40SigSF_FFT_TFT.pym')
extent=int(x.timevals[0]), int(x.timevals[-1]),int(x.freqrange[1]),int(x.freqrange[0])

cnt = 0
fnum = 0
for i in lst:
    fnum = fnum + 1
    for j in sides:
        cnt = cnt + 1
        x,y = i['data'][(i['diagnosis']==diag_compared[0])*(i['sideofstim']==j)],i['data'][(i['diagnosis']==diag_compared[1])*(i['sideofstim']==j)]
        sts = stats.ttest_ind(x,y, axis=0)
        subplot(len(lst),2,cnt)
        imshow(sts[1],extent=extent,aspect='auto',vmax=.05)
        title(titles[fnum-1]+j)




from scipy import stats
a = ITCstatscript.build_avg(t).squeeze()
t = readwrite.readdata('sfwh_tft_data_dict.pym')

dc = ['C','S']
side = 'L'
x,y = t['data'][(t['diagnosis']==dc[0])*(t['sideofstim']==side)],t['data'][(t['diagnosis']==dc[1])*(t['sideofstim']==side)]

x = a[(t['diagnosis']==dc[0])*(t['sideofstim']==side)]

x,y = a[(t['diagnosis']==dc[0])*(t['sideofstim']==side)],a[(t['diagnosis']==dc[1])*(t['sideofstim']==side)]
x,y = a[t['diagnosis']==dc[0]],a[t['diagnosis']==dc[1]]; #40hz ITC
x,y = a[t['diagnosis']==dc[0]],a[t['diagnosis']==dc[1]]; #40hz ITC
x,y = t['data'][t['diagnosis']==dc[0]],t['data'][t['diagnosis']==dc[1]]; #all freqs
sts = stats.ttest_ind(x,y, axis=0)
extent=int(t.timevals[0]), int(t.timevals[-1]),int(t.freqrange[1]),int(t.freqrange[0])
extent=int(k.timevals[0]), int(k.timevals[-1]),int(k.freqrange[1]),int(k.freqrange[0])

imshow(sts[1],extent=extent,aspect='auto')
(t['diagnosis']==dc[0])*(t['sideofstim']==side)
plot(times,sts[1]);

legend(['CvsS_LS','CvsS_RS', 'CvsA_LS','CvsA_RS'],loc=0)

#avg at 40hz
a = ITCstatscript.build_avg(t)
sts_40hz = stats.ttest_ind(a[t['diagnosis']=='S'],a[t['diagnosis']=='C'], axis=0)
sts_allfreqs = stats.ttest_ind(t['data'][t['diagnosis']=='S'],t['data'][t['diagnosis']=='C'], axis=0)


#averages by diag

sigsp = readwrite.readdata('sfwh_tft_data_dict.pym')
ssp = readwrite.readdata('ssptft_data_dict.pym')
assp = ITCstatscript.build_avg(ssp).squeeze()
asigsp = ITCstatscript.build_avg(sigsp).squeeze()[ind]

a = asigsp; t = sigsp
asigsp_cl = a[(t['diagnosis'][ind]=='C')*(t['sideofstim'][ind]=='L')]
asigsp_cr = a[(t['diagnosis'][ind]=='C')*(t['sideofstim'][ind]=='R')]
asigsp_sl = a[(t['diagnosis'][ind]=='S')*(t['sideofstim'][ind]=='L')]
asigsp_sr = a[(t['diagnosis'][ind]=='S')*(t['sideofstim'][ind]=='R')]

a = assp; t = ssp
assp_cl = a[(t['diagnosis']=='C')*(t['sideofstim']=='L')]
assp_cr = a[(t['diagnosis']=='C')*(t['sideofstim']=='R')]
assp_sl = a[(t['diagnosis']=='S')*(t['sideofstim']=='L')]
assp_sr = a[(t['diagnosis']=='S')*(t['sideofstim']=='R')]


#TESTING of projections
from
fn = '/opt/msw_danc/data/spartan_data0/SAD-1132/SAD-AUDSEF/07%27%10@10:27/2/e,rfDC,bahe001-1PP,f.1hp,o,x,bahe003-1RA40'
grid=array([-7.38,29.66,51.59]), centerofsphere=[0.9,-32.27,32.5])
grid=array([-7.5,36.2,46.3]), centerofsphere=[3.2,-10,29.9])

fn = '/opt/msw_danc/data/spartan_data0/SAD-1126/SAD-AUDSEF/07%27%10@10:27/2/e,rfDC,bahe001-1PP,f.1hp,o,x,bahe003-1RA40'
rn = 'SAD-1126e,rfDC,bahe001-1PP,f.1hp,o,x,bahe003-1RA40results.pym'
#DFA params
grid=array([-0.2772173913,5.2767826087,5.0132173913])*10
centerofsphere=array([0.003549, -0.033425, 0.028095])*1000
qn = [0.6037826087,-0.6046956522,2.5542608696]



p = pdf.read(fn)
p.data.setchannels('meg')
p.data.getdata(0, p.data.pnts_in_file)
t = timef.initialize()
trials = p.data.numofepochs
frames = p.data.data_block.shape[0]/p.data.numofepochs
srate = 1/p.hdr.header_data.sample_period
ion()
figure()
ti = []
ti.append('original ssp')
lf = leadfield.calc(p,p.data.channels, grid=grid, centerofsphere=centerofsphere)
ssp = sourcespaceprojection.calc(p.data.data_block, L=lf.leadfield, qn=qn)
t.calc(ssp, frames=frames, trials=trials, srate=srate,freqrange=[20.0, 90],cycles=[7,.5],timesout=100)
subplot(3,3,1); t.tftplot(type='itc',vmin=0,vmax=1);title(ti)
readwrite.writedata(t, ti[-1])

ti.append('ssp from DFA from left hem at ind #11 of window')
lf = leadfield.calc(p,p.data.channels, grid=array([-7.5,36.2,46.3]), centerofsphere=[3.2,-10,29.9])
ssp = sourcespaceprojection.calc(p.data.data_block, L=lf.leadfield, qn=[1.02,-0.23,1.32])
t.calc(ssp, frames=frames, trials=trials, srate=srate,freqrange=[20.0, 90],cycles=[7,.5],timesout=100)
subplot(3,3,2); t.tftplot(type='itc',vmin=0,vmax=1);title(ti)
readwrite.writedata(t, ti[-1])


ti.append('SSF from index 16 which is the peak RMS in the avg')
r = readwrite.readdata(rn)
ap = r['projection']
t.calc(ap, frames=frames, trials=trials, srate=srate,freqrange=[20.0, 90],cycles=[7,.5],timesout=100)
subplot(3,3,3); t.tftplot(type='itc',vmin=0,vmax=1);title(ti)
readwrite.writedata(t, ti[-1])

ti.append('SSF from index 16 restricted to left hemisphere')
chinfo = p.data.channels.chanlocs
chinfo = r['channelinfo'].chanlocs
chz = chinfo[1] > 0 #only left side
a = copy(r['filter'])
a[chz] = 0
ap = dot(p.data.data_block, a/norm(a))
t.calc(ap, frames=frames, trials=trials, srate=srate,freqrange=[20.0, 90],cycles=[7,.5],timesout=100)
subplot(3,3,4); t.tftplot(type='itc',vmin=0,vmax=1);title(ti)
readwrite.writedata(t, ti[-1])

ti.append('SSF from index 11 WH projection')
a = r['40hzavg'][11]
ap = dot(p.data.data_block, a/norm(a))
t.calc(ap, frames=frames, trials=trials, srate=srate,freqrange=[20.0, 90],cycles=[7,.5],timesout=100)
subplot(3,3,5); t.tftplot(type='itc',vmin=0,vmax=1);title(ti)
readwrite.writedata(t, ti[-1])

ti.append('SSF from index 11 left hem projection')
a[chz] = 0
ap = dot(p.data.data_block, a/norm(a))
t.calc(ap, frames=frames, trials=trials, srate=srate,freqrange=[20.0, 90],cycles=[7,.5],timesout=100)
subplot(3,3,6); t.tftplot(type='itc',vmin=0,vmax=1);title(ti)
readwrite.writedata(t, ti[-1])

figure()
for i in ti:
    t = readwrite.readdata(i+'.pym')
    f = nearest.nearest(t.freqs,40)
    plot(t.timevals-300,abs(t.itcvals)[f][0])

legend(ti)

'''










