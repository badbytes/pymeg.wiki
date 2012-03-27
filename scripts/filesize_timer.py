import os, datetime, copy
f = open('/tmp/filesize.log','w')
counter = 0
while counter < 100:
    fs = str(os.stat('/home/danc/test.file')[6])
    dn = datetime.datetime.now()
    t = str((dn.second*1000.)+(dn.microsecond/1000.))
    try:
        if fs > lastfs:
            f.write(t);
            f.write(' '+fs+'\n')
    except:
        pass
    f.write(t)
    f.write(' '+fs+'\n')
    lastfs = copy.deepcopy(fs)
    counter=counter+1
    print counter
f.close()
