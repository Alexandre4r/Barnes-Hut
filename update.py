from tree import Tree
from config import *
from force import total_force
from node import Node

def create_tree(b_array):
    t = Tree(b_array)
    t.node = Node(t.x, t.y, t.L)
    for body in b_array:
        t.node.insert(body)
    t.node.center_of_mass()
    return t

def update_bodies(b_array, t):
    assert len(b_array) >= 1
    l = t.L / len(b_array)
    for body in b_array:
        fx, fy = total_force(body, t.node, l, -G)
        body.acc = (fx/body.m, fy/body.m)
        body.vlc = (body.vlc[0] + body.acc[0] * T_STEP, body.vlc[1] + body.acc[1] * T_STEP)
        body.x = body.x + body.vlc[0] * T_STEP
        body.y = body.y + body.vlc[1] * T_STEP
    return
