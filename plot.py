import numpy as np
import matplotlib.pyplot as plt
#w=1.959,b=-1.919
#w=-4.485,b=-0.853
#w=13.52,b=-1.496
#w=1.611,b=-1.666
#w=0.930,b=-1.840
#w=6.445,b=-1.737
    #w=-0.184,b=-1.786
#w=1.141,b=-1.409
#w=-2.903,b=0.902
#w=1.312,b=-1.724
x = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
y = []
w = -1.182
b = -1.586
for a in x:
    y.append(1 / (1 + np.exp(-((w*a)+b))))

plt.plot(x, y)
plt.xlabel("potential input")
plt.ylabel("output")
plt.title("potential outputs for the given w and b")
plt.show()