Projection using column correlation of matrices with leadfield.

A technique of source localization by correlation of any signal matrix and leadfields. The origin and details of this technique can be found here…

Source Localization of EEG/MEG Data by Correlating Columns of ICA Solution with Lead Field Matrix. Hild, K.E.; Nagarajan, S.S.
        
In practice we found as a source localization technique, this method is equivalent in spatial accuracy to a single moving dipole model, but unlike this model, results in a distributed solution. In addition, this technique allows solution of any 2D signal distribution, so it works great on ICA signal matrices, or any other dipolar signal matrix. So unlike and equivalent dipole model or other solution techniques like beamforming and attempting a solution on a mixture of sources with a possible milti-spatial distribution, we can use any unmixing technique to separate signals prior to an inverse solution.

So to get started we need to load the module and 3 arguments, a datafile, leadfields from that data file, and some weight matrix.
        
        from meg import weightfit
        datapdf = ('/home/danc/programming/python/data/0611SEF/e,rfhp1.0Hz,n,x,baha001-1SEF,f50lp')
        
Now we just need some matrix. You could use an ICA component, or some power distribution, or for this demo, we will just use one time sample from the data file we selected.
        
        from pdf2py import pdf 
        from meg import offset
        p = pdf.read('/path2datafile')
        p.data.setchannels('meg')
        p.data.getdata(0, p.data.pnts_in_file)
        p.data.data_block = offset.correct(p.data.data_block)
        
And finally we need the weight matrix. Any signal topography matrix will do. Here we use a timeslice from an arbitrary point in the data (timeslice number index 100).
![butterfly](http://140.226.147.13/wiki/megwiki/pymeg-weightfit?action=AttachFile&do=get&target=averagebutterfly.png)
        
        wmat=p.data.data_block[100,:]
        
what is the topography of this timeslice?
        
        from meg import megcontour
        megcontour.display(wmat, p.data.channels.chanlocs)
        
![contour](http://140.226.147.13/wiki/megwiki/pymeg-weightfit?action=AttachFile&do=get&target=contourslice.png)

compute the leadfields following this documentation.
        [:pymeg-leadfield-computation]
for arrays of grids less than greater than 50 points, it quicker to use leadfield_parrallel (assuming your not a cheap bastard and have more than one core)        
        from meg import leadfield
        lf = leadfield.calc(p.data.channels,grid=array([0,0,100]))

for a sourcespace constrained leadfield calculation based on a stripped mri go here. mri-tools
Run the class 'calc' supplying these three things and thats it.
        
        w=weightfit.calc(datapdf, lf.leadfield, wmat)
        
The result (w.corr_mat) is a correlation coefficient matrix the size of the number of weight matrices you supply "wmat" by the number of leadfield grid points.
So for the above example of a single projection matrix (wmat), we have a solution with the same number of sources as a source space. So if we constructed a sourcespace from an mri and had as in our example 255 non-zero voxels in the source space, our solution would be of shape (1,255). If we had this same number of voxels, but two projection matrices, then it would be (2,255).

![projection](http://140.226.147.13/wiki/megwiki/pymeg-weightfit?action=AttachFile&do=get&target=corr_matfig.png)

Lets take a look at the fit (correlation coefficient) across voxels.
        
So in this example the correlation is best at voxel position 206. At the coordinates of that voxel is
        
        scaledmegxyz[206,:]
        

        ''array([ 0.45877003, 5.24870742, 8.61158832])
        x,y,z = .45,5.2,8.6''

Now, lets look at the result

Construct an mri like sourcespace solution using the correlation weight matrix and the module sourcesolution2img
        
        from mri import sourcesolution2img
        corrimage = sourcesolution2img.build(w.corr_mat, dec)
        
thats it, now lets visualize
        
        viewmri.display(corrimage, colormap=cm.hot)
        
![corrimg](http://140.226.147.13/wiki/megwiki/pymeg-weightfit?action=AttachFile&do=get&target=weightprojectsef.png)

***

In this demo we will simulate a source and then localize the weight matrix to test the accuracy of this method.

First lets simulate a source pymeg-source-simulation at xyz of [12.5, -56.6 , 82.0] and orientation of qxqyqz [.8,.078,1.578]
        
        from numpy import array
        xyz = array([ 12.5, -56.6 ,  82.0])
        qxqyqz = array([.8,.078,1.578])
        
lets get the closest grid point from the leadfield grid.
        
        from meg import closestposition
        newxyz = array(lf.grid[closestposition.run(lf.grid, xyz)])
        newxyz
   
        ''array([ 12.96154065, -56.6800892 , 82.01669403])''

Simulate a source
        
        from meg import simsource
        s = simsource.calc(lf, newxyz, qxqyqz)
        
And now fit the data using the simulated source as the weight matrix.
        
        w=weightfit.calc(datapdf, lf.leadfield, s)
        
Lets look a the correlation distribution across grid points.
![lfcorr](http://140.226.147.13/wiki/megwiki/pymeg-weightfit?action=AttachFile&do=get&target=corrdist.png)

In this example the maximum correlation is 1.0 at the 366th voxel
where(w.corr_mat == w.corr_mat.max())[1][0]. Only with a simulation will we obtain a correlation of 1.0.

And the coordinates of this voxel is lf.grid[366], returning
''array([ 12.96154065, -56.6800892 , 82.01669403])''
the exact same voxel we used for the simulation. :)

To get the position of this dipole in the mri frame…
        
        dipmri = transform.meg2mri(lpa,rpa,nas,dipole=xyz)
        
And to visualize the correlation distribution…
        
        from mri import sourcesolution2img
        [ssdec, sshires] = sourcesolution2img.build(w.corr_mat,dec)
        viewmri.display(ssdec)
        

to display the decimated result. ![ssdec](http://140.226.147.13/wiki/megwiki/pymeg-weightfit?action=AttachFile&do=get&target=simcorrimage.png)

Or to display as 3D image overlayed on anatomy… [:pymeg-vtkview]
        
