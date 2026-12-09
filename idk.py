from ursina import *

app = Ursina()

pl = Entity(model="cube", color=color.pink, origin=(0,-0.5,0), collider='box')
pl1 = Entity(model="cube", color=color.blue, position=(1,0,0), origin=(0,-0.5,0))
pl2 = Entity(model="cube", color=color.orange, position=(2,0,0), origin=(0,-0.5,0))
pl3 = Entity(model="cube", color=color.black, position=(3,0,0), origin=(0,-0.5,0), collider='box')
plat = Entity(model='plane', scale=128, color=color.red)
plat.collider = BoxCollider(plat, center=Vec3(0,0,0), size=Vec3(1,1,1))
pl.collider = BoxCollider(pl, center=Vec3(0,0,0))

velocity = Vec3(0,0,0)
g = 9.81

def update():
    global velocity
    velocity.y -= g * time.dt    
    pl.position += velocity * time.dt
app.run() 

