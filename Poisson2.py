from __future__ import division
import numpy as np
import os
from functools import reduce
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.gridspec as gridspec
import scipy.special
from scipy.optimize import curve_fit
import sys
import datetime




#get arguments

_,arg1,arg2 = sys.argv

arg1

#make graph look pretty

# http://wiki.scipy.org/Cookbook/Matplotlib/LaTeX_Examples
# this is a latex constant, don't change it.
pts_per_inch = 72.27
# write "\the\textwidth" (or "\showthe\columnwidth" for a 2 collumn text)
text_width_in_pts = 450.0
# inside a figure environment in latex, the result will be on the
# dvi/pdf next to the figure. See url above.
text_width_in_inches = text_width_in_pts / pts_per_inch
# make rectangles with a nice proportion
golden_ratio = 0.618
# figure.png or figure.eps will be intentionally larger, because it is prettier
inverse_latex_scale = 2
# when compiling latex code, use
# \includegraphics[scale=(1/inverse_latex_scale)]{figure}
# we want the figure to occupy 2/3 (for example) of the text width
fig_proportion = (3.0 / 3.0)
csize = inverse_latex_scale * fig_proportion * text_width_in_inches
# always 1.0 on the first argument
fig_size = (0.5 * csize, 0.5 * csize)
# find out the fontsize of your latex text, and put it here
text_size = inverse_latex_scale * 12
label_size = inverse_latex_scale * 10
tick_size = inverse_latex_scale * 8
# learn how to configure:
# http://matplotlib.sourceforge.net/users/customizing.html
params = {'backend': 'ps',
          'axes.labelsize': 16,
          'legend.fontsize': tick_size,
          'legend.handlelength': 2.5,
          'legend.borderaxespad': 0,
          'axes.labelsize': label_size,
          'xtick.labelsize': tick_size,
          'ytick.labelsize': tick_size,
          'font.family': 'serif',
          'font.size': text_size,
#           'font.serif': ['Computer Modern Roman'],
          'ps.usedistiller': 'xpdf',
          'text.usetex': False,
          'figure.figsize': fig_size,
          }
plt.rcParams.update(params)
plt.ioff()

color_map = ["#9b59b6", "#e74c3c", "#34495e", "#2ecc71"]
def TM_digits(digits):
	return  [bin(n).count('1') % 2 for n in range(digits)]

def MP_digits(digits): #monopolar
        s2 = np.asarray([0,1])
        rdipolar = s2[np.random.choice((0,1),digits)].flatten()
        return rdipolar
        
def DP_digits(digits):#dipolar
        s2 = np.asarray([(0,1),(1,0)])
        rdipolar = s2[np.random.choice((0,1),digits//2)].flatten()
        return rdipolar
        
def S3_digits(digits):#s3
        s2 = np.asarray([(0,1,1,0),(1,0,0,1)])
        rdipolar = s2[np.random.choice((0,1),digits//4)].flatten()
        return rdipolar
 
def sctime(rate,dt):
	for x in range(100):
		rr = np.random.random()
		if (rr>0.0001 and 1-rr>0.00001): break
	
	tm = -1.0/rate*np.log(1-rr)
	iit = int(tm/dt)+1
	return iit
	
	       
def force(r):
    return np.sin(r)#+0.001*r**2#np.sin(r)#-np.sin(-r)

def pot(r):
    return r**2/2.0#1.0-np.cos(r)#+0.001*r**2#np.sin(r)#-np.sin(-r)

def md_single(N,kappa,tau,nsteps,data_sep,T0,rate):
	#run md of nsteps with tau of size N
	phi0 = 0
	#T= 1#kappa/tau
	T=T0;
	sigma = np.sqrt(T)
	#currently use 1 step
	r0 = np.random.uniform(-np.pi,np.pi,N)#np.random.choice(0.5*np.asarray([-1,1]),N)
	#np.random.normal(phi0*np.arange(0,N),sigma*np.ones(N),N)
	p0 = 0.1*np.ones(N)#np.random.normal(0,sigma,N)#0*np.zeros(N)
	#total length
	L = np.sum(r0)
	print ("L",L)
	
	#arrays for saving data
	ndata = int(nsteps//data_sep)
	
	time_arr = np.arange(0,ndata,1)*(tau*data_sep)
	r_arr_t = np.zeros((ndata))#time_arr*0.0
	
	p_arr_t = r_arr_t*0.0
	p2_arr_t = r_arr_t*0.0
	ene_arr_t = r_arr_t*0.0
	
	
	pn = p0
	rn = r0
	
	#time steps where the kick
	#r_arr = thue_morse_digits(ndata*data_sep+1)#np.random.uniform(size=ndata*data_sep+1);
	#idx_arr =  DP_digits(ndata*data_sep+1)#np.where(r_arr>prob,0,1)
	#print(idx_arr)
	kick_no=0;
	itm = 0
	for i in range(ndata):
	
		p_arr_t[i] = np.average(pn)
		p2_arr_t[i] = 0.5*np.average(pn**2)
		r_arr_t[i] = np.average(rn)
		ene_arr_t[i] = p2_arr_t[i] #+ kappa*pot(rn)#avg_ene/data_sep
		
		#avg_ene = 0
		#ene_arr_t[i,:] = avg_ene/data_sep #time avg
		for j in range(0,data_sep):
			
			kick_no=kick_no+1;
			itm = itm-1 #tick a clock
			#print itm
			if(itm<0):
				#kick
				pn =  pn + kappa*(force(rn) - force(np.roll(rn,1)))
				rn =  rn + (np.roll(pn,-1) - pn)*tau
				pt = sctime(rate,tau)
				itm = pt #add a clock 
			else:
				#evolve freely
				pn =  pn;
				rn =  rn + (np.roll(pn,-1) - pn)*tau
			
#avg_ene = avg_ene +(0.5*pn**2) #+ kappa*pot(rn));

    #return [time_arr,r_arr_t,p_arr_t,tau**2*p2_arr_t]
	return [time_arr,tau**2*p2_arr_t,p_arr_t,ene_arr_t]


def md_avg(N,kappa,tau,nsteps,data_sep=10,NMC=10,temp=1,rate=1.0):
    p2arr_avg = 0
    enearr_avg = 0
    p_arr_t_NMC = []
    
	 #probability of missing kick if fixed for all ensembles
	 #what is varied is the initial conditions
	
   
    for k in range(NMC):
        tarr,p2arr,p_arr_t,ene_arr = md_single(N,kappa,tau,nsteps,data_sep,temp,rate)
        p_arr_t_NMC.append(p_arr_t)
        p2arr_avg = p2arr_avg + p2arr/NMC
        enearr_avg = enearr_avg +ene_arr/NMC
    
    
    """find t^*
    
    chunk_size = 500
    nchunks = tarr[-1]//chunk_size
    for ck in range(nchunks):
		#print(ck*chunks,(ck+1)*chunks)
		fit_data_y = p2arr[ck*chunks,(ck+1)*chunks]
		fit_data_x = tarr[ck*chunks,(ck+1)*chunks]
		
	"""	
    return [tarr,p2arr_avg,p_arr_t_NMC,enearr_avg]

def find_tstar(fit_size,data_sep,tarr,p2arrAvg,threshold=0.3):
	
	chunks_size = fit_size//data_sep  #the divide by 10 is the gap with which data is stored
	nchunks = int(tarr[-1]//chunks_size//data_sep)
	print("Nchunks",nchunks)

	plt.plot(np.log(tarr),np.log(p2arrAvg),'-o',label="K=%s"%(K))
	#threshold = 0.3
	tstar=0.0
	for ck in range(1,nchunks):
		#print(ck*chunks_size,(ck+1)*chunks_size)
		fit_data_y = p2arrAvg[ck*chunks_size:(ck+1)*chunks_size]
		fit_data_x = tarr[ck*chunks_size:(ck+1)*chunks_size]
		#print (np.log(fit_data_x),np.log(fit_data_y))
		coef = np.polyfit(np.log(fit_data_x),np.log(fit_data_y),1)
		
		poly1d_fn = np.poly1d(coef) 
		#print (tarr[ck*chunks_size],tarr[(ck+1)*chunks_size],ck,coef)
		
		#plt.plot(np.log(fit_data_x), poly1d_fn(np.log(fit_data_x)), '--k')
		
		if(coef[0]>threshold):
			tstar = tarr[ck*chunks_size]
			#print("tstar",tstar)
			return tstar
		
#fig = plt.figure(1, figsize=fig_size)  # figsize accepts only inches.

#tarr,rarr,parr,p2arr = md_single(100,1,0.3,1000000)
NMC = 1
No =500
n_steps = 1000000

alpha=0
beta=0

K=np.float(arg1)
gamma = np.float(arg2)
data_sep = 4
tarr,p2arrAvg,mom_dist,enearr_avg = md_avg(No,K,1,n_steps,data_sep,NMC,5,gamma)

#p2arrAvg = np.average(p2arrAvg,1)

tstar = find_tstar(50,10,tarr,p2arrAvg,0.3) #make sure there are at least >3 points 50/10
print("tstar:",tstar)
	#poly1d_fn = np.poly1d(coef) 

#plt.show()		

np.savetxt('Poisson_K2=%s_%s.txt'%(K,gamma),np.asarray([tarr,(p2arrAvg)]).T,delimiter=',',header='ts='+str(tstar))


plt.plot(tarr*K**alpha,(p2arrAvg)*K**beta,'-o',label="K=%s"%(K))
#K=0.7
#tarr,p2arrAvg,mom_dist,enearr_avg = md_avg(500,K,1,n_steps,10,NMC,5)

#np.savetxt('seq_K=%s.txt'%(K),np.asarray([tarr,np.average(p2arrAvg,1)]).T,delimiter=',')

#plt.plot(tarr*K**alpha,np.average(p2arrAvg,1)*K**beta,'-o',label="K=%s"%(K))


plt.xscale('log')
plt.yscale('log')
#plt.legend(loc=0)

plt.show()
#"""
