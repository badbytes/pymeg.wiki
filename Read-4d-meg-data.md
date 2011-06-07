
The 'pdf2py' is the directory in pymeg that has most if not all of the import modules for reading an manipulating 4D format MEG and other 4D files into python.
First load the module.

	from pdf2py import pdf

Set a variable as the file you wish to read
I now have three methods to do this.


1. Commandline

	fn=['/mnt/nfs/comeg8/comeg8_part2/0611/SupineSEFA/02%09%07@11:53/1/e,rfhp1.0Hz,n,x,baha0011SEF,f50lp']

2. Use a wx GUI dialog

	from gui.gtk import filechooser
	fn = filechooser.open()

attachment:fileopen.png

3. Use another wx GUI dialog that allows multiple files from multiple directories to be selected.

	from gui import pysel
	fn = pysel.start()

attachment:pysel2.png


As of July 2009, I've simplified the reading of data and auxiliary files, so that reading headshape, config, data, channels, are all tied together. Below this section, you will find an alternative method to read the data. Its actually more direct, but is the older way.

Ok the new way is to use the pdf module, which ties reading of all those pesky 4D files/headers.


	from pdf2py import pdf
	p = pdf.read(fn[0])

And you get a few things...specifically the config(cfg), header(hdr) and headshape (hs)
	dir(p)
returns
p.__class__   p.__doc__     p.__init__    p.__module__  p.cfg         p.data        p.hdr         p.hs   

You get all the headshape and index points in the p.hs object

	dir(p.hs)
p.hs.__class__      p.hs.__init__       p.hs.fid            p.hs.hdr_npoints    p.hs.hdr_version    p.hs.index_cz       p.hs.index_lpa      p.hs.index_rpa
p.hs.__doc__        p.hs.__module__     p.hs.hdr_checksum   p.hs.hdr_timestamp  p.hs.hs_point       p.hs.index_inion    p.hs.index_nasion

 And at this point the data object, p.data, has a lot of info in it from the header and config file, but still no data.
So, to get the data, we use the setchannels method to set specific channels and then the getdata method to read the data from disk.


	p.data.setchannels('meg')
	p.data.getdata(0,p.data.pnts_in_file)

 To select different channel groups, see the setchannel doc.


In [15]: p.data.setchannels?
Type:		instancemethod
Base Class:	<type 'instancemethod'>
String Form:	<bound method read.setchannels of <pdf2py.data.read instance at 0x2931f80>>
Namespace:	Interactive
File:		/home/danc/programming/python/pymeg/pdf2py/data.py
Definition:	p.data.setchannels(self, chtype)
Docstring:
    chtype = = type of channel (meg | eeg | ref | trig | ext | derived | utility | shorted)


After setting channels, we now have p.data.channels object. For plotting the sensors see [:pymegplotting]

The first argument in getdata, is the starting sample and the second is the end sample. In my example, we read the whole file.

And we should now have the data, all tightly tied to the p object, as p.data.data_block


from numpy import shape
p.data.data_block.shape

''Out[16]: (71200, 246)''

246 MEG channels, and 71200 points read.




