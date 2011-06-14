
from pdf2py import pdf
from gui import pysel
from meg import weightfit
from meg import dipole
from mri import img, transform
from nifti import *
from numpy import *
from pdf2py import readwrite
from scipy import ndimage



#fn = pysel.start() #selecting all files
fn = readwrite.readdata('/home/danc/vault/decrypted/programming/python/data/0824Tono/0824fnlist.pym')

nim = img.read('/home/danc/data/standardmri/ch2T.nii.gz')
aal = img.read('/home/danc/data/standardmri/aalT.nii.gz')
bet = img.read('/home/danc/data/standardmri/ch2betT.nii.gz')

#dec = img.decimate(bet, 10)
lpa=eval(nim.description)[0]
rpa=eval(nim.description)[1]
nas=eval(nim.description)[2]


avgfiles = []
bestfit = {}
bestfit['fn'] = []
bestfit['ica'] = []
bestfit['Lgof'] = []
bestfit['Lxyz'] = []
bestfit['Rgof'] = []
bestfit['Rxyz'] = []
bestfit['LDensity'] = []
bestfit['RDensity'] = []


    #
    
for a in fn:
    p = pdf.read(a)
    p.data.setchannels('meg')
    p.data.getdata(0,p.data.pnts_in_file)
    p.data.channels.getposition()
    from meg import bss
    i = bss.ICA()
    i.fastICA(p.data.data_block, 1) #most of varience
    indleft = p.data.channels.sensorpos.chlpos[:,1]>0
    indright = p.data.channels.sensorpos.chlpos[:,1]<0
    wleft = weightfit.bestfit(a, i.I['A'][0], indleft)
    bestfit['fn'].append(a)
    bestfit['ica'].append(i.I)
    
    bestfit['Lgof'].append(wleft.gof)
    bestfit['Lxyz'].append(wleft.bestfit)
    
    wright = weightfit.bestfit(a, i.I['A'][0], indright)
    bestfit['Rgof'].append(wright.gof)
    bestfit['Rxyz'].append(wright.bestfit)
    
    Lden = dipole.density(vstack(bestfit['Lxyz']))
    Rden = dipole.density(vstack(bestfit['Rxyz']))
    bestfit['LDensity'].append(Lden)#,axis=0)
    bestfit['RDensity'].append(Rden)#,axis=0)
    
    xyz = transform.meg2mri(lpa,rpa,nas,wleft.bestfit) #convert cm to mm
    xyzscaled = (xyz/ nim.voxdim[::-1]).T
    dimg = dipole.val2img(nim.data, Lden, xyzscaled)
    
    
    f = ndimage.gaussian_filter1d(dimg, 2*1/ nim.voxdim[2], axis=0)
    f = ndimage.gaussian_filter1d(f, 2*1/ nim.voxdim[1], axis=1)
    f = ndimage.gaussian_filter1d(f, 2*1/ nim.voxdim[0], axis=2)
    
    tono = NiftiImage(f)
    tono.updateFromDict(nim.header)
    print 'saving----------------'+a+'tono.nii.gz'
    tono.save(a+'tono.nii.gz')
    
    
    avgfiles.append(p.data.data_block)
    

#~ 
#~ 
#~ avgruns = mean(avgfiles, axis=0)
#~ from meg import bss
#~ i = bss.ICA()
#~ i.fastICA(avgruns, 1) #most of varience
#~ indleft = p.data.channels.sensorpos.chlpos[:,1]>0
#~ indright = p.data.channels.sensorpos.chlpos[:,1]<0
#~ wright = weightfit.bestfit(fn[0], i.I['A'][0], indright)
#~ wleft = weightfit.bestfit(fn[0], i.I['A'][0], indleft)
#~ 
#~ from meg import grid
#~ gr = grid.sphere(wright.bestfit, 20,2)
#~ gl = grid.sphere(wleft.bestfit, 20,2)
#~ 
#~ 
#~ def sourcespacemake():
    #~ nim = img.read('/home/danc/data/standardmri/ch2T.nii.gz')
    #~ #nim = img.read('/home/danc/data/standardmri/ch2b.img')
    #~ #nimstripped = img.read('/home/danc/data/standardmri/ch2b_brain.img')
    #~ aal = img.read('/home/danc/data/standardmri/aalT.nii.gz')
    #~ bet = img.read('/home/danc/data/standardmri/ch2betT.nii.gz')
#~ 
#~ 
    #~ dec = img.decimate(bet, 10)
    #~ lpa=eval(nim.description)[0]
    #~ rpa=eval(nim.description)[1]
    #~ nas=eval(nim.description)[2]
    #~ 
    #~ [t,r] = transform.meg2mri(lpa,rpa,nas)
    #~ megxyz = transform.mri2meg(t,r,dec.mrixyz)
    #~ scaledmegxyz = transform.scalesourcespace(fn[0], megxyz, brain='yes')
#~ 
#~ cnt = -1
#~ for f in fn:
    #~ cnt = cnt + 1
    #~ p = pdf.read(j)
    #~ p.data.setchannels('meg')
    #~ p.data.getdata(0,p.data.pnts_in_file)
     #~ 
    #~ #calculate leadfield in standard space
    #~ from meg import leadfield
    #~ lf = leadfield.calc(fn[0], p.data.channels, scaledmegxyz)
#~ 
    #~ from meg import bss
    #~ i = bss.ICA()
    #~ i.fastICA(avgfiles[cnt], 1) #most of varience
    #~ w = weightfit.calc(f, lf.leadfield, i['A'])
    #~ wm = w.corr_mat.max(axis=0)
#~ 
#~ wleft = weightfit.calc(fn[0], lf.leadfield[:,indleft,:], i.I['A'][:,indleft])
#~ wright = weightfit.calc(fn[0], lf.leadfield[:, indright,:], i.I['A'][:, indright])
#~ wm = vstack((wright.corr_mat,wleft.corr_mat )).max(axis=0)
