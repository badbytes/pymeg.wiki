The GUI component of PyMEG consists mostly of glade markup structure files (pymeg/gui/gtk/*glade) and pygtk function calls calls (pymeg/gui/gtk/*.py). Some old wx toolkit GUI's still exist in pymeg/gui/wx/. There is a small portion that relys on VTK, but mostly Matplotlib is used for plotting stuff. 

To start the gui, launch pymeg.py
Ex. /home/user/pymeg/gui/gtk/pymeg.py


Dependencies include, 

     pygtk version 2.0+
     gtk
     matplotlib
     numpy
     nibabel (for mri importing)
     scipy
     wxpython
     matplotlib
     vtk
    * vtk
