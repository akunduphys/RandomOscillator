from __future__ import division
import numpy as np
import os
from functools import reduce
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.gridspec as gridspec
import scipy.special
from scipy.optimize import curve_fit
import matplotlib as mpl

#make graph look pretty
#mpl.style.use("seaborn-colorblind")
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


def find_tstar(fit_size,data_sep,tarr,p2arrAvg,threshold=1):
	
	chunks_size = fit_size//data_sep  #the divide by 10 is the gap with which data is stored
	nchunks = int(tarr[-1]//chunks_size//data_sep)
	print("Nchunks",nchunks)
	#plt.figure()

	#plt.plot(np.log(tarr),np.log(p2arrAvg),'-o',label="K=%s"%(K))
	#threshold = 0.3
	tstar=0.0
	for ck in range(1,nchunks-1):
		print((ck+1)*chunks_size)
		fit_data_y = p2arrAvg[5:(ck+1)*chunks_size]
		fit_data_x = tarr[5:(ck+1)*chunks_size]
		
		#fit_data_y = p2arrAvg[ck*chunks_size:(ck+1)*chunks_size]
		#fit_data_x = tarr[ck*chunks_size:(ck+1)*chunks_size]
		#print (np.log(fit_data_x),np.log(fit_data_y))
		coef = np.polyfit(np.log(fit_data_x),np.log(fit_data_y),0.05)
		
		poly1d_fn = np.poly1d(coef) 
		#print (tarr[ck*chunks_size],tarr[(ck+1)*chunks_size],ck,coef)
		#plt.plot(np.log(fit_data_x), poly1d_fn(np.log(fit_data_x)), '--k')

		if(coef[0]>threshold):
			tstar = tarr[ck*chunks_size]
			print("tstar",tstar)
			
			return tstar
		
"""
K=0.01
fname = 'Poisson_K2=%.2f.txt'%(K)

f = open(fname)
header = f.readline()
tw = header.split('=')[-1] 
tw = np.float(tw)

#print(K,np.float(tw))
tarr,p2arrAvg = np.loadtxt(fname,delimiter=',',unpack=True)
find_tstar(40,10,tarr,p2arrAvg,0.1) #make sure there are at least >3 points 50/10
#print("tstar:",tw)
#find_tstar(40,10,tarr,p2arrAvg,0.1)
plt.show()
"""

#K_arr = np.arange(0.001,0.01,0.001)
K_arr =np.asarray([0.001])
tw_arr1 = K_arr*0.0
tw_arr2 = K_arr*0.0
tw_arr3 = K_arr*0.0

gamma_arr = np.asarray([0.25,0.5,1.0,2.0])
print(K_arr)
plt.figure()

for idx,K in enumerate(K_arr):
	print (K)
	for gamma in gamma_arr:
		
		print(gamma)
		#gamma = 0.5
		fname = 'Poisson_K2=%.3f_%s.txt'%(K,gamma)
	
		f = open(fname)
		header = f.readline()
		tw = header.split('=')[-1] 
		tw_arr1[idx] = float(tw)
	
	#print(K,np.float(tw))
		tarr,p2arrAvg = np.loadtxt(fname,delimiter=',',unpack=True)
		tw_arr1[idx] = find_tstar(1000,4,tarr,p2arrAvg,1) #make sure there are at least >3 points 50/10
		print("tstar:",tw_arr1[idx])

	
	#plt.plot(tarr*K**0,(p2arrAvg)*K**0,'-',label="K=%.2f"%(K), alpha=0.7,linewidth=2)
	gamma = 1.0
	fname = 'Poisson_K2=%.2f_%s.txt'%(K,gamma)
	
	f = open(fname)
	header = f.readline()
	tw = header.split('=')[-1] 
	tw_arr2[idx] = np.float(tw)
	
	#print(K,np.float(tw))
	tarr,p2arrAvg = np.loadtxt(fname,delimiter=',',unpack=True)
	tw_arr2[idx] = find_tstar(1000,4,tarr,p2arrAvg,1) #make sure there are at least >3 points 50/10
	print("tstar:",tw_arr2[idx])

	#plt.plot(tarr*K**0,(p2arrAvg)*K**0,'-',label="K=%.2f"%(K), alpha=0.7,linewidth=2)
	gamma = 2.0
	fname = 'Poisson_K2=%.2f_%s.txt'%(K,gamma)
	
	f = open(fname)
	header = f.readline()
	tw = header.split('=')[-1] 
	tw_arr3[idx] = np.float(tw)
	
	#print(K,np.float(tw))
	tarr,p2arrAvg = np.loadtxt(fname,delimiter=',',unpack=True)
	tw_arr3[idx] = find_tstar(1000,4,tarr,p2arrAvg,1) #make sure there are at least >3 points 50/10
	print("tstar:",tw_arr3[idx])

	#plt.plot(tarr*K**0,(p2arrAvg)*K**0,'-',label="K=%.2f"%(K), alpha=0.7,linewidth=2)
	#plt.vlines(tw_arr[idx],0,1)
	#tarr,p2arrAvg = np.loadtxt(fname,delimiter=',',unpack=True)



np.savetxt("Tw_heating.txt",np.asarray([K_arr,tw_arr1,tw_arr2,tw_arr3]).T)
#plt.xscale('log')
#plt.yscale('log')
#plt.legend(loc=0)
#plt.xlabel('$t$')

#plt.xlabel('$t$')
#plt.ylabel('$<p^2>$')
#plt.tight_layout(pad=1)
#plt.savefig('scaled_heating2.pdf')

#plt.show()

"""
plt.figure()
alpha=2.0
beta=0
delta=1.0


for idx,K in enumerate(K_arr[6::2]):
	
	print(K)
	gamma = 0.5
	fname = 'Poisson_K2=%.3f_%s.txt'%(K,gamma)
	
	tarr,p2arrAvg = np.loadtxt(fname,delimiter=',',unpack=True)

	#plt.plot(((1*np.exp(-gamma))**(-delta))*tarr*K**alpha,(p2arrAvg)*K**beta,'r-',label="K=%.3f, gamma=%.3f"%(K,gamma), alpha=0.7,linewidth=2)
	plt.plot((1.0/gamma**2.0*np.exp(-1*gamma**(-delta)))*tarr*K**alpha,(p2arrAvg)*K**beta,'r-',label="K=%.3f, gamma=%.3f"%(K,gamma), alpha=0.7,linewidth=2)
	#plt.plot(((1/gamma)*(np.exp(-gamma))**(-delta))*tarr*K**alpha,(p2arrAvg)*K**beta,'r-',label="K=%.3f, gamma=%.3f"%(K,gamma), alpha=0.7,linewidth=2)
	#plt.plot(((1/gamma)**(-delta))*tarr*K**alpha,(p2arrAvg)*K**beta,'r-',label="K=%.3f, gamma=%.3f"%(K,gamma), alpha=0.7,linewidth=2)
	
	gamma = 1.0
	fname = 'Poisson_K2=%.3f_%s.txt'%(K,gamma)
	
	tarr,p2arrAvg = np.loadtxt(fname,delimiter=',',unpack=True)

	#plt.plot(((1*np.exp(-gamma))**(-delta))*tarr*K**alpha,(p2arrAvg)*K**beta,'g-',label="K=%.3f, gamma=%.3f"%(K,gamma), alpha=0.7,linewidth=2)
	plt.plot((1.0/gamma**2.0*np.exp(-1*gamma**(-delta)))*tarr*K**alpha,(p2arrAvg)*K**beta,'g-',label="K=%.3f, gamma=%.3f"%(K,gamma), alpha=0.7,linewidth=2)
	#plt.plot(((1/gamma)*(np.exp(-gamma))**(-delta))*tarr*K**alpha,(p2arrAvg)*K**beta,'g-',label="K=%.3f, gamma=%.3f"%(K,gamma), alpha=0.7,linewidth=2)
	#plt.plot(((1/gamma)**(-delta))*tarr*K**alpha,(p2arrAvg)*K**beta,'g-',label="K=%.3f, gamma=%.3f"%(K,gamma), alpha=0.7,linewidth=2)

	gamma = 2.0
	fname = 'Poisson_K2=%.3f_%s.txt'%(K,gamma)
	
	tarr,p2arrAvg = np.loadtxt(fname,delimiter=',',unpack=True)

	#plt.plot(((1*np.exp(-gamma))**(-delta))*tarr*K**alpha,(p2arrAvg)*K**beta,'b-',label="K=%.3f, gamma=%.3f"%(K,gamma), alpha=0.7,linewidth=2)
	plt.plot((1.0/gamma**2.0*np.exp(-1*gamma**(-delta)))*tarr*K**alpha,(p2arrAvg)*K**beta,'b-',label="K=%.3f, gamma=%.3f"%(K,gamma), alpha=0.7,linewidth=2)
	#plt.plot(((1/gamma)*(np.exp(-gamma))**(-delta))*tarr*K**alpha,(p2arrAvg)*K**beta,'b-',label="K=%.3f, gamma=%.3f"%(K,gamma), alpha=0.7,linewidth=2)
	#plt.plot(((1/gamma)**(-delta))*tarr*K**alpha,(p2arrAvg)*K**beta,'b-',label="K=%.3f, gamma=%.3f"%(K,gamma), alpha=0.7,linewidth=2)

	#tarr,p2arrAvg = np.loadtxt(fname,delimiter=',',unpack=True)

plt.xscale('log')
plt.yscale('log')
plt.legend(loc=0)
#plt.xlabel('$t$')
#plt.xlim(100,10000)
plt.xlabel('$\\frac{e^{-1/\gamma}}{\gamma^2}K^{%.2f}t$'%(alpha))
plt.ylabel('$K^{%.2f}<p^2>$'%(beta))

plt.tight_layout(pad=1)
plt.savefig('unscaled_heating2.pdf')

plt.show()


plt.figure()
print("The treshold amount is choosen to be the scaling exponent T \sim t^a, with a > 0.3. The fitting is done with gap of 50 time steps.")
x=np.log(1/K_arr)
y=(np.log(tw_arr))
plt.plot(x,y,'o')
coef = np.polyfit(x,y,1)
		
poly1d_fn = np.poly1d(coef) 

#expected to grow as 1/K^\alpha, where \alpha = n		
plt.plot(x,poly1d_fn(x), '-',label="$t^* \sim %.2f /K^{%.2f}$"%(np.exp(coef[1]),coef[0]))


plt.xlabel('$log(1/K)$')
plt.ylabel("${log(t^*)}$")
plt.legend()		
plt.tight_layout(pad=0.2)
plt.savefig('tstar_scaling_MP2_log_log.pdf')
plt.show()

plt.figure()
x=(1/K_arr)
y=(np.log(tw_arr))
plt.plot(x,y,'o')
coef = np.polyfit(x,y,1)
		
poly1d_fn = np.poly1d(coef) 
		
plt.plot(x,poly1d_fn(x), '-',label="$t^* \sim e^{%.2f/ K{+%.2f}}$"%(coef[0],coef[1]))

plt.xlabel('$(1/K)$')
plt.ylabel("$log(t^*)$")
plt.legend()		
plt.tight_layout(pad=0.2)
plt.savefig('tstar_scaling_MP2_log_lin.pdf')
plt.show()
#plt.plot(tarr*K**alpha,(p2arrAvg)*K**beta,'-',label="K=%s"%(K), alpha=0.7,linewidth=2)
###########################
"""
"""
K=0.1
alpha=2.5
beta=0
tarr,p2arrAvg = np.loadtxt('seq_K=%s.txt'%(K),delimiter=',',unpack=True)

plt.plot(tarr*K**alpha,(p2arrAvg)*K**beta,'-',label="K=%s"%(K), alpha=0.7,linewidth=2)

K=0.3
alpha=2.5
beta=0
tarr,p2arrAvg = np.loadtxt('seq_K=%s.txt'%(K),delimiter=',',unpack=True)

plt.plot(tarr*K**alpha,(p2arrAvg)*K**beta,'-',label="K=%s"%(K), alpha=0.7,linewidth=2)

K=0.5
alpha=2.5
beta=0
tarr,p2arrAvg = np.loadtxt('seq_K=%s.txt'%(K),delimiter=',',unpack=True)

plt.plot(tarr*K**alpha,(p2arrAvg)*K**beta,'-',label="K=%s"%(K), alpha=0.7,linewidth=2)

K=0.7
alpha=2.5
beta=0
tarr,p2arrAvg = np.loadtxt('seq_K=%s.txt'%(K),delimiter=',',unpack=True)

plt.plot(tarr*K**alpha,(p2arrAvg)*K**beta,'-',label="K=%s"%(K), alpha=0.7,linewidth=2)

plt.xscale('log')
plt.yscale('log')
plt.legend(loc=0)
#plt.xlabel('$t$')
plt.xlabel('$K^{%s}t$'%(alpha))
plt.ylabel('$<p^2>$')
plt.show()
"""
