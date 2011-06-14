Compute the leadfield for source space grid points.

To compute the leadfield we need the data file name, channel indexes returned by the 'channel' module, and one or more source grid points (x,y,z location in the patients headframe).

    #!python
    from pdf2py import channel
    from meg import leadfield
    from numpy import *
    datapdf = ('/home/danc/programming/python/data/0611SEF/e,rfhp1.0Hz,n,x,baha001-1SEF,f50lp')

    ch=channel.index(datapdf, 'meg')
    grid=array([[10,50,80]]) #units are in mm
    lf=leadfield.calc(datapdf, ch, grid)

now if we wish to view the distribution of leadfield in the x,y, or z vector, simply use the megcontour module

    #!python
    from meg import megcontour
    megcontour.display(lf.leadfield[0,:,0], ch.chanlocs)

this is the distribution of the first column of the leadfield, or the x direction of the leadfield for that grid point.
attachment:lfcontour.png

How to complete  [:pymeg-sourcespace-projection:sourcespace projections]

Alternatively, if you want to calculate the leadfields using an stripped mri as a source space container, see [:pymeg-mri-tools:mri-tools]

