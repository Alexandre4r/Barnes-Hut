from update import create_tree
from body import Body
from anim import sim

n1 = Body(1000,700,20000, (-0.0000,0))
n2 = Body(1000,1300,20000, (0.0000, 0))
n3 = Body(1300,1500,20000, (0,-0.00000))
n4 = Body(700,1000,20000, (0,0.0000))
n5 = Body(500,1500,20000, (0,-0.00000))

b_array = [n1, n2]

t = create_tree(b_array)

print(t.node)

sim(b_array, t)
