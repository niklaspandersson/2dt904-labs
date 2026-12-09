import pygame
from OpenGL.GL import *
from glslprogram import Program
from matrix import Matrix
from meshes import load
import math 

def readFile(name: str):
    with open(name, encoding='utf-8') as f:
        return f.read()
    
vsCode = readFile('./shaders/lab5-2-solution.vert')
fsCode = readFile('./shaders/lab5-2-solution.frag')

def main():
    # init pygame modules
    pygame.init()

    # use a core ogl profile for cross-platform compatibility
    pygame.display.gl_set_attribute(
        pygame.GL_CONTEXT_PROFILE_MASK, pygame.GL_CONTEXT_PROFILE_CORE)

    # create and display the window
    pygame.display.set_mode(
        [512, 512], pygame.DOUBLEBUF | pygame.OPENGL, vsync=1)
    pygame.display.set_caption("2DT904 - Illumination")


    # Lab specific stup
    program = Program(vsCode, fsCode)
    program.use()
    drawCount = load(program.programId, "./models/monkey")

    projection = Matrix.makePerspective()
    invCameraPos = Matrix.makeTranslation(0, 0, -4)
    mProjView = projection @ invCameraPos
    program.setUniformMat4('mProjView', mProjView)

    # Camera position in world space (the inverse of invCameraPos), needed for the specular term
    program.setUniformVec3('cameraPosition', (0.0, 0.0, 4.0))

    glEnable(GL_CULL_FACE)
    glEnable(GL_DEPTH_TEST)

    # Main loop setup
    clock = pygame.time.Clock()
    clock.tick(60)
    time = 0
    running = True
    pause = False

    # Main loop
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

            # Lab specific render code
            glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
            rotation = time * 0.5
            mModel = Matrix.makeRotationY(math.pi+rotation) @ Matrix.makeRotationX(math.pi/8)
            program.setUniformMat4('mModel', mModel)
            # The model is indexed, so draw using the index buffer
            glDrawElements(GL_TRIANGLES, drawCount, GL_UNSIGNED_SHORT, None)
            
            pygame.display.flip()

    pygame.quit()

main()
