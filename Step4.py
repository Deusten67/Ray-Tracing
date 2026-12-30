from PIL import Image 
import math

width = 400 
height = 225 

view_height = 2.0
view_width = view_height * width/height

def normalize(v): 
    length = math.sqrt(v[0]**2 + v[1]**2 + v[2]**2)
    return (v[0] / length, v[1] / length, v[2] / length)

def dot(a, b):
    return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]

sphere_center = (0, 0, -1)
sphere_radius = 0.5

def hit_sphere(direction):
    b = dot(direction, sphere_center)
    c = dot(sphere_center, sphere_center) - sphere_radius**2
    d = b**2 - c
    if d < 0:
        return None
    return b - math.sqrt(d)

light_direction = normalize((1, 1, 1))

def ray_color(direction):
    distance = hit_sphere(direction)
    if distance is not None:
        normal_x = (direction[0] * distance - sphere_center[0]) / sphere_radius
        normal_y = (direction[1] * distance - sphere_center[1]) / sphere_radius
        normal_Z = (direction[2] * distance - sphere_center[2]) / sphere_radius
        red = int(255 * 0.5 * (normal_x + 1))
        green = int(255 * 0.5 * (normal_y + 1))
        blue = int(255 * 0.5 * (normal_Z + 1))
        normal = (normal_x, normal_y, normal_Z)
        light = max(0, dot(normal, light_direction))
        brightness = 0.2 + 0.8 * light
        red = int(255 * brightness)
        green = int(80 * brightness)
        blue = int(80 * brightness)
        return (red, green, blue)
    t = 0.5 * (1 - direction[1])
    red = int(128 + t * (255 - 128))
    green = int(178 + t * (255 - 178))
    blue = 255
    return (red, green, blue)
 

image = Image.new("RGB", (width, height))

for y in range(height):
    for x in range(width):
        view_x = (x / (width - 1) - 0.5) * view_width
        view_y = (0.5 - y / (height - 1)) * view_height
        direction = normalize((view_x, view_y, -1))
        image.putpixel((x, y), ray_color(direction))


image.save("step4.png")
print("DONE!!") 