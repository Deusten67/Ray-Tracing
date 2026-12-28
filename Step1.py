from PIL import Image 

width = 400 
height = 225 

image = Image.new("RGB", (width, height))

for y in range(height): 
    for x in range(width): 
        red = int(255 * x / (width - 1))    
        green = int(255 * y / (height - 1))
        blue = 60 
        image.putpixel((x , y), (red , green , blue))

image.save("step1.png")
print("DONE!!")