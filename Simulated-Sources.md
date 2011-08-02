Simulated and ICA demixed sources



from meg import makesine
s1 = makesine.create(1000.0, 1000.0, 10) #1000 pts at srate 1000hz and signal at 10hz
n = array([random.randn(1000)]).T
n = n*(s1.max()/n.max()) #scale noise
s1 = s1+(n/2)

s2 = makesine.create(1000.0, 1000.0, 13) #1000 pts at srate 1000hz and signal at 13hz
n = array([random.randn(1000)]).T
n = n*(s2.max()/n.max()) #scale noise
s2 = s2+(n/2)


from meg import simsource, leadfield
from pdf2py import channel,pdf
from gui.gtk import filechooser
datapdf = filechooser.open()
p = pdf.read(datapdf[0])
p.data.setchannels('meg')
xyz=array([ 12.5, -56.6 ,  82.0]) #in mm
lf=leadfield.calc(p.data.channels,xyz)
qxqyqz=array([.8,.078,1.578])
sA=simsource.calc(lf, xyz, qxqyqz)
sim1 = dot(s1,sA)

#and the second source modulated by the 15hz sinewave on the opposite side of the head…
xyz=array([ 12.5, 56.6 ,  82.0]) #in mm
lf=leadfield.calc(p.data.channels,xyz)
sB=simsource.calc(lf, xyz, qxqyqz)
sim2 = dot(s2,sB)

#And mix the signals
simmixed = sim1+sim2
X = simmixed



