import sys
#import numpy as np
import os

ds = 0.0010
K0 = 0.001
for idx in range(10):
	#os.system("nohup python MP.py %s &"%K)
	K = round(K0+idx*ds,4)
	print (K)
	os.system("sbatch launcher_Poisson.sh %s %s"%(K,1)) 
        os.system("sbatch launcher_Poisson.sh %s %s"%(K,0.5))
        os.system("sbatch launcher_Poisson.sh %s %s"%(K,0.33) )


