quick and dirty trigger detection. 

    datapdf = '/home/danc/data/e,rfhp1.0Hz,COH'
    from pdf2py import pdf

    d = pdf.read(fn[0])
    d.data.setchannels('trig')
    d.data.getdata(0, d.data.pnts_in_file)

    from meg import trigger
    uvals,nzind,nz=trigger.vals(d.data.data_block)
    i=trigger.zero_to_nonzero_ind(d.data.data_block, uvals[0])

so the indexes to the start of all nonzero values in the trigger channels are. 

    0, 678, 1356, 2034, 2712
lets plot the trigger channel of this COH file. 

    figure();plot(d.data.data_block);show()
![Triggers](http://140.226.147.13/wiki/megwiki/pymeg-triggerdet?action=AttachFile&do=get&target=trigdetpng.png)

OR to use sliding window threshold detection for something like an analog channel.

In this example I have an external channel from an accelerometer that we used to detect a finger movement.

And this is what the analog signal looks like. 

![Analog](http://140.226.147.13/wiki/megwiki/pymeg-triggerdet?action=AttachFile&do=get&target=accelX1.png)
    from meg import trigger
And using a selection window width of 1.5 seconds and a sliding widow of .05 and a threshold of .3 Volts we create trigger onsets. 
    t1 =  trigger.event_detection(p.data.data_block[:,1], p.hdr.header_data.sample_period, 1.5,.05,.5)
These are the indexes to the new triggers

In [12]: t1

Out[12]: [4689, 8348, 12000, 15666, 19286, 22982, 26647]

And lets see how close they are to the onset of each movement. 

    x = zeros(len(d.data.data_block[:,0]))
    x[t1] = 1
    from pylab import plot,show
    plot(d);plot(x);show()

![Compare1](http://140.226.147.13/wiki/megwiki/pymeg-triggerdet?action=AttachFile&do=get&target=accelX1trig.png)
![Compare2](http://140.226.147.13/wiki/megwiki/pymeg-triggerdet?action=AttachFile&do=get&target=accelX1zoom.png)
