# Ray Tracer in Python

A ray tracer built step by step in Python, from the first pixel to an Indonesian pinisi at sunset.

![Pinisi at sunset](final.png)

## About this project

I like graphics because I want to create cool visuals and games. I usually work in Blender, where I can get the color I need with the color nodes. I made this ray tracer to learn how those colors are calculated in code.

## The scene

A pinisi is a traditional sailing ship from South Sulawesi, Indonesia, with two masts and seven sails. I chose it because it comes from my home country, and because I find the shape of its sails interesting.

## Progress

| Step | What I added | Picture |
|---|---|---|
| 1 | First image | ![First image](step1.png) |
| 2 | Sky made with rays | ![Sky](step2.png) |
| 3 | First sphere | ![First sphere](step3b.png) |
| 4 | Sunlight | ![Sunlight](step4.png) |
| 5 | Ground and shadows | ![Ground and shadows](step4b.png) |
| 6 | Reflections and smooth edges | ![Reflections](step5b.png) |
| 7 | Sunset and sea | ![Sunset and sea](step6.png) |
| 8 | Waves, pinisi boat and glowing sails | ![Pinisi](boat.png) |

## How it works

A ray is a line sent from the camera through each pixel into the 3D scene. If it hits an object, the program calculates the color from the object's own color, the sunlight and the shadows. If the object is shiny, the ray bounces and picks up the color of what it sees next. If the ray hits nothing, the pixel gets the color of the sky.

The water is flat. The waves come from tilting the surface normals, so the light bounces in different directions.

## What I learned

I learned how to find where a ray hits a sphere, a box and a triangle, how normals and shadows work, and how a function can call itself to make reflections. The hardest part was getting the right color with code. In Blender I can use a color node and see the result right away, but here I had to calculate the red, green and blue values myself.

## How to run

```
py -m pip install pillow
py Final.py
```

The full picture can take several minutes to render.

## Credits

I learned this step by step with help from Claude, an AI assistant. Claude explained each step and wrote some of the code, including the boat model.
