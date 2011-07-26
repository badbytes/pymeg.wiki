Using the path to datafile, calculate the time-frequency power for one channel using morlet wavelets.

    from meg import timef
    datapdf='/home/danc/data/e,rfhp1.0Hz,COH'

    t = timef.initialize()
    t.calc(datapdf, 'A1', freqrange=[5.0,250])

thats it for now using some predefined values for frequency range and wavelet lengths.

lets plot the mean power across trials.


    from pylab import *
    figure();imshow(real(t.P));show()
![TFT](http://140.226.147.13/wiki/megwiki/pymeg-tft?action=AttachFile&do=get&target=meanpower.png)



or alternatively to plot power for each trial


    figure();imshow(abs(t.tmpallallepochs), aspect=6);colorbar();show()
![tft2](http://140.226.147.13/wiki/megwiki/pymeg-tft?action=AttachFile&do=get&target=morletTFTpower.png)

This was a coil on head file (5 epochs) and we calculated the power of a channel mostly activated on the fourth epoch, however you can see there was also power in the third epoch.


**notes


    figure();imshow(abs(t.P), aspect=7, extent=(int(t.timevals[0]), int(t.timevals[-1]), int(t.freqrange[1]), int(t.freqrange[0])));show()


***
 Phase Locking Factor
 Phase coherence across trials is builtin the timef module, and can be accessed from the object (in this case "t") as itcvals.
 Lets plot the inter-trial phase locking factor

 

 figure();imshow(abs(t.itcvals));colorbar();show()
 ![plf](http://140.226.147.13/wiki/megwiki/pymeg-tft?action=AttachFile&do=get&target=ITC.png)



 Not an impressive figure, but expected results, as each of the coils is energized at spatially different locations in the array, and we are looking at a single channel. So we shouldn't see much phase locking and the driving frequency.

