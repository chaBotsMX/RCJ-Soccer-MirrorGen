# ChaBots MirrorGen

This tool is a mirror generator made in Blender+Python to help RoboCup Jr. teams simulate and iterate over their omnidirectional mirror designs.

This is a tool that I rediscovered from my first year as ChaBots mentor between 2019 and 2020, and I decided to publish it in case it might be of use to any other RoboCup Jr. teams out there.

# How to use this tool?

If you open up the .blend file you will see this:

<img width="2284" height="1200" alt="mirrorgen" src="https://github.com/user-attachments/assets/572dded2-06b6-45f4-9b37-41c7ea4e0032" />

             
If you look at the scripting window, you will see this function defined at the top:
``` python
# Function in mm that gets revolved for the omnidirectional mirror design
def mirrorFunction(x):
    return 0.015*x**2+0.2*x
```
This is the function that gets turned into a solid of revolution and gets the "Mirror" material assigned to it.

You can also control how wide the omnidirectional mirror will be by adjusting the width of the function, and you can also control how many vertices will be generated for the final geometry:
```python
# Function width (function is drawn in range: [0,width])
width=30
# Number of function steps
precission=100
# Number of function rotation steps
revolution_steps=400
# Scale of 1mm in Blender
millimeter_scale=1.0
```
Once you've adjusted the parameters and function, you can press the Play button to run the script and generate the mirror. The mirror will be placed on the current position of the cursor.

<img width="533" height="67" alt="image" src="https://github.com/user-attachments/assets/62f65a38-aa74-4bfa-b02a-516e7b52c854" />

