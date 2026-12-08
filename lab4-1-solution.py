import pygame
from OpenGL.GL import *
from glslprogram import Program
from matrix import Matrix
from meshes import setupCube
from math import pi

def readFile(name: str):
    with open(name, encoding='utf-8') as f:
        return f.read()
    
vsCode = readFile('./shaders/lab4-1.vert')
fsCode = readFile('./shaders/lab4-1.frag')

def main():
    # init pygame modules
    pygame.init()

    # use a core ogl profile for cross-platform compatibility
    pygame.display.gl_set_attribute(
        pygame.GL_CONTEXT_PROFILE_MASK, pygame.GL_CONTEXT_PROFILE_CORE)

    # create and display the window
    pygame.display.set_mode(
        [512, 512], pygame.DOUBLEBUF | pygame.OPENGL, vsync=1)
    pygame.display.set_caption("2DT904 - Hidden surface removal")

    program = Program(vsCode, fsCode)
    program.use()
    drawCount = setupCube(program.programId, 2)
    
    glEnable(GL_CULL_FACE)
    glEnable(GL_DEPTH_TEST)

    projection = Matrix.makePerspective()
    invCameraPos = Matrix.makeTranslation(0, 0, -5)
    mProjView = projection @ invCameraPos

    program.setUniformMat4('mModel', Matrix.makeIdentity())
    program.setUniformMat4('mProjView', mProjView)
    
    clock = pygame.time.Clock()
    clock.tick(60)
    time = 0

    running = True
    pause = False
    while running:
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                pause = not pause            
            if event.type == pygame.QUIT:
                running = False

        dt = clock.tick(60) / 1000.0    # Time in seconds since last frame

        if not pause:
            time += dt

            glClear(GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT)

            # Draw cube near
            mModel = Matrix.makeRotationZ(
                time*pi / 2.5) @ Matrix.makeRotationX(time*pi / 5.5) @ Matrix.makeRotationY(pi / 3.5)
            program.setUniformMat4('mModel', mModel)
            glDrawArrays(GL_TRIANGLES, 0, drawCount)

            # Draw cube far
            mModel = Matrix.makeTranslation(0,0,-20) @ Matrix.makeRotationZ(
                time*pi / 1.5) @ Matrix.makeRotationX(time*pi / .5) @ Matrix.makeRotationY(pi / 1.5)
            program.setUniformMat4('mModel', mModel)
            glDrawArrays(GL_TRIANGLES, 0, drawCount)

            pygame.display.flip()

    pygame.quit()

main()
