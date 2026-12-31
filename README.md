# Ray Tracer in Python

A ray tracer built step by step in Python, from the first pixel to a full 3D scene.

![Mirror balls](step5b.png)

## About this project

I like graphics because I want to create cool visuals and games. I usually work in Blender, where I can get the color I need with the color nodes. I made this ray tracer to learn how those colors are calculated in code.

## Progress

| Step | What I added | Picture |
|---|---|---|
| 1 | First image | ![First image](step1.png) |
| 2 | Sky made with rays | ![Sky](step2.png) |
| 3 | First sphere | ![First sphere](step3b.png) |
| 4 | Sunlight | ![Sunlight](step4.png) |
| 5 | Ground and shadows | ![Ground and shadows](step4b.png) |
| 6 | Reflections and smooth edges | ![Reflections](step5b.png) |

## How it works

A ray is a line sent from the camera through each pixel into the 3D scene. If it hits an object, the program calculates the color from the object's own color, the sunlight and the shadows. If the object is shiny, the ray bounces and picks up the color of what it sees next. If the ray hits nothing, the pixel gets the color of the sky.

## What I learned

I learned how to find where a ray hits a sphere, how normals and shadows work, and how a function can call itself to make reflections. The hardest part was getting the right color with code. In Blender I can use a color node and see the result right away, but here I had to calculate the red, green and blue values myself.

## How to run

```
py -m pip install pillow
py Step5b.py
```

## Next

- My own scene

## Credits

I learned this step by step with help from Claude, an AI assistant.
