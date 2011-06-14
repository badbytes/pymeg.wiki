#!/usr/bin/env python

#       pydstvmod.py
#
#       Copyright 2010 dan collins <danc@badbytes.net>
#
#       This program is free software; you can redistribute it and/or modify
#       it under the terms of the GNU General Public License as published by
#       the Free Software Foundation; either version 2 of the License, or
#       (at your option) any later version.
#
#       This program is distributed in the hope that it will be useful,
#       but WITHOUT ANY WARRANTY; without even the implied warranty of
#       MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#       GNU General Public License for more details.
#
#       You should have received a copy of the GNU General Public License
#       along with this program; if not, write to the Free Software
#       Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston,
#       MA 02110-1301, USA.
'''
from gui.gtk import filechooser
fn = filechooser.open('/opt/msw_danc/users/silo/development/ACS_DFA/')
from scripts import pydstvmod
th = filechooser.open('/opt/msw_danc/users/silo/development/ACS_DFA/') #dst file
d = pydstvmod.doall(fn,th[0],'qz','SAD_40hz_HeadShapeCOS_20101202.csv')
#pydstvmod.doall(list of files, path2threshold.dst, vector2flip, spreadsheetfilename)
'''


from numpy import *
import sys

try:
    inputfilelist = sys.argv[1]
    criteriafile = sys.argv[2]
except IndexError:
    print "usage: python pydstvmod.py filelistofdipoletxtfiles criteriatextfile"
    pass #no arguments passed

#p = doall(inputfilelist)
#threshdips = thresholddips(criteriafile, dips2avgre, hemisphere)

def thresholddips(criteriafile, dips2avgre, hemisphere):
    tf = open(criteriafile)
    criteria = tf.readlines()
    dipscut = copy(dips2avgre)
    for i in range(0, len(criteria)-1):
        c = criteria[i].split()
        #print i, c[1], c[2], shape(dipscut)
        try:
            dipscut = dipscut[:,dipscut[i] > float(criteria[i].split()[1])]
            dipscut = dipscut[:,dipscut[i] < float(criteria[i].split()[2])]
            if i == 2: #do extra on y coord
                #print 'hemisphere:',hemisphere,shape(dipscut)
                #print  dipscut[i], dipscut[11]
                if hemisphere == 'rhem':
                    dipscut = dipscut[:,dipscut[i] < float(criteria[i].split()[3])]
                    #print shape(dipscut)
                elif hemisphere == 'lhem':
                    #print 'lhem sel',float(criteria[i].split()[4])
                    #print shape(dipscut)
                    dipscut = dipscut[:,dipscut[i] > float(criteria[i].split()[4])]
                    #print shape(dipscut)
                    #print dipscut[i]
        except IndexError:
            #print 'no dipoles meet criteria in'
            pass
            #return dipscut, criteria

    return dipscut, criteria


def gethemisphere(filename):
    #if filename[-4::] == 'lhem':
    return filename[-4::]

def doall(inputfilelist,criteriafile,angle2flip,fileoutname, bestparm=None):
    fileout = open(fileoutname,'w')
    #write header
    writeheader(fileout)

    for i in inputfilelist:
        f = open(i)
        print 'working on:', i
        z = f.readlines()
        z = reformat_header(z)
        fileout.write(i.split('/')[-1]+';') #filename
        if i.find('contralateral') != -1:
            fileout.write('contralateral;')
        if i.find('ipsilateral') != -1:
            fileout.write('ipsilateral;')
        writeinfo(z,fileout) #writing comment bits
        hem = gethemisphere(i)
        fileout.write(hem+';') #write the hemisphere
        #d,h = getdiparray(z)
        #print 'd',d,'h',h
        #if d == -1 and h == -1: #no dipoles
        try:
            d,h = getdiparray(z)

            #fileout.close()
            #return d
            try:
                if bestparm == 'GOF':
                    print 'doing'
                    #print d[:,11],d[:,11].max()

                    d = d[d[:,11].argmax()]

                    d.tofile(fileout,sep=";",format="%s")
                    fileout.write('\n')
                else:
                    p = getpeaks(d)
                    if type(criteriafile) == list and len(criteriafile) == 1:
                        criteriafile = criteriafile[0]
                    elif type(criteriafile) == str:
                        pass
                    else:
                        print 'problem interpreting criteria file. exiting'

                    t,c = thresholddips(criteriafile, p, hem)

                    try:
                        a = averagedips(t,angle2flip,fileout)
                    except IndexError: #no dipoles meet criteria
                        pass
                        fileout.write('\n')
            except TypeError:
                print 'no peaks'
                fileout.write('\n')
        except TypeError:
            print 'no dipoles'
            fileout.write('\n')

    fileout.close()
    #return a

def writeheader(fo):
    #fo.write('Subject_Scan_Session_Run_pdffile;Comment;CentCh;COS;ChannelUsed; Noise,NumDipsAvg,Stdev;Latency;X;Y;Z;Qx+;Qy+;Qz;Radius;Q;RMS;Corr;Gof;Iter\n')
    fo.write('Subject_Scan_Session_Run_pdffile;Side;Comment;CentCh;ChannelUsed;COS;Noise;Hem;NumDipsAvg;Latency;X;Y;Z;Qx+;Qy+;Qz+;Radius;Q;RMS;Corr;Gof;Iter;stdLatency;stdX;stdY;stdZ;stdQx+;stdQy+;stdQz+;stdRadius;stdQ;stdRMS;stdCorr;stdGof;stdIter\n')

def writeinfo(z,fileout):
    headerkeys = ['run comment:','Center Channel:','Center Of Sphere:','Channel Group Used:','Average Noise']
    for j in range(0,len(z)):
        for h in headerkeys:
            try:
                z[j].index(h)
                w = z[j].split(':')
                #print w
                fileout.write(w[1].strip('\n')+';')
                break
            except:
                pass

def getdiparray(inputdata):
    z = inputdata
    h = 'EPOCH 1'

    for j in range(0,len(z)):
        try:
            z[j].index(h)
            ind = j+1
        except ValueError:
            pass


    try:
        dipheader = ind-3
    except UnboundLocalError: #no ind, so missing field EPOCH 1
        return
    try:
        numofcolumns = len(z[ind].split())
    except IndexError: #no dipoles
        return #-1,-1

    diparray = zeros(((len(z) - ind),numofcolumns))
    cnt = 0
    for i in range(ind,len(z)):
        diparray[cnt] = z[i].split()
        cnt = cnt + 1
    return diparray,dipheader

def getpeaks(diparray):
    rms = diparray[:,9]
    peakind = []
    for r in range(0,len(rms)):
        try:
            if rms[r] - rms[r+1] < 0:
                direction = 'up'
            try:
                if rms[r] - rms[r+1] > 0 and direction == 'up':
                    direction = 'down'
                    peakind.append(r)
            except UnboundLocalError: #first sample goes down so ignore
                pass
        except IndexError: #last item
            pass


    dips2avg = array([])
    for i in peakind:
        dips2avg = append(dips2avg,(diparray[i]))
    if peakind == []: #no dipoles
        return
    dips2avgre = dips2avg.reshape((len(dips2avg)/len(peakind),len(peakind)),order='F')
    return dips2avgre

def averagedips(d,angle2flip,fileout):
    #get vector2flip and if its negative, flip sign of qx,qy,qz
    if angle2flip == 'qx':
        b = d[4]<0
    if angle2flip == 'qy':
        b = d[5]<0
    if angle2flip == 'qz':
        b = d[6]<0

    d[4][b] = d[4][b] * -1
    d[5][b] = d[5][b] * -1
    d[6][b] = d[6][b] * -1

    #do some quick stats
    s = std(d,axis=1)
    #s.tofile(fileout,sep=";",format="%s")
    #fileout.write(s)
    fileout.write(str(size(d,1))+';') #write the number of dipoles averaged
    a = average(d,axis=1)
    a.tofile(fileout,sep=";",format="%s")
    fileout.write(';')
    s.tofile(fileout,sep=";",format="%s")
    fileout.write('\n')
    return d

#def best_dipole(d,fileout):






#-----------------------------------------------------HEADER REFORMAT-----------------------
def reformat_header(headerdata):
    #Fix some lines to get formatting consistent.
    z = headerdata
    headerkeysfix = ['min','max']
    for j in range(0,len(z)):
        for h in headerkeysfix:
            try:
                z[j].index(h)
                z[j] = z[j].replace(' ',':')
                break
            except ValueError:
                pass

    headerkeysfix = ['Center Channel']
    for j in range(0,len(z)):
        for h in headerkeysfix:
            try:
                z[j].index(h)
                z[j] = z[j].split(' ')[0]+' '+z[j].split(' ')[1]+':'+z[j].split(' ')[2]
                break
            except ValueError:
                pass

    headerkeysfix = ['Channel Group Used','Center Of Sphere']
    for j in range(0,len(z)):
        for h in headerkeysfix:
            try:
                z[j].index(h)
                zr = z[j+1].replace(':',',')
                z[j] = z[j].rstrip('\n')+':'+zr#+z[j+1]
                break
            except ValueError:
                pass

    headerkeysfix = ['Number of Channels Actually used in Dipole Fit']
    for j in range(0,len(z)):
        for h in headerkeysfix:
            try:
                z[j].index(h)
                z[j] = z[j].replace('=',':')
                break
            except ValueError:
                pass

    headerkeysfix = ['Average Noise']
    for j in range(0,len(z)):
        for h in headerkeysfix:
            try:
                z[j].index(h)
                z[j] = z[j].replace('Average Noise','Average Noise:')
                break
            except ValueError:
                pass

    #get all comments on the same line
    h = 'min:'
    for k in range(0,len(z)):
        try:
            z[k].index(h)
            ind = k
        except ValueError:
            pass

    h = 'run comment:'
    for j in range(0,len(z)):
        try:
            z[j].index(h)
            for jj in range(j+1,ind):
                #print z[j].rstrip('\n')+z[jj]
                z[j] = z[j].rstrip('\n')+z[jj]
            break
        except ValueError:
            pass

    return z

#-------------------------------------------------END OF REFORMATTING-----------------------------------------

try:
    sys.arg[1]
    p = doall(inputfilelist,criteriafile)
except:
    pass
