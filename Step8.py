from PIL import Image
import math
import random
 
width = 1200
height = 675
samples = 16
 
view_height = 2.0
view_width = view_height * width / height
 
# Each sphere: center, radius, color, shine
spheres = [
    ((0, -1000.5, -1), 1000, (20, 50, 90), 0.6),
]

sail = (255, 220, 170)
 
wood = (130, 75, 45)
dark_wood = (80, 45, 30)
sail = (245, 235, 215)
 
# Each box: low corner, high corner, color
boxes = [
    ((0.18, -0.3, -2.02), (0.21, 0.92, -1.99), dark_wood),
    ((0.78, -0.3, -2.02), (0.81, 0.65, -1.99), dark_wood),
    ((0.72, -0.3, -2.08), (1.05, -0.17, -1.92), wood),
]
 
# Each triangle: three corners, color
triangles = [
    # Hull, near side
    ((-0.35, -0.22, -2), (0.0, -0.55, -1.85), (0.0, -0.3, -1.85), wood),
    ((0.0, -0.3, -1.85), (0.0, -0.55, -1.85), (1.0, -0.55, -1.85), wood),
    ((0.0, -0.3, -1.85), (1.0, -0.55, -1.85), (1.15, -0.25, -1.85), wood),
    # Bowsprit
    ((-0.35, -0.24, -2), (-0.3, -0.27, -2), (-0.7, -0.1, -2), dark_wood),
    # Three front sails
    ((0.18, 0.62, -2), (-0.65, -0.08, -2), (-0.35, -0.12, -2), sail),
    ((0.18, 0.5, -2), (-0.38, -0.1, -2), (-0.15, -0.15, -2), sail),
    ((0.18, 0.38, -2), (-0.12, -0.15, -2), (0.12, -0.18, -2), sail),
    # Main sail and its top sail
    ((0.22, -0.18, -2), (0.72, -0.18, -2), (0.22, 0.42, -2), sail),
    ((0.72, -0.18, -2), (0.62, 0.55, -2), (0.22, 0.42, -2), sail),
    ((0.22, 0.46, -2), (0.6, 0.59, -2), (0.22, 0.73, -2), sail),
    # Back sail and its top sail
    ((0.82, -0.12, -2), (1.25, -0.12, -2), (0.82, 0.33, -2), sail),
    ((1.25, -0.12, -2), (1.15, 0.43, -2), (0.82, 0.33, -2), sail),
    ((0.82, 0.37, -2), (1.13, 0.47, -2), (0.82, 0.63, -2), sail),
]
 
def dot(a, b):
    return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]
 
def subtract(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])
 
def move(origin, direction, distance):
    return (origin[0] + direction[0] * distance,
            origin[1] + direction[1] * distance,
            origin[2] + direction[2] * distance)
 
def normalize(v):
    length = math.sqrt(dot(v, v))
    return (v[0] / length, v[1] / length, v[2] / length)
 
light_direction = normalize((-1, 0.3, -1))
 
def hit_sphere(origin, direction, center, radius):
    to_center = subtract(center, origin)
    b = dot(direction, to_center)
    c = dot(to_center, to_center) - radius**2
    d = b**2 - c
    if d < 0:
        return None
    distance = b - math.sqrt(d)
    if distance < 0.001:
        return None
    return distance
 
def hit_box(origin, direction, low, high):
    enter = -math.inf
    leave = math.inf
    normal = None
    for i in range(3):
        if direction[i] == 0:
            if origin[i] < low[i] or origin[i] > high[i]:
                return None
            continue
        near = (low[i] - origin[i]) / direction[i]
        far = (high[i] - origin[i]) / direction[i]
        side = -1
        if near > far:
            near, far = far, near
            side = 1
        if near > enter:
            enter = near
            normal = [0, 0, 0]
            normal[i] = side
        leave = min(leave, far)
    if enter > leave or enter < 0.001:
        return None
    return enter, normal
 
def cross(a, b):
    return (a[1]*b[2] - a[2]*b[1],
            a[2]*b[0] - a[0]*b[2],
            a[0]*b[1] - a[1]*b[0])
 
def hit_triangle(origin, direction, a, b, c):
    normal = normalize(cross(subtract(b, a), subtract(c, a)))
    slope = dot(normal, direction)
    if abs(slope) < 0.000001:
        return None
    distance = dot(normal, subtract(a, origin)) / slope
    if distance < 0.001:
        return None
    point = move(origin, direction, distance)
    for start, end in ((a, b), (b, c), (c, a)):
        side = cross(subtract(end, start), subtract(point, start))
        if dot(side, normal) < 0:
            return None
    if slope > 0:
        normal = (-normal[0], -normal[1], -normal[2])
    return distance, normal

boat_center = (0.28, 0.18, -2)
boat_radius = 1.1

def near_boat(origin, direction):
    to_center = subtract(boat_center, origin)
    b = dot(direction, to_center)
    c = dot(to_center, to_center) - boat_radius**2
    return c < 0 or (b > 0 and b**2 > c)
 
def find_closest(origin, direction):
    best = None
    best_distance = math.inf
    for center, radius, color, shine in spheres:
        distance = hit_sphere(origin, direction, center, radius)
        if distance is not None and distance < best_distance:
            best_distance = distance
            point = move(origin, direction, distance)
            normal = normalize(subtract(point, center))
            if radius == 1000:
                normal = add_waves(point, normal)
            best = (point, normal, color, shine)
            if not near_boat(origin, direction):
             return best
    for low, high, color in boxes:
        hit = hit_box(origin, direction, low, high)
        if hit is not None and hit[0] < best_distance:
            best_distance = hit[0]
            point = move(origin, direction, hit[0])
            best = (point, hit[1], color, 0)
    for a, b, c, color in triangles:
        hit = hit_triangle(origin, direction, a, b, c)
        if hit is not None and hit[0] < best_distance:
            best_distance = hit[0]
            point = move(origin, direction, hit[0])
            best = (point, hit[1], color, 0)
    return best
 
horizon_color = (255, 150, 80)
top_color = (60, 70, 150)
sun_color = (255, 240, 200)
 
def mix(start, end, t):
    return (int(start[0] + t * (end[0] - start[0])),
            int(start[1] + t * (end[1] - start[1])),
            int(start[2] + t * (end[2] - start[2])))
 
def sky_color(direction):
    t = min(1, max(0, direction[1]) * 1.5)
    color = mix(horizon_color, top_color, t)
    sun = max(0, dot(direction, light_direction))
    if sun > 0.996:
        return sun_color
    return mix(color, sun_color, 0.6 * sun**60)
 
wave_height = 0.05
 
def add_waves(point, normal):
    x = point[0]
    z = point[2]
    wave_x = math.sin(5 * x + 3 * z) + math.sin(11 * x - 7 * z)
    wave_z = math.sin(14 * z + 2 * x) + math.sin(23 * z - 5 * x)
    return normalize((normal[0] + wave_height * wave_x,
                      normal[1],
                      normal[2] + wave_height * wave_z))
 
def reflect(direction, normal):
    k = 2 * dot(direction, normal)
    return (direction[0] - k * normal[0],
            direction[1] - k * normal[1],
            direction[2] - k * normal[2])
 
horizon_color = (255, 150, 80)
top_color = (60, 70, 150)
sun_color = (255, 240, 200)
 
def mix(start, end, t):
    return (int(start[0] + t * (end[0] - start[0])),
            int(start[1] + t * (end[1] - start[1])),
            int(start[2] + t * (end[2] - start[2])))
 
def sky_color(direction):
    t = min(1, max(0, direction[1]) * 1.5)
    color = mix(horizon_color, top_color, t)
    sun = max(0, dot(direction, light_direction))
    if sun > 0.996:
        return sun_color
    return mix(color, sun_color, 0.6 * sun**60)
 
def ray_color(origin, direction, bounces):
    hit = find_closest(origin, direction)
    if hit is not None:
        point, normal, color, shine = hit
        light = max(0, dot(normal, light_direction))

        if find_closest(point, light_direction) is not None:
            light = 0

        if color == sail:
            light = abs(dot(normal, light_direction))

 
        if find_closest(point, light_direction) is not None:
            light = 0
        
        brightness = 0.4 + 0.6 * light
        red = int(color[0] * brightness)
        green = int(color[1] * brightness)
        blue = int(color[2] * brightness)
 
        if shine > 0 and bounces > 0:
            mirror = ray_color(point, reflect(direction, normal), bounces - 1)
            red = int(red + shine * (mirror[0] - red))
            green = int(green + shine * (mirror[1] - green))
            blue = int(blue + shine * (mirror[2] - blue))
        return (red, green, blue)
 
    return sky_color(direction)
 
image = Image.new("RGB", (width, height))
eye = (0, 0, 0)
 
samples = 4
 
for y in range(height):
    for x in range(width):
        total_red = 0
        total_green = 0
        total_blue = 0
        for i in range(samples):
            view_x = ((x + random.random()) / width - 0.5) * view_width
            view_y = (0.5 - (y + random.random()) / height) * view_height
            direction = normalize((view_x, view_y, -1))
            color = ray_color(eye, direction, 3)
            total_red += color[0]
            total_green += color[1]
            total_blue += color[2]
        image.putpixel((x, y), (total_red // samples,
                                total_green // samples,
                                total_blue // samples))
 
image.save("boat.png")
print("DONE!!")
