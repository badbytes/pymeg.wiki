#       RBscript.py
#
#       Copyright 2010 dan collins <danc@badbytes.net>
#
#       This program is free software; you can redistribute it and/or modify
#       it under the terms of the GNU General Public License as published by
#       the Free Software Foundation; either version 2 of the License, or
#       (at your option) any later version.
#
#       This program is distributed in the hope that it will be useful,
#       but WITHOUT ANY WARRANTY; without even the implied warranty of
#       MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#       GNU General Public License for more details.
#
#       You should have received a copy of the GNU General Public License
#       along with this program; if not, write to the Free Software
#       Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston,
#       MA 02110-1301, USA.



corrdict = {};
try:
    del z
except NameError:
    pass


#for i in condition_act_data.keys():
    #print i
    #try:
        #del z
    #except NameError:
        #pass
    #for j in range(0, size(condition_act_data[i],1)):

        #for k in ind:
            #try:
                #z = z + condition_act_data[i][k,j]*nan_to_num(corrimage[j])
            #except NameError:
                #z = condition_act_data[i][k,j]*nan_to_num(corrimage[j])

    #corrdict[i] = z / size(condition_act_data[i],1)



for i in condition_act_data.keys():
    print i;
    #try:
        #del z
    #except NameError:
        #pass

    for j in range(0, size(condition_act_data[i],1)):
        for k in ind:
            try:
                z = z + condition_act_data[i][k,j]*nan_to_num(corrimage[j])
            except NameError:
                z = condition_act_data[i][k,j]*nan_to_num(corrimage[j])

    corrdict[i] = z #/ size(condition_act_data[i],1)
    del z
