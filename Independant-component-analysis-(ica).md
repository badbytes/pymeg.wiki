Load some data

    from numpy import *
    from gui.gtk import filechooser
    from pdf2py import pdf
    fn = filechooser.open()

    p = pdf.read(fn[0])
    p.data.setchannels('meg')
    p.data.getdata(0, p.data.pnts_in_file)

Simulate Data

import numpy as np
import pylab as pl

np.random.seed(0)
n_samples = 2000
time = np.linspace(0, 10, n_samples)
s1 = np.sin(2*time) # Signal 1 : sinusoidal signal
s2 = np.sign(np.sin(3*time)) # Signal 2 : square signal
S = np.c_[s1,s2].T
S += 0.2*np.random.normal(size=S.shape) # Add noise

S /= S.std(axis=1)[:,np.newaxis] # Standardize data
# Mix data
A = [[1, 1], [0.5, 2]] # Mixing matrix
X = np.dot(A, S) # Generate observations


from numpy import *
a=random.randn(1000);b=random.randn(1000);c=vstack((a,b))
InfoMax ICA Method. http://www.procoders.net
import py_ica
act,weights=py_ica.run_ica(c.T,nfac=2)
P = dot(act,p.data.data_block)
W = dot(p.data.data_block,weights)

Scikits Method

http://scikit-learn.sourceforge.net

from scikits.learn import decomposition
ica = decomposition.FastICA(n_components=5)
X = p.data.data_block
S = ica.fit(X).transform(X) # Get the estimated sources
M = ica.get_mixing_matrix() # Get estimated mixing matrix
r = dot(M,S) #reconstructed data

Modular Data Processing Toolkit

Installing MDP
    http://mdp-toolkit.sourceforge.net/install.html


Train and execute MDP ica node

    import mdp
    pca = mdp.nodes.PCANode(output_dim=30)
    pca.train(p.data.data_block)
    out1 = pca(p.data.data_block)
    ica = mdp.nodes.FastICANode()
    ica.train(out1)
    icaout = ica(out1)
    comp = ica.execute()

OR

    ica = mdp.nodes.FastICANode(white_comp=30)
    ica.train(p.data.data_block)
    comp = ica.execute(p.data.data_block)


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

