p = pdf.read('/opt/msw_danc/data/spartan_data0/0666/Language/06%11%04@10:51/1/e,rfhp1.0Hz,COH,x')
p.data.setchannels('meg')
p.data.channels.getchannellocations()
d={'data':p.data.channels.chlpos, 'hs':p.hs.hs_point, 'cent':array([[0,0,.1]])}
radius={'0':.004,'1':.004,'2':.004}
color={'0':[255,0,0],'1':[0,0,255],'2':[0,255,0]}
plotvtk.display(d,color=color,radius=radius)

9.94     -0.12      9.96

d={'hs':p.hs.hs_point, 'cent':a}
radius={'0':.004,'1':.004}
color={'0':[255,0,0],'1':[0,0,255]}

a = array([[0,0,0],[-1.11,-6.05,-.81],[9.94,-0.12,9.96],[9.86,-3.92,10.58]])/100

b=array([
[-2.94,-7.48,-0.86],
[11.50,0.95,2.44],
[10.75,3.09,5.93],
[10.82,2.90,6.11],
[10.85,2.92,6.05]])/100

   1     -2.94     -7.48     -0.86 |     -1.11     -6.05     -0.81 |      2.32
   2     11.50      0.95      2.44 |     10.12      2.02     -7.24 |      9.83
   3     10.75      3.09      5.93 |      9.94     -0.12      9.96 |      5.21
   4     10.82     -2.90      6.11 |      9.86     -3.92     10.58 |      4.68
   5     10.85     -2.92      6.05 |     12.18     -1.19      7.18 |      2.45


n=array([
[-2.94,7.48,-0.86],
[-2.94,-7.48,-0.86],
[11.50,0.95,6.44],
[10.75,3.09,5.93],
[10.85,-2.92,6.05]])/100



f.seek(48832,0)
f.seek(16,1)
fwrite(f, 3, n[0], 'd', 1);
f.seek(16,1)
fwrite(f, 3, n[1], 'd', 1);
f.seek(16,1)
fwrite(f, 3, n[2], 'd', 1);
f.seek(16,1)
fwrite(f, 3, n[3], 'd', 1);
f.seek(16,1)
fwrite(f, 3, n[4], 'd', 1);


'''#coil in headshape file
f.seek(16,1)
xyzphs1 = fread(f,3,'d','d',1)
f.seek(16,1)
xyzphs2 = fread(f,3,'d','d',1)
f.seek(16,1)
xyzphs3 = fread(f,3,'d','d',1)
f.seek(16,1)
xyzphs4 = fread(f,3,'d','d',1)
f.seek(16,1)
xyzphs5 = fread(f,3,'d','d',1)

d = 8
f = 4
l = 8
c = 1
b = 1
F = 8
i = 4
I = 4

'''
