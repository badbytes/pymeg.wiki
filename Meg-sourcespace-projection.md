Using the imported data (pymeg-data-import), leadfield for a spatial point (pymeg-leadfield-computation), and some directional vector, construct a spatial filter, ie. source space projection.

    #!python
    from pdf2py import data,channel
    from meg import leadfield, sourcespaceprojection
    file='/home/danc/data/e,rfhp1.0Hz,n,x,baha001-1SEF,f50lp'
    ch=channel.index(file, 'meg')
    d=data.read(file)
    d.getdata(0,200, chindex=ch.channelindexhdr)
    grid=array([[1,4,8]])
    lf=leadfield.calc(file, ch, grid)
    qn=array([[-.3, -.3, -.5]])
    ssp=sourcespaceprojection.calc(d.data_block, lf.leadfield, qn)

original data
![butterfly](http://140.226.147.13/wiki/megwiki/pymeg-sourcespace-projection?action=AttachFile&do=get&target=pymegplotdata.png)

source space projected data
![ssp](http://140.226.147.13/wiki/megwiki/pymeg-sourcespace-projection?action=AttachFile&do=get&target=sspSEF.png)

