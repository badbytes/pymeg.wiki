#!/bin/bash


bdate=`date +"%y%m%d"`
path2pymeg = '/home/danc/programming/python/pymeg'
cd /home/danc/programming/python/
rm pymeg/*/*~
rm pymeg/*/*.pyc
#cd /home/danc/programming/python/
tar -cpvzf pymeg_$bdate.tgz pymeg/
tar -cpvzf pymeg_latest.tgz pymeg/

python -mcompileall pymeg/
rm -fr pymeg_compiled
cp -r pymeg pymeg_compiled
rm pymeg_compiled/*/*.py
tar -cpvzf pymeg_compiled.tgz pymeg_compiled/

#scp /home/danc/programming/python/pymeg_$bdate.tgz danc@jeeves:/home/danc/www/pymeg/
scp -p /home/danc/programming/python/pymeg_latest.tgz danc@jeeves:/home/danc/www/pymeg/
scp -p /home/danc/programming/python/pymeg_compiled.tgz danc@sam:/opt/msw_danc/users/
scp -p /home/danc/programming/python/pymeg_$bdate.tgz danc@sam:/opt/msw_danc/users/

echo done
