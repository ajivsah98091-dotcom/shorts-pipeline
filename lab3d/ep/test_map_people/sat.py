"""test: where the syrup was stolen. Times = seconds of the video"""
from satmap import *
m=Map(); A=4.6; B=9.45
m.cam([(A,-90,50,2.9,0,8),(A+1.5,-73,49,4.4,-4,28),(A+2.6,-72.6,48.2,4.9,-6,32),(B,-71.90,46.20,11.6,4,38)])
m.country("CAN",A+.3,A+3.4,RED,alpha=.5); m.label("CANADA",-88,54,A+.5,A+1.9,.9); m.label("QUEBEC",-71.5,51.0,A+1.3,A+3.0,.8); m.pin(-71.90,46.20,A+1.6,B)
m.shot(A,B)
