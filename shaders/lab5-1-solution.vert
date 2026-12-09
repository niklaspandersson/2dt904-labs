#version 330

uniform mat4 mProjView;
uniform mat4 mModel;
in vec3 position;
in vec3 vertexNormal;

out vec3 normal;
void main() {
  // Lighting is calculated in WORLD SPACE: transform with the model matrix only.
  vec4 worldSpacePosition = mModel * vec4(position, 1.0);
  gl_Position = mProjView * worldSpacePosition;

  // w = 0 since a normal is a direction (no translation)
  vec4 worldSpaceNormal = mModel * vec4(vertexNormal, 0.0);

  normal = worldSpaceNormal.xyz;
}
