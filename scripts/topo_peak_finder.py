from meg import euclid
from matplotlib.mlab import griddata
from pdf2py import pdf
from scipy.ndimage.filters import maximum_filter, minimum_filter
import sys
#from meg import filtfilt
from meg import fftmeg,nearest,megcontour
from pylab import *
from numpy import mgrid, ones, argwhere, arange, array, argsort,ma,isnan,random



def main():
    fn = '/home/danc/data/clinical/E0068/meg/PIEZ/02%20%12@11:54/1/e,rfhp1.0Hz,COH'
    fn = '/home/danc/pymeg/data/MEGsample/e,rfhp1.0Hz,n,x,baha001-1SEF,f50lp'
    p = pdf.read(fn);p.data.setchannels('meg');p.data.getdata(0,p.data.pnts_in_file)
    data = p.data.data_block
    srate = p.data.srate
    epochs = p.data.numofepochs
    f = fftmeg.calc(data,srate,epochs)
    labels = p.data.channels.labellist
    chanpos = p.data.channels.chlpos
    chanlocs = p.data.channels.chanlocs
    intx,inty,z,xi,yi = grid_channels(chanpos,chanlocs)

    #for i in iterate over 2d data:
    neighborsize = 20
    #f.ipow[3][:] = random.randn(1)
    #f.ipow[3] = random.randn(244)
    #f.ipow[3][1] = 10
    #f.ipow[3][100] = -10
    c,local_min,local_max,d = min_max(f.ipow[3],intx,inty,z,xi,yi,neighborsize,chanlocs,labels) #or i
    #megcontour.display(f.ipow[nearest.nearest(f.freq,164.5)[0]],chanlocs);scatter(intx,inty);show()
    contourf(xi,yi,local_max+d*10e13);

    #draw line between 2 points.
    pos1 = p.data.channels.chlpos[0]
    pos2 = p.data.channels.chlpos[60]
    #cclist = []
    for i in c.keys():
        for j in c.keys():
            #if i == j:
            #    pass
            if c[i] > 0 and c[j] < 0:
                print 'chan index from to:',i,j
            #elif c[i] < 0 and c[j] > 0:
            #    print 'j>i',c[i],c[j]
                cclist = drawline(p.data.channels.chlpos[i],p.data.channels.chlpos[j],chanpos)
                print('CC',array(labels)[cclist])
                #draw_vector(chanlocs[:,i],chanlocs[:,j])
                #plot(f.ipow[3][cclist]);
    draw_vector(chanlocs[:,39],chanlocs[:,129])
    #cclist = drawline(pos1,pos2,chanpos)
    #print('CC',array(labels)[cclist])


    show()
    return c,cclist,z,chanlocs,f

def draw_vector(xy1,xy2):
    #rom numarray import *
    # = arange(10)
    #y = x
    # Plot junk and then a filled region
    #plot(x, y)
    # Now lets make an arrow object
    arr = Arrow(xy1[1], xy1[0], xy2[1], xy2[0], width=.1,edgecolor='white')
    # Get the subplot that we are currently working on
    ax = gca()
    # Now add the arrow
    ax.add_patch(arr)
    # We should be able to make modifications to the arrow.
    # Lets make it green.
    arr.set_facecolor('g')

def grid_channels(chanpos,chanlocs):
    '''2d grid of channels'''
    dis = euclid.dist(chanpos,chanpos)
    z = dis[0]
    ind = z.argsort()
    chanlocs = chanlocs
    xi, yi = mgrid[chanlocs[1,:].min():chanlocs[1,:].max():57j,chanlocs[0,:].min():chanlocs[0,:].max():57j]
    intx=chanlocs[1,:]
    inty=chanlocs[0,:]
    return intx,inty,z,xi,yi

def min_max(datavector,intx,inty,z,xi,yi,neighborsize,chanlocs,labels):
    zi = griddata(intx,inty,datavector,xi,yi)
    zim = ma.masked_where(isnan(zi),zi)
    d = zim.data

    neighborhood = ones((neighborsize,neighborsize)) == 1
    local_max = maximum_filter(d, footprint=neighborhood)==d
    local_min = minimum_filter(d, footprint=neighborhood)==d

    #imshow(local_max+local_min+d*10e+12,interpolation='none');show()
    indmax = argwhere(local_max == True)
    indmin = argwhere(local_min == True)
    indall = vstack((indmax,indmin))
    print(indmax,indmin)
    #print(xi[indmax[:,0],indmax[:,1]],yi[indmax[:,0],indmax[:,1]])
    xv = xi[indall[:,0],indall[:,1]]
    yv = yi[indall[:,0],indall[:,1]]
    #xmin = xi[indmin[:,0],indmin[:,1]]
    #ymin = yi[indmin[:,0],indmin[:,1]]
    #xv=vstack((xmax,xmin))
    #yv=vstack((ymax,ymin))
    #print('V:',xv,yv,shape(vstack((yv,xv))))
    #c = euclid.dist(vstack((yv,xv)),chanlocs.T)
    #print('....',shape(c))
    c = {}
    for i,j in zip(xv,yv):
        #print('T:',i,j)
        #x=(euclid.dist(array([yv[0],xv[0]]),chanlocs.T))
        x=(euclid.dist(array([j,i]),chanlocs.T))
        print('closest chanloc:',argmin(x))
        c[argmin(x)] = datavector[argmin(x)]
        #print(x,chanlocs[:,0:12])
    print('c',c)
    #count = 0
    #di = {}
    #for l in labels:
        #di[l] = chanlocs[1,count]-yv[0], chanlocs[0,count]-xv[0]
        #count = count + 1
    #c = []
    #for i in di.keys():
        #c.append(di[i][0]+di[i][1])
    #c = array(c)
    #print(nearest.nearest(c,0))
    '''
    subplot(2,2,1);imshow(d.T[::-1]);subplot(2,2,2);imshow(local_min.T[::-1]+local_max.T[::-1]);
    subplot(2,2,3);contourf(xi,yi,local_max+d*10e13);
    scatter(intx,inty)
    subplot(2,2,4);plot(x.T);show()
    #scatter(indmax[:,0],indmax[:,1]);
    show()
    '''

    #print(nearest.nearest())
    return c,local_min,local_max,d

def get_slope(points):
    pass

def drawline(pos1,pos2,chpos,spacing=25):

    div=((pos1-pos2)/spacing).tolist()

    v = pos1;sline=[]
    for i in arange(spacing):
        #print v
        v = v-div
        sline.append(v.tolist())

    sline = array(sline)

    #for each incremental step on the line, get closest channel
    cclist = []
    nd=euclid.dist(sline,chpos)
    for j in nd:
        z=argsort(j)
        cc = z.__getitem__(0) #closest channel
        #print cc
        try:
            i = cclist.index(cc)
        except ValueError: #not already in list
            cclist.append(cc)
    return cclist

if __name__ == '__main__':
    main()

#sys.exit(cclist)
'''
import numpy as np

def find_shortest_path(graph, start, end, path=[]):
    path = path + [start]
    if start == end:
        return path
    if not graph.has_key(start):
        return None
    shortest = None
    for node in graph[start]:
        if node not in path:
            newpath = find_shortest_path(graph, node, end, path)
            if newpath:
                if not shortest or len(newpath) < len(shortest):
                    shortest = newpath
    return shortest

def floyd( dis ):
    #'Floyd-Wallshall algorithm for shortest path
    #dis is the pair-wise distance matrix.
    #return and update dis as the shortest path matrix w_{ij}.''
    N = dis.shape[0]
    for k in range( N ):
        route = np.mat( dis[k, :] )
        dis = np.minimum( dis, route + route.T )

    return np.array( dis )
'''
