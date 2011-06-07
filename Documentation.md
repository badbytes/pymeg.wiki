###Installation ===

    [[pymeginstall:PyMEG Installation]] :

###GUI interaction ===

    [[pymeg-gui:PyMEG GUI]] 



###Reading/importing 4D data ===

    [[pymeg-import:Read 4D MEG auxiliary data] : Read Header, config, and headshape files
    [[pymeg-data-import:Read 4D MEG data] : Read data file
    [[pymeg-data-write:Write 4D MEG data] : Write data file as 4D format. 

Functions

    [[pymeg-data-plot:Plot 4D data] : Plot MEG data file in butterfly or contour plot. Plot sensors, headshape and index points is 3D.
    [[pymeg-leadfield:Compute leadfield]: Calculate the leadfield for a given source space location.
    [[pymeg-sourcespace-projection:MEG sourcespace projection]: Use the leadfields to create a source space filter for projecting raw MEG data to a virtual electrode location.
    [[pymeg-tft:Time Frequency Transform]: Calculate power spectrum and phase locking using morlet wavelets.
    [[pymeg-tap: Tap the incomming data from the MAS] : Read the incoming data from the MAS.
    * Beamformer localization
    [[pymeg-weightfit:Localize MEG data using a channel weight matrix] : Weight matrix projection to source spaces.
    [[pymeg-sourcesimulation:Source Simulation]: create a simulated source
    [[pymeg-ica:Independant Component Analysis (ICA)]: Using R FastICA toolkit OR MDP
    [[pymeg-fft:Fast Fourier transform of MEG]: fft of data
    [[pymeg-triggerdet:Trigger detection]: detection of triggers in MEG data
    [[pymeg-epoch:Epoching of Data]: Use of trigger or epoch to trim and epoch data
    [[pymeg-filter:Highpass, lowpass or notch data]: Filtering
    [[pymeg-badch:Bad channel detection and removal]: Detect bad channels in the freq domain

MRI
    [[pymeg-mrprocessing:MR processing]: Misc MRI processing
    [[pymeg-mriviewer:Pylab MRViewer]: Matplotlib based MRI Viewer. View and Coregister nifti MRI. Construct Source space from stripped mri.
    [[pymeg-vtkview:VTK MRViewer]: VTK based MRI Viewer. View and interact with 3D nifti MRI and overlay.

MISC 

    [[pymeg-socket:Socket Communication]: Passing data thru sockets
