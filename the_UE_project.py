from engine import Engine
from scene import Scene
from game_object import GameObject
from components.mesh_component import MeshComponent
from meshes import create_cube
import glm

class MyGame(Engine):
    def on_start(self):
        cube = GameObject("MyCube")
        cube.mesh = MeshComponent(create_cube(), color=(1.0, 0.5, 0.2))
        self.scene.add(cube)
        self._cube = cube

    def on_update(self, dt):
        self._cube.transform.rotation.y += 90 * dt   # spin!

if __name__ == "__main__":
    MyGame(title="My Game", width=1280, height=720).run()
