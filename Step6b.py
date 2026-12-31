from PIL import Image
import random
import math

width = 1200
height = 675


view_height = 2.0
view_width = view_height * width / height

# Each sphere: center, radius, color
spheres = [
    ((0, 0, -1), 0.5, (255, 80, 80), 0.3),
    ((0, -1000.5, -1), 1000, (20, 50, 90), 0.6),
    ((0.9, -0.2, -1), 0.3, (240, 240, 240), 0.8),
]

def dot(a, b):
    return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]

def subtract(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])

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

horizon_color = (255, 150, 80)
top_color = (60, 70, 150)
sun_color = (255, 240, 200)

def mix(start, end, t):
    return(int(start[0] + t * (end[0] - start[0])),
           int(start[1] + t * (end[1] - start[1])),
           int(start[2] + t * (end[2] - start[2])))

def skycolor(direction): 
    t = min(1, max(0, direction[1]) *  1.5)
    color = mix(horizon_color, top_color, t)
    sun = max(0, dot(direction, light_direction))
    if sun > 0.996:
        return sun_color
    return mix(color, sun_color, 0.6 * sun ** 60)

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

def find_closest(origin, direction):
    closest = None
    closest_distance = math.inf
    for sphere in spheres:
        distance = hit_sphere(origin, direction, sphere[0], sphere[1])
        if distance is not None and distance < closest_distance:
            closest = sphere
            closest_distance = distance
    return closest, closest_distance

def ray_color(origin, direction, bounces):
    sphere, distance = find_closest(origin, direction)
    if sphere is not None:
        center, radius, color, shine = sphere
        point = (origin[0] + direction[0] * distance,
                 origin[1] + direction[1] * distance,
                 origin[2] + direction[2] * distance)
        normal = normalize(subtract(point, center))
        if radius == 1000: 
            normal = add_waves(point, normal)
        light = max(0, dot(normal, light_direction))

        # Shadow: is something between this point and the sun?
        blocker, _ = find_closest(point, light_direction)
        if blocker is not None:
            light = 0

        brightness = 0.2 + 0.8 * light
        red = int(color[0] * brightness)
        green = int(color[1] * brightness)
        blue = int(color[2] * brightness)
        if shine > 0 and bounces > 0:
            mirror = ray_color(point, reflect(direction, normal), bounces - 1)
            red = int(red + shine * (mirror[0] - red))
            green = int(green + shine * (mirror[1] - green))
            blue = int(blue + shine * (mirror[2] - blue))
        return (red, green, blue)

    t = 0.5 * (1 - direction[1])
    return skycolor(direction)

image = Image.new("RGB", (width, height))
eye = (0, 0, 0)

samples = 16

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

image.save("step6b.png")
print("DONE!!")
