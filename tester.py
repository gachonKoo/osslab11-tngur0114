import geo.utils as utils

# calculate the length of hypotenuse (c) when a=3 and b=4
a, b = 3, 4
c = utils.pythagoras(a, b)
print('c =', c)

r = 10
area = utils.circle(r)
print('area =', area)
