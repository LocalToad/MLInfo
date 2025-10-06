import numpy as np
import matplotlib.pyplot as plt


#y = mx+ b
def gen():
    rng =np.random.default_rng()
    w = rng.random()
    b = rng.random()
    return [w, b]

data = [8, 12, 9, 6, 14, 17, 7, 6, 18, 20, 8, 20, 6, 17, 4, 11, 15, 9, 13, 5]
net = gen()
adl = 0
epochs = 100
adl_epoch = []
w_epoch = []
b_epoch = []
for e in range(epochs):
    for i in range(len(data)-1):
        print("w: ", net[0])
        print("b: ", net[1])
        output = (net[0] * data[i]) + net[1]
        if output < 0.001:
            output = 0.001
        if output > 0.999:
            output = 0.999
        z_hat = 1 / (1 + np.exp(-output))
        if data[i+1] > data[i]:
            z = 1
        elif data[i+1] < data[i]:
            z = 0
        else:
            z = 0.5
        loss = -(z * np.log10(z_hat) + (1 - z) * np.log10(1-z_hat))
        adl = adl*0.9 + loss*0.1
        print("adl: ", adl)
        g_w = -z / (net[0] * (1-net[0]))*z_hat + (1-z)/(1-(net[0]*(1-net[0]))*z_hat)
        g_b = -z / z_hat + (1-z) / (1-z_hat)
        net[0] = net[0] - (0.001*g_w)
        net[1] = net[1] - (0.001*g_b)
    adl_epoch.append(adl)
    w_epoch.append(net[0])
    b_epoch.append(net[1])
print(adl_epoch)
x_values = list(range(epochs))
plt.plot(x_values, adl_epoch)
plt.xlabel("epoch")
plt.ylabel("adl")
plt.title("adl over epochs")
plt.show()
plt.plot(x_values, w_epoch)
plt.xlabel("epoch")
plt.ylabel("adl")
plt.title("w over epochs")
plt.show()
plt.plot(x_values, b_epoch)
plt.xlabel("epoch")
plt.ylabel("adl")
plt.title("b over epochs")
plt.show()

