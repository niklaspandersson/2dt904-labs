#version 330

out vec4 fragColor;

// The camera is not at the origin in world space, so we need its position
// to compute the view direction.
uniform vec3 cameraPosition;

const vec3 surfaceColor = vec3(1.0, 0.3, 0.3);



// Directional light, given in WORLD SPACE. The light hits all fragment from the same direction. Simulates a light source "infinitely" far away.
const vec3 lightDir = vec3(1.0, 0.0, 2.0);
const vec3 lightColor = vec3(.4, 0.4, 1.0);

const vec3 ambientIntensity = vec3(0.1);

in vec3 normal; // world space
in vec3 pos;    // world space

void main() {
  vec3 N = normalize(normal);
  vec3 L = normalize(lightDir);
  vec3 V = normalize(cameraPosition - pos);
  vec3 R = reflect(-L, N);

  vec3 finalColor = vec3(0);

  /* ambient */
  finalColor += surfaceColor*ambientIntensity;

  /* diffuse */
  // use the dot product to get the cos of the angle between the surface normal and light direction. Use max with 0 to ensure that we don't get negative intensities for surfaces facing away from the light.
  float diffuseIntensity = max(0.0, dot(N, L));
  finalColor += surfaceColor*lightColor*diffuseIntensity;

  /* specular */
  // only calculate specular reflections if the surface actually recieves light
  const float SpecularExponent = 6.0;
  if(diffuseIntensity > 0.0) {
    float angle = max(dot(R, V), 0.0);
    float specularIntensity = pow(angle, SpecularExponent);

    finalColor += lightColor*specularIntensity;
  }

  fragColor = vec4(finalColor, 1.0);
}
