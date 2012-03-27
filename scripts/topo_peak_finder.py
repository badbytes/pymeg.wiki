from meg import euclid
from matplotlib.mlab import griddata
from numpy import mgrid
from pdf2py import pdf
from scipy.ndimage.filters import maximum_filter
import sys
#from meg import filtfilt
from meg import fftmeg

fn = '/home/danc/data/clinical/E0068/meg/PIEZ/02%20%12@11:54/1/e,rfhp1.0Hz,COH'
p = pdf.read(fn);p.data.setchannels('meg');p.data.getdata(0,p.data.pnts_in_file)
f = fftmeg.calc(data,srate,epochs)
chanpos = p.data.channels.chlpos
chanlocs = p.data.channels.chanlocs
intx,inty,z,xi,yi = grid_channels(chanpos,chanlocs)

#for i in iterate over 2d data:
n,x = min_max(f.ipow[68]) #or i


#draw line between 2 points.
pos1 = p.data.channels.chlpos[0]
pos2 = p.data.channels.chlpos[60]
cclist = drawline(pos1,pos2)
return local_max,cclist,d


def grid_channels(chanpos,chanlocs):
    '''2d grid of channels'''
    dis = euclid.dist(chanpos,chanpos)
    z = dis[0]
    ind = z.argsort()
    chanlocs = chanlocs
    xi, yi = mgrid[chanlocs[1,:].min():chanlocs[1,:].max():57j,chanlocs[0,:].min():chanlocs[0,:].max():57j]
    intx=chanlocs[1,:]
    inty=chanlocs[0,:]

def min_max(datavector)
    zi = griddata(intx,inty,datavector,xi,yi)
    #zim = ma.masked_where(isnan(zi),zi)
    d = zi.data
    neighborhood = ones((5,5)) == 1
    local_max = maximum_filter(d, footprint=neighborhood)
    local_min = minimum_filter(d, footprint=neighborhood)
    #subplot(2,2,1);imshow(d);subplot(2,2,2);imshow(local_max);show()
    #imshow(local_max+local_min+d*10e+12,interpolation='none');show()
    indmax = argwhere(local_max == True)
    indmin = argwhere(local_min == True)
    return local_min,local_max

def get_slope(points):
    pass

def drawline(pos1,pos2,spacing=50):

    div=((pos1-pos2)/spacing).tolist()

    v = pos1;sline=[]
    for i in arange(spacing):
        print v
        v = v-div
        sline.append(v.tolist())

    sline = array(sline)

    #for each incremental step on the line, get closest channel
    cclist = []
    nd=euclid.dist(sline,p.data.channels.chlpos)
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
