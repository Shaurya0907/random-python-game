from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()

player = FirstPersonController()

forest = Entity(
    model='plane',
    collider='box',
    scale=(20,0,20),
    texture='grass'
)
# EditorCamera()
app.run()

