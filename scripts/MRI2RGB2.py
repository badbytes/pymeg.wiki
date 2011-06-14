from PIL import Image
from scipy import ndimage
from mri import pydicom2
from numpy import *
from pylab import *


m = pydicom2.read('megspike/', prefix='un_')
m.__importfiles__()

#anatomical scaling
mra = dicom.ReadFile('/tmp/un_EXP2581') #the original space mri 512X512X120
#at slice 53 (mra.InstanceNumber = 53)
#width at thickest is 391-110 pixels. So 281 pixels
#lenght 440-105 = 335 pixels

#overname = 'mental_rhyming'
overname = 'ColorCheckerBoard4Hz'
overname = 'MentalRhyming'
overname = 'VerbGeneration'

d = pydicom2.read(overname+'/', prefix='Seg')
d.__importfiles__()
#d.__createarray__()

#get slice position information
megsliceloc = []
for slice in m.dicomdict[m.dicomdict.keys()[0]]:
    megsliceloc.append(slice.InstanceNumber)

overlaysliceloc = []
for slice in d.dicomdict[d.dicomdict.keys()[0]]:
    overlaysliceloc.append(slice.InstanceNumber)

#get 53 slice
d.dicomdict[d.dicomdict.keys()[0]]overlaysliceloc.index(53)]
s = d.dicomdict[d.dicomdict.keys()[0]][68].PixelArray.reshape(320,212,3)
figure(); imshow(s)

#MentalRhyming Stats
width = 183-22 #161
length = 266-72#194
scaling = 281./width
im = ndimage.affine_transform(mra.PixelArray,array([[scaling,0],[0,scaling]]),(0,0));
figure(); imshow(im)
#first slice of image in fmri is
fmri1st = 22 #22nd slice
anatomical1st = 65 #65th slice
fse = anatomical1st-fmri1st #first slice equivilent
padfront = 72-61 #fmri first slice minus rescaled mri first slice. adding slices to the front of mri

#ColorCheckerBoard4HzStats
w = 176-29
scaling = 281./w
im = ndimage.affine_transform(mra.PixelArray,array([[scaling,0],[0,scaling]]),(0,0));
figure(); imshow(im)
fmri1st = 28 #nd slice
anatomical1st = 57 #57th slice
fse = anatomical1st-fmri1st #first slice equivilent
padfront = 78-55

#VerbGeneration
w = 202-14
scaling = 281./w
im = ndimage.affine_transform(mra.PixelArray,array([[scaling,0],[0,scaling]]),(0,0));
figure(); imshow(im)
fmri1st = 13 #nd slice
anatomical1st = 73 #57th slice
fse = anatomical1st-fmri1st #first slice equivilent
unpadfront = abs(47-68) #in this case no padding but we need to remove slices from the front
#lets add one slice to not break the following code
padfront = 1


#mX = d.reshapedarraydict[d.dicomdict.keys()[0]].max()
x = zeros((padfront,212))
z = zeros((320,212,120))
cnt = 0
for i in m.dicomdict[m.dicomdict.keys()[0]]:
    di = i
    pa = di.PixelArray
    im = ndimage.affine_transform(pa,array([[scaling,0],[0,scaling]]),(0,0));
#affine transform in the X,Y coord.
    n = im[:,fse:212+fse]
    q = vstack((x,n))
    if padfront == 1:
       f = q[unpadfront:320+unpadfront,:]
    else:
       f = q[0:320,:]
    z[:,:,cnt] = f
    cnt = cnt + 1

#create gradient in RGB

mX = z.max()
s = z/mX
s = s*220
e = int16(zeros(append(shape(z),3)))
e[:,:,:,0] = int16(s) #red part of spec
e[:,:,:,1] = int16(s) #red part of spec
e[:,:,:,2] = int16(s) #red part of spec

g = uint8(abs(s-255)) #green part of spec
g[g >= 240] = 0 #zero out values of 255
#e[:,:,:,1] = g


#d = pydicom2.read(overname+'/', prefix='un_')
#d = pydicom2.read('stripped_anatomical/', prefix='un_')
#d.__import__()


#write the embedded data into image
cnt = 0
for j in d.dicomdict[d.dicomdict.keys()[0]]:
   #cnt = cnt + 1
   #if cnt == 61:
       #break
   origdata = j.PixelArray.reshape((320,212,3))
   boole = e[:,:,cnt,:] > 0
   #newdata = uint16(origdata.copy())
   #newdata[boole] = (e[:,:,cnt][boole]/2 + newdata[boole]/2)
   newdata = int16(origdata.copy())
   #newdata = int16(origdata) - int16(e[:,:,cnt])
   newdata[:,:,0] = int16(int16(origdata[:,:,0]) + int16(e[:,:,overlaysliceloc[cnt]-1,0]))
   newdata[:,:,1] = int16(int16(origdata[:,:,1]) - int16(e[:,:,overlaysliceloc[cnt]-1,1]))
   newdata[:,:,2] = int16(int16(origdata[:,:,2]) - int16(e[:,:,overlaysliceloc[cnt]-1,2]))
   newdata[newdata > 255] = 255
   newdata[newdata < 0] = 0
   newdata = uint8(newdata)
   j.PixelData = newdata.tostring();
   j.Modality = j.Modality+'MEG'
   j.StudyDescription = j.StudyDescription+'MEG'
   j.SeriesDescription = j.SeriesDescription+'MEG'
   j.SaveAs(overname+str(cnt)+'.MEG'+.dcm')
   cnt = cnt + 1
   #if cnt == 61:
       #break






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
   #im = uint8(ndimage.affine_transform(data[:,:,i],array([[1.7343,0],[0,1.7343]]),(0,0)));
#affine transform in the X,Y coord.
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
#im = ndimage.affine_transform(pa,array([[1.7343,0],[0,1.7343]]),(0,0));
#affine transform in the X,Y coord.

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
