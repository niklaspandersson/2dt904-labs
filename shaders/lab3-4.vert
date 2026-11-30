#version 330

in vec3 position;

uniform mat4 mModel;
uniform float time;

// returns a psudo-random float based on a 2d-coordinate
// Will always return the same value for the same id
float rand(vec2 co)
{
    return fract(sin(dot(co.xy ,vec2(12.9898,78.233))) * 43758.5453);
}

//map from [0,1) to [-1, 1)
float unitToClip(float v) {
  return v*2.0 - 1.0;
}

void main()
{
  vec4 modelPosition = mModel * vec4(position, 1.0);

  // Use InstanceID and an an extra, arbitrary, value to get a couple of different pseudo-random values for each instance
  float instanceRand = rand(vec2(gl_InstanceID,0.0));
  float instanceStartY = rand(vec2(gl_InstanceID,1.0));
  float instanceSpeed = rand(vec2(gl_InstanceID,10.0));

  instanceSpeed = 0.4 + instanceSpeed*0.3;

  float instanceX = unitToClip(instanceRand);
  
  // use fract to "loop" in the range [0,1)
  // (fract cuts away any whole numbers, only keeping the fractional part)
  float instanceY = -unitToClip(fract(instanceStartY + time*instanceSpeed));

  vec4 offset = vec4(instanceX, instanceY, 0, 0);

  vec4 instancePosition = modelPosition + offset;
  gl_Position = instancePosition;
}