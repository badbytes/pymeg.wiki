#MRI Organizer

import dicom
import os
import shutil
pwd2dcm = '/home/danc/SAD_MRI/'

filelist = os.listdir(pwd2dcm)
d = {}
for i in filelist:
    if os.path.isfile(pwd2dcm+i):
        dslice = dicom.ReadFile(pwd2dcm+i)
        d[dslice.PatientsName] = dslice.SOPInstanceUID
        if os.path.exists(pwd2dcm+dslice.PatientsName) == False:
            os.mkdir(pwd2dcm+dslice.PatientsName)
        #shutil.copy(pwd2dcm+i, pwd2dcm+dslice.PatientsName+'/'+i)
        shutil.move(pwd2dcm+i, pwd2dcm+dslice.PatientsName+'/'+i)




