from PIL import Image
from scipy import ndimage
from mri import pydicom2
from numpy import *
from pylab import *


m = pydicom2.read('megspike/', prefix='un_')
m.__import__()

d = pydicom2.read('mental_rhyming/', prefix='un_')
d.__import__()
#d.__createarray__()

#mX = d.reshapedarraydict[d.dicomdict.keys()[0]].max()
x = zeros((11,212))
z = zeros((320,212,120))
cnt = 0
for i in m.dicomdict[m.dicomdict.keys()[0]]:
    di = i
    pa = di.PixelArray
    im = ndimage.affine_transform(pa,array([[1.7343,0],[0,1.7343]]),(0,0)); #affine transform in the X,Y coord.
    n = im[:,43:212+43]
    q = vstack((x,n))
    f = q[0:320,:]
    z[:,:,cnt] = f
    cnt = cnt + 1

#create gradient in RGB

mX = z.max()
s = z/mX
s = s*255
e = uint8(zeros(append(shape(z),3)))
e[:,:,:,0] = uint8(s) #red part of spec
g = uint8(abs(s-255)) #green part of spec
g[g >= 240] = 0 #zero out values of 255
#e[:,:,:,1] = g


d = pydicom2.read('mental_rhyming/', prefix='un_')
d.__import__()
#write the embedded data into image
cnt = 0
for j in d.dicomdict[d.dicomdict.keys()[0]]:
    origdata = j.PixelArray.reshape((320,212,3))
    newdata = origdata.copy()
    boole = e[:,:,cnt,:] > 0
    newdata[boole] = e[:,:,cnt,:][boole] + newdata[boole]
    #e[:,:,cnt,:][boole]
    combdata = origdata + e[:,:,cnt,:]
    #j.PixelData = newdata.tostring();
    #j.SaveAs('test'+str(cnt)+'.dcm')
    cnt = cnt + 1
    if cnt == 55:
        break






#ana = pydicom2.read('stripped_anatomical/', prefix='E')
#ana.__import__()
#ana.__createarray__()


#m = pydicom2.read('megspike/', prefix='un_')
#m.__import__()
##m.__createarray__()
##data = squeeze(m.reshapedarraydict['16:20'])

#mX = data.max()
#s = data/mX
#s = s*255
#z = uint8(zeros((512,512,120,3)))
#z[:,:,:,0] = uint8(s)


#x = uint8(zeros((11,212)))
#rgb = [];t = []
#for i in range(shape(data)[2]): #for each slice
    #im = uint8(ndimage.affine_transform(data[:,:,i],array([[1.7343,0],[0,1.7343]]),(0,0))); #affine transform in the X,Y coord.
    ##break
    #n = im[:,43:212+43]
    #q = vstack((x,n))
    #f = q[0:320,:]
    #t = append(t,f)
    #print i

    ##for j in f.flatten():
        ##rgb = append(rgb,Val2RGB.rgb(j,0,mX))

##r = uint8(rgb)



#for j in
#dfs.PixelData = f.tostring()
#dfs.SaveAs('test.dcm')





    ##rgb = []
    ##for j in f.flatten():
        ##rgb = append(rgb,Val2RGB.rgb(j,0,mX))
    ##r = uint8(rgb)
    ##i.SaveAs(test+'
    ##break






#di = d.dicomdict[d.dicomdict.keys()[0]][61]
#pa = di.PixelArray
#im = ndimage.affine_transform(pa,array([[1.7343,0],[0,1.7343]]),(0,0)); #affine transform in the X,Y coord.

##di.PixelData = f.tostring()
##di.SaveAs('test.dcm')

##im = copy(pa)
##pa = a.PixelArray
##a = d.dicomdict['170410']

##im2 = ndimage.affine_transform(im,array([[1.7343,0],[0,1.7343]]),(0,0));imshow(im2)
#n = im[:,43:212+43]
#x = zeros((11,212))
#q = vstack((x,n))
#f = q[0:320,:]

#df = pydicom2.read('mental_rhyming/', prefix='EXP0061')
#df.__import__()
#df.__createarray__()
##df = pydicom2.read('megspike/', prefix='un_')
#dfs = df.dicomdict[df.dicomdict.keys()[0]][0]
#dfs.PixelData = f.tostring()
#dfs.SaveAs('test.dcm')

#x = []
#for i in f.flatten():
    #x = append(x,Val2RGB.rgb(i,0,6121))


#r = uint8(x)#.reshape((320,212,3)))
##r.reshape((320,212,3))[:,:,0])
##imshow(dfs.PixelArray.reshape((320,212,3)))
#dfs.PixelData = r.tostring();dfs.SaveAs('test1.dcm')
