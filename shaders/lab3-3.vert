#version 330

uniform mat4 mModel;
uniform float time;
in vec3 position;

out vec3 color;

float rand(vec2 co)
{
    return fract(sin(dot(co.xy ,vec2(12.9898,78.233))) * 43758.5453);
}

void main()
{
  int gridSize = 4;
  vec3 offset = vec3((gl_InstanceID % gridSize), (gl_InstanceID / gridSize), 0.0)/float(gridSize);

  vec4 modelPosition = mModel * vec4(position, 1.0);
  vec4 instancePosition = modelPosition + vec4(offset, 0);

  float red = rand(vec2(gl_InstanceID+17))+0.3;
  float green = rand(vec2(gl_InstanceID+11))+0.3;
  float blue = rand(vec2(gl_InstanceID+23))+0.3;

  vec3 instanceColor = vec3(red, green, blue);
  
  gl_Position = instancePosition;
  color = instanceColor;
}