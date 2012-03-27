
from pdf2py import pdf
from meg import tigger
from gui.gtk import filechooser

fn = filechooser.open()

p = pdf.read(fn[0])
p.data.setchannels('trig')
p.data.getdata(0,p.data.pnts_in_file)

uvals,nzind,nz=trigger.vals(p.data.data_block)

i = trigger.zero_to_nonzero_ind(p.data.data_block,uvals)

out = p.data.pid + '_' + p.data.scan + '_' + p.data.session + '_' + p.data.run + '.txt'
f = open(out, 'w')

x = {}
for t in i.keys():
    x[t] = i[t]/p.data.srate
    f.write(str(t)+':   ')
    print t
    around(x[t],2).tofile(f,sep=",",format="%s")
    f.write('\n')

p = pdf.read(fn[0])
p.data.setchannels('ext')
if len(p.data.channels.indexlist) != 0:
    print 'writing external'
    p.data.getdata(0,p.data.pnts_in_file)
    X1 = trigger.event_detection(p.data.data_block[:,0], p.hdr.header_data.sample_period, 1.5,.05,.5)/p.data.srate
    X2 = trigger.event_detection(p.data.data_block[:,1], p.hdr.header_data.sample_period, 1.5,.05,.5)/p.data.srate
    f.write('X1:   ')
    around(array(X1),2).tofile(f,sep=",",format="%s")
    f.write('\n')
    f.write('X2:   ')
    around(array(X2),2).tofile(f,sep=",",format="%s")

f.close()


