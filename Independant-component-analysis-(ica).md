Load some data

from numpy import *
from gui import file
from pdf2py import pdf
fn = file.open()

p = pdf.read(fn[0])
p.data.setchannels('meg')
p.data.getdata(0, p.data.pnts_in_file)

Train and execute MDP ica node

    import mdp
    ica = mdp.nodes.FastICANode(white_comp=30)
    ica.train(p.data.data_block)
    comp = ica.execute(p.data.data_block)

Maybe remove some components

    compind2rem = array([2,4,5,6])
    comp[:,compind2rem] = 0

And reconstruct data with eliminated components removed

    ip = dot(comp,ica.get_recmatrix())
    ipr = reshape(ip, (size(ep,0),size(ep,1),size(ep,2)), order='F')

Average result

    ipm = mean(ipr,axis=1)
    from meg import offset
    ipm = offset.correct(ipm, 0,50)

