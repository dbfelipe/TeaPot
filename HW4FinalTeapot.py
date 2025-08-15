import pygame
from pygame.locals import *
import numpy as np

from OpenGL.GL import *
from OpenGL.GLU import *
import pywavefront

scene = pywavefront.Wavefront('teapot.obj', collect_faces=True)
vertices = scene.vertices
surfaces = []

for mesh in scene.mesh_list:
    for face in mesh.faces:
        if len(face) == 3:  
            surfaces.append(face)

face_normals = []
for face in surfaces:
    v1 = np.array(vertices[face[0]])
    v2 = np.array(vertices[face[1]])
    v3 = np.array(vertices[face[2]])

    edge1 = v2 - v1
    edge2 = v3 - v1
    normal = np.cross(edge1, edge2)
    norm_length = np.linalg.norm(normal)
    if norm_length != 0:
        normal = normal / norm_length
    face_normals.append(normal)


def draw_teapot():
    glBegin(GL_TRIANGLES)
    for i, face in enumerate(surfaces):
        glNormal3fv(face_normals[i])
        for vertex in face:
            glVertex3fv(vertices[vertex])
    glEnd()


def main():
    pygame.init()
    display = (800, 800)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("HW4 - Shaded Teapot")
    clock = pygame.time.Clock()

    # OpenGL Setup
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    glShadeModel(GL_FLAT)

    light_pos = [5.0, -5.0, 5.0, 1.0] 
    ambient = [0.1, 0.1, 0.1, 1.0]
    diffuse = [1.0, 1.0, 1.0, 1.0]

    glLightfv(GL_LIGHT0, GL_POSITION, light_pos)
    glLightfv(GL_LIGHT0, GL_AMBIENT, ambient)
    glLightfv(GL_LIGHT0, GL_DIFFUSE, diffuse)

    glEnable(GL_COLOR_MATERIAL)
    glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)
    glColor3f(0.2, 0.8, 0.2) 

    glMatrixMode(GL_PROJECTION)
    gluPerspective(45, display[0] / display[1], 0.1, 50.0)

    glMatrixMode(GL_MODELVIEW)
    glTranslatef(0.0, -2.0, -12.0)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glRotatef(1, 1, 3, 1)
        draw_teapot()
        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main()