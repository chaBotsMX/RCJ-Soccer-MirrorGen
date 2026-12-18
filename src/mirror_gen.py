"""
 Mirror Gen

 Built by Xaviar (ChaBots Mentor)

         []
 [][][][][][][][][]
 []              []
     []      []
 []              []
 [][][][][][][][][]

"""
import bpy
import math

# Function in mm that gets revolved for the omnidirectional mirror design
def mirrorFunction(x):
    return 0.015*x**2+0.2*x

# Function width (function is drawn in range: [0,width])
width=30
# Number of function steps
precission=100
# Number of function rotation steps
revolution_steps=400
# Scale of 1mm in Blender
millimeter_scale=1.0


# Initialize mesh lists
verts = []
faces = []


# Cross section radius variable
cr=0
# Generate vertices
for i in range(0, precission+1):
    for j in range(0,revolution_steps):
        x = math.sin(j/revolution_steps*math.pi*2)*cr
        y = math.cos(j/revolution_steps*math.pi*2)*cr
        z = mirrorFunction((i/precission)*width)*millimeter_scale
        vert = (x,y,z)
        verts.append(vert)
    cr+=width/precission*millimeter_scale

# Top vertex
vert=(0,0,verts[-1][2])
verts.append(vert)

# Generate face list
count = 0
for i in range(precission):
    for j in range(revolution_steps):
        B = i*revolution_steps+j
        A = i*revolution_steps+(j+1)%revolution_steps
        C = (i+1)*revolution_steps+j
        D = (i+1)*revolution_steps+(j+1)%revolution_steps
 
        face = (A,B,C,D)
        faces.append(face)

# Index of the first vertex on y=f(width)
fn=(precission)*revolution_steps
# Index of top vertex
fv=len(verts)-1

# Append the top faces towards the top vertex
for j in range(revolution_steps):    
    B = fn+j
    A = fn+j
    C = fn+(j+1)%revolution_steps
    D = fv
 
    face = (A,B,C,D)
    faces.append(face)

    
# Create mesh and object
mymesh = bpy.data.meshes.new("Mirror")
myobject = bpy.data.objects.new("Mirror",mymesh)
 
# Set mesh location
myobject.location = bpy.context.scene.cursor.location
bpy.context.collection.objects.link(myobject)
 
# Create mesh from vertices and faces
mymesh.from_pydata(verts,[],faces)
mymesh.update(calc_edges=True)

# Set the material to "mirror"
mirror_m = bpy.data.materials.get("Mirror")
myobject.data.materials.append(mirror_m)