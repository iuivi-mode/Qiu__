import numpy as np
import random

xd_ = np.array([2,3,4,5])
xp_ = np.array([3,0,4,1])

print(f"{xp_} <-xp , xd-> {xd_}| dot ->{xd_ @ xp_}")

lel = xd_.byteswap(False)
print(lel)