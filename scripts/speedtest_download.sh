#!/bin/bash

/usr/bin/pkill -f speedtest_download.py
sleep 1
python2 /home/danc/python/scripts/speedtest_download.py
