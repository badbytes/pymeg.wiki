Load some data

    from numpy import *
    from gui.gtk import filechooser
    from pdf2py import pdf
    fn = filechooser.open()

    p = pdf.read(fn[0])
    p.data.setchannels('meg')
    p.data.getdata(0, p.data.pnts_in_file)

Simulate Data

simulate 3 sources (2 sine waves and 1 noise source) and mix them.

	from numpy import *

	n = array([random.randn(1000)]).T
	from meg import makesine
	s1 = makesine.create(1000.0, 1000.0, 10) #1000 pts at srate 1000hz and signal at 10hz
	s2 = makesine.create(1000.0, 1000.0, 13) #1000 pts at srate 1000hz and signal at 13hz
	n = n*(s1.max()/n.max()) #scale noise
	#mix the signals
	m1 = s1 + (s2/2) + (n/2)
	m2 = (s1/2) + s2 + (n/2)
	m3 = (s1/2) + (s2/2) + n
	mixedsig = squeeze(array([m1,m2,m3]).transpose())
	X = mixedsig


### InfoMax ICA Method. http://www.procoders.net

	import py_ica
	act,weights=py_ica.run_ica(mixedsig.T,nfac=2)
	P = dot(act,mixedsig)
	W = dot(mixedsig,weights)

### Scikits Method http://scikit-learn.sourceforge.net

	from scikits.learn import decomposition
	ica = decomposition.FastICA(n_components=15)
	#X = p.data.data_block
	S = ica.fit(X).transform(X) # Get the estimated sources
	M = ica.get_mixing_matrix() # Get estimated mixing matrix
	r = dot(M,S) #reconstructed data

	act = dot(S,X.T)

### Modular Data Processing Toolkit http://mdp-toolkit.sourceforge.net

Installing MDP
    http://mdp-toolkit.sourceforge.net/install.html

Train and execute MDP ica node

    import mdp
    ica = mdp.nodes.FastICANode(white_comp=30)
    ica.train(p.data.data_block)
    comp = ica.execute(p.data.data_block)

OR

    import mdp
    pca = mdp.nodes.PCANode(output_dim=30)
    pca.train(X)
    out1 = pca(X)
    ica = mdp.nodes.FastICANode()
    ica.train(out1)
    icaout = ica(out1)
    #comp = ica.execute()

Maybe remove some components

    compind2rem = array([2,4,5,6])
    comp[:,compind2rem] = 0

And reconstruct data with eliminated components removed

    ip = dot(comp,ica.get_recmatrix())
    ipr = reshape(ip, (size(ep,0),size(ep,1),size(ep,2)), order='F')

Average result

    ipm = mean(ipr,axis=1)
    from meg import offset
    ipm = offset.correct(ipm, 0,50)

