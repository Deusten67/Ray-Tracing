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

sphere_Center = (0, 0, -1)
sphere_radius = (0.5)

def hit_sphere(direction): 
    b = dot(direction, sphere_Center)
    c = dot(sphere_Center, sphere_Center) - sphere_radius ** 2 
    d = b**2 - c
    if d < 0:
        return None 
    return b - math.sqrt(d)

def ray_color(direction): 
    distance = hit_sphere(direction)
    if distance is not None :
        return (255, 80, 80)
    t = 0.5 * (1 - direction[1])
    red = int(128 + t * (255 -128))
    green = int(178 + t * (255 - 178))
    blue = 255 
    return(red, green, blue)

image = Image.new("RGB", (width, height))

for y in range(height):
    for x in range(width):
        view_x = (x / (width - 1) - 0.5) * view_width
        view_y = (0.5 - y / (height - 1)) * view_height
        direction = normalize((view_x, view_y, -1))
        image.putpixel((x, y), ray_color(direction))


image.save("step3.png")
print("DONE!!") 