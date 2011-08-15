## Linux

Installation of pymeg on linux. First download and install the latest build.
git clone git://github.com/badbytes/pymeg.git

Of course make sure you install python2.6 http://www.python.org/download/ as well as numpy and scipy and matplotlib http://www.scipy.org/Download

If using Ubuntu linux for instance you would install the necessary dependencies.

sudo apt-get install python-scipy python-matplotlib python-nifti

Assuming linux is your operating system, do the following. Download pymeg*.tgz and extract it somewhere. For example your home dir.
https://github.com/badbytes/pymeg/tarball/master
	mv pymeg.tgz ~/
	cd ~/
	tar -xvzf pymeg.tgz

Add pymeg path to your shells environmental variables.

	echo 'export PYTHONPATH=$PYTHONPATH:'$HOME'/pymeg/' >> ~/.bashrc
	source ~/.bashrc

Now start python and test a function From the commandline type "python" to start an interactive python shell and try to load the pdf module.


	Python 2.5.2 (r252:60911, May  7 2008, 15:21:12) 
	[GCC 4.2.3 (Ubuntu 4.2.3-2ubuntu7)] on linux2
	Type "help", "copyright", "credits" or "license" for more information.
	>>> from pdf2py import pdf

If you get a trackback error (see below) regarding this module, either your PYTHONPATH is not set correctly
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ImportError: No module named pdf2py

If everything is ok, try to import some MEG data.
ie.
	p = pdf.read('/path2data/e,rfhp1.0Hz,ra,f50lp,o')

To start the GTK gui interface, type the following command.
	cd ~/pymeg/gui/gtk/
	python2 pymeg.py


Python < 2.6 extra modules install instructions (delaunay and ndimage)
If using python < 2.6 you need to install ndimage, unzip pymeg/extras/ndimage.zip somewhere and install as root.
ndimage is needed for some image filtering.

	cp pymeg/extras/ndimage.zip ~/
	unzip ~/ndimage.zip
	cd ~/ndimage/
	sudo python setup.py install

For more documentation on usage of tools, see http://wiki.neuromeg.org/PyMEG



## MAC OS X (snow leopard)

install git
http://code.google.com/p/git-osx-installer/

numpy,scipy,matplotlib,
download superpack
http://stronginference.com/scipy-superpack/
ex. wget http://idisk.mac.com/fonnesbeck-Public/superpack_10.6_2011.07.10.sh
sh superpack_10.6_2011.07.10.sh

git clone git://github.com/nipy/nibabel.git
cd nibabel
sudo python setup.py install
