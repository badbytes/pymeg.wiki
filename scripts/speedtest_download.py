#!/usr/bin/python2

#download speedtest

import time
import urllib2

url = 'https://docs.google.com/uc?id=0B-NivqhwLavtNDZhYjA3YzUtNjU2MC00ZmQ3LThjOWItMzgwY2ZkZWJlYTAx&export=download&hl=en_US'

response = urllib2.urlopen(url)
ts = time.time()
data = response.read()
te = time.time()

speed = (len(data)/1048)/(te-ts)
elapsedtime = te-ts
date = time.strftime('%Y%m%d%H%M%S')
f = open('/home/danc/download_speedtest_results_remote.txt', 'r+')
f.seek(0,2) #go to end of file
f.write(date+': '+str(speed)+' kB/sec : '+str(elapsedtime)+' seconds : url :'+url[0:25]+'\n')
f.close()

url = 'http://140.226.147.13/1mb.file'

response = urllib2.urlopen(url)
ts = time.time()
data = response.read()
te = time.time()

speed = (len(data)/1048)/(te-ts)
elapsedtime = te-ts
date = time.strftime('%Y%m%d%H%M%S')
f = open('/home/danc/download_speedtest_results_local.txt', 'r+')
f.seek(0,2) #go to end of file
f.write(date+' : '+str(speed)+' kB/sec : '+str(elapsedtime)+' seconds : url :'+url+'\n')
f.close()

url = 'https://github.com/badbytes/pymeg/blob/master/data/MNI_mat.pym'

response = urllib2.urlopen(url)
ts = time.time()
data = response.read()
te = time.time()

speed = (len(data)/1048)/(te-ts)
elapsedtime = te-ts
date = time.strftime('%Y%m%d%H%M%S')
f = open('/home/danc/download_speedtest_results_github.txt', 'r+')
f.seek(0,2) #go to end of file
f.write(date+' : '+str(speed)+' kB/sec : '+str(elapsedtime)+' seconds : url :'+url+'\n')
f.close()

#echo test | mailx -r dan.collins@ucdenver.edu -s 'test' dan.collins@ucdenver.edu

'''
f = open('/home/danc/download_speedtest_results_local.txt', 'r')
s=[];t=[]
r = f.readlines()
for i in r:
    s.append(float(i.split(':')[1].split(' ')[1]))
    t.append(int(i.split(':')[0]))

'''
