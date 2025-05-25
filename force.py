from config import *
import math

def is_far(body, node, sq_dist):
    if ((node.L) ** 2) / sq_dist < (THETA ** 2):
        return True
    return False

def force_node(body, node, l, C, sq_dist):
    #fmax = (body.m * l)/(100 * T_STEP ** 2)
    f = 0
    if sq_dist != 0:
        f = -G * (body.m * node.m) / sq_dist
    #f = min(f, fmax)
    angle = math.atan2(body.y - node.com[1], body.x - node.com[0])
    fx = f * math.cos(angle)
    fy = f * math.sin(angle)
    return fx, fy

def force_bodies(b1, b2, l, C, sq_dist):
    #fmax = (b1.m * l)/(100 * T_STEP ** 2)
    f = 0
    if sq_dist != 0:
        f = -G * (b1.m * b2.m) / sq_dist
    #f = min(f, fmax)
    angle = math.atan2(b1.y - b2.y, b1.x - b2.x)
    fx = f * math.cos(angle)
    fy = f * math.sin(angle)
    return fx, fy

def total_force(body, node, l, C):
    #cas vide
    if node is None:
        return 0,0

    sq_dist = (body.x - node.com[0]) ** 2 + (body.y - node.com[1]) ** 2 #distance au carré
    fx, fy = 0, 0

    # cas feuille
    if node.child is None:
        if node.b_array is None:
            return 0, 0
        if body not in node.b_array:
            return force_node(body, node, l, C, sq_dist)

        for b in node.b_array:
            if b != body:
                bfx, bfy = force_bodies(body, b, l , C, sq_dist)
                fx += bfx
                fy += bfy
        return fx, fy

    else:
        if is_far(body, node, sq_dist):
            return force_node(body, node, l, C, sq_dist)
        else:
            for child in node.child:
                nfx, nfy = total_force(body, child, l, C)
                fx += nfx
                fy += nfy
            return fx, fy
