import math

def euclidean_distance(p1, p2):
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])

def brute_force_closest(points):
    min_d = float('inf')
    pair = (None, None)
    n = len(points)
    for i in range(n):
        for j in range(i+1, n):
            d = euclidean_distance(points[i], points[j])
            if d < min_d:
                min_d = d
                pair = (points[i], points[j])
    return min_d, pair

def strip_closest(strip, d):
    min_d = d
    pair = (None, None)
    n = len(strip)
    for i in range(n):
        j = i + 1
        while j < n and (strip[j][1] - strip[i][1]) < min_d:
            dist = euclidean_distance(strip[i], strip[j])
            if dist < min_d:
                min_d = dist
                pair = (strip[i], strip[j])
            j += 1
    return min_d, pair

def closest_pair_rec(px, py):
    n = len(px)
    if n <= 3:
        return brute_force_closest(px)
    mid = n // 2
    Qx = px[:mid]
    Rx = px[mid:]
    midpoint_x = px[mid][0]
    Qy = [p for p in py if p[0] <= midpoint_x]
    Ry = [p for p in py if p[0] > midpoint_x]
    dl, pair_l = closest_pair_rec(Qx, Qy)
    dr, pair_r = closest_pair_rec(Rx, Ry)
    if dl < dr:
        d = dl
        min_pair = pair_l
    else:
        d = dr
        min_pair = pair_r
    strip = [p for p in py if abs(p[0] - midpoint_x) < d]
    ds, pair_s = strip_closest(strip, d)
    if ds < d:
        return ds, pair_s
    return d, min_pair

def closest_pair(points):
    if len(points) < 2:
        return None
    px = sorted(points, key=lambda p: (p[0], p[1]))
    py = sorted(points, key=lambda p: (p[1], p[0]))
    return closest_pair_rec(px, py)
