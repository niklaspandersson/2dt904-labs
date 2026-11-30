#version 330

uniform mat4 mModel;
in vec3 position;
in vec3 vertexColor;

out vec3 color;
void main()
{
  gl_Position = mModel * vec4(position, 1.0);
  color = vertexColor;
}