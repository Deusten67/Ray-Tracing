from PIL import Image 
import math

width = 400 
height = 225 

view_height = 2.0
view_width = view_height * width/height

def normalize(v): 
    length = math.sqrt(v[0]**2 + v[1]**2 + v[2]**2)
    return (v[0] / length, v[1] / length, v[2] / length)

def ray_color(direction): 
    t = 0.5 * (1 - direction[1])
    red   = int(128 + t * (255 - 128))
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


image.save("step2.png")
print("DONE!!") 