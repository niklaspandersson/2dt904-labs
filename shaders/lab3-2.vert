#version 330

uniform mat4 mModel;
uniform float time;
in vec3 position;
in vec3 vertexColor;

out vec3 color;
void main()
{
  vec3 proceduralPosition = position;
  proceduralPosition.x += sin(time*5)*0.5;
  proceduralPosition.y += cos(time*5)*0.5;
  gl_Position = mModel * vec4(proceduralPosition, 1.0);
  color = vertexColor;
}