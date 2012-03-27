#!/usr/bin/env python2
# -*- coding: utf-8 -*-
#
#  untitled.py
#
#  Copyright 2012 dan collins <danc@badbytes.net>
#
#  This program is free software; you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published by
#  the Free Software Foundation; either version 2 of the License, or
#  (at your option) any later version.
#
#  This program is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU General Public License for more details.
#
#  You should have received a copy of the GNU General Public License
#  along with this program; if not, write to the Free Software
#  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston,
#  MA 02110-1301, USA.

l = 0
from mri import img_nibabel as img
mra = img.loadimage('anatesttest.nii.gz')

lA = d = dipole.parsereport('E0069Spikes.drf')

del l
for j in arange(d.dips.shape[0]):
    i = d.dips[j]
    try:
        if abs(l - i[0]) > 50:
            print 'y',abs(l - i[0])
            ind = j
            dd[i[0]] = j
    except:
        pass

    print i[0]
    l = i[0]


x = d.dips[:,0]
xx=roll(x,1)
dif = abs(xx-x)

b = dif>10
ind = []
for i in arange(len(b)):
    if b[i] == True:
        ind.append(i)

dd={}
for i in arange(len(ind)):
    dd[round(x[ind[i]]/1000)] = lA.dips[ind[i]:ind[i+1]]#x[ind[i]:ind[i+1]]
    print ind,i

v=(x[ind]/1000).round()

gofscale = .9
sigma = 3
points = lA.dips[:,1:4]*1000
gof_ind = lA.labels.index('GoF')
gof = lA.dips[:,gof_ind]
from meg import dipole2densitynifti

for i in v:#dd.keys():
    mr.nifti.set_filename('fMEG'+str(i)+'.nii.gz')
    points = (dd[i][:,1:4]/100)*1000
    gof = dd[i][:,gof_ind]
    dipoledensityimage = dipole2densitynifti.handler(points,mr,gofscale,gof,sigma)


