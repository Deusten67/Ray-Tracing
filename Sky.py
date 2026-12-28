from PIL import Image 

width = 400 
height = 225 

image = Image.new("RGB", (width, height))

for y in range(height): 
    t = y / (height - 1)
    for x in range(width): 
        red = int(128 + t * (255 - 128))
        green = int(178 + t * (225 - 178))
        blue = 255
        image.putpixel((x , y), (red , green , blue))

image.save("Sky.png")
print("DONE!!")