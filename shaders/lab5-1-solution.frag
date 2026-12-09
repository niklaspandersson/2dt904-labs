#version 330

out vec4 fragColor;

const vec3 surfaceColor = vec3(1.0, 0.5, 0.5);

// Directional light, given in WORLD SPACE. The light hits all fragment from the same direction. Simulates a light source "infinitely" far away.
const vec3 lightDir = vec3(1.0, 0.0, 2.0);

const vec3 ambientIntensity = vec3(0.2);

in vec3 normal; // world space

void main() {
  vec3 N = normalize(normal);
  vec3 L = normalize(lightDir);

  vec3 finalColor = vec3(0);

  /* ambient */
  finalColor += surfaceColor*ambientIntensity;

  /* diffuse */
  // use the dot product to get the cos of the angle between the surface normal and light direction. Use max with 0 to ensure that we don't get negative intensities for surfaces facing away from the light.
  float diffuseIntensity = max(0.0, dot(N, L));
  finalColor += surfaceColor*diffuseIntensity;

  fragColor = vec4(finalColor, 1.0);
}
