#version 330

in vec2 uv;

out vec4 fragColor;
void main() {
  const vec4 color1 = vec4(0.2, 0.2, 1.0, 1.0);
  const vec4 color2 = vec4(0.92, 0.91, 0.14, 1.0);
  
  // float col = step(0.2, uv.x);
  float weight = smoothstep(0.2, 0.5, uv.y);

  vec4 finalColor = mix(color1, color2, weight);

  vec2 bigUV = uv * 5;
  vec2 smallUV = fract(bigUV);

  float dist = distance(smallUV, vec2(0.5));
  float circleMask = step(0.48, dist);
  circleMask = 1 - circleMask;

  fragColor = vec4(circleMask*finalColor);
}