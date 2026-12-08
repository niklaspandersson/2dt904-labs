# Lab 5 - Lighting

In this lab you will:

1. Implement the phong illumination model in glsl

Throughout the lab we work in the same shader program, `shaders/lab5.vert` and `shaders/lab5.frag`. Both `lab5-1-start.py` and `lab5-2-start.py` load these files, so in part 2 you simply continue where you left off in part 1.

## 1. DIFFUSE LIGHTING - Code along

1. Run `lab5-1-start.py` to see why lighting is often required when we do 3d graphics.
   - The cube is drawn with a single solid color, so all sides look the same and it is very hard to perceive its shape. Lighting will give each side a different brightness depending on how it is oriented relative to the light.
2. Examine `setupCube` in `meshes.py` to see that it provides normals that we can use.
   - Each side of the cube consists of 6 vertices that all share the same normal, the direction perpendicular to that side (e.g. `(0, 0, 1)` for the side facing +z).
   - The normals are available in the vertex shader as the attribute `vertexNormal`.
3. The vertex shader need to pass the normals along to the fragment shader.
   - Declare the attribute `in vec3 vertexNormal;` and an output `out vec3 normal;`
   - The normals are given in object space, but the cube is rotated by `mModel`, so we need to rotate the normals as well. A normal is a _direction_, not a position, so it must not be translated. Use `0.0` as the w-component to make the translation part of the matrix have no effect:

     ```glsl
     vec4 worldSpaceNormal = mModel * vec4(vertexNormal, 0.0);
     normal = worldSpaceNormal.xyz;
     ```

   - Note: transforming normals with the model matrix only works as long as the model is rotated, translated and scaled uniformly. With non-uniform scaling you need the so called _normal matrix_, `transpose(inverse(mat3(mModel)))`.
4. The fragment shader needs to calculate the angle between the surface normal and light direction to determine the intensity of the reflected light. Care must be taken to make sure that these directions are in the same coordinate space. We choose to do the calculations in **world space**. (Sometimes camera space is a more convenient choice, but whichever we pick, everything must be in that space.)
   - Declare the input `in vec3 normal;` in the fragment shader.
   - Add a directional light. A directional light hits all fragments from the same direction and simulates a light source "infinitely" far away, like the sun. We define it in world space, as the direction _towards_ the light:

     `const vec3 lightDir = vec3(1.0, 0.0, 2.0);`

   - The dot product of two unit vectors equals the cosine of the angle between them, which is exactly the intensity we want: `1` when the surface faces the light, `0` when it is perpendicular to it. The interpolated normal is not guaranteed to have length 1, so normalize both vectors:

     ```glsl
     vec3 N = normalize(normal);
     vec3 L = normalize(lightDir);
     float diffuseIntensity = max(0.0, dot(N, L));
     ```

   - We use `max` with 0 since surfaces facing away from the light would otherwise get a negative intensity.
5. Use the surface color along with the calculated intensity to determine the final color of the pixel.
   - Rename `color` to `surfaceColor` to make it clear what it represents, and multiply it with the intensity:

     ```glsl
     vec3 finalColor = vec3(0);
     finalColor += surfaceColor * diffuseIntensity;
     fragColor = vec4(finalColor, 1.0);
     ```

6. Add an ambient component to lighten the parts of the model that is not facing towards the light source.
   - The sides facing away from the light are now completely black. In reality light bounces around and lights up those areas a bit as well. The ambient component is a (very) simple approximation of this, a constant amount of light that hits every surface:

     ```glsl
     const vec3 ambientIntensity = vec3(0.2);
     ...
     finalColor += surfaceColor * ambientIntensity;
     ```

## 2. SPECULAR LIGHTING - Code along

1. Run `lab5-2-start.py` to "see" our new model.
   - The model is loaded with the `load` function in `meshes.py`. It provides positions and normals, just like the cube, so our diffuse lighting works directly.
2. Continue working in the same shader program as in part 1.
3. What extra data do we need for the specular reflection?
   - Diffuse reflection scatters light equally in all directions, so it looks the same no matter where we view it from. Specular reflection (the shiny highlight) reflects light mostly in one direction, so how much we see depends on where the viewer is.
   - Therefore we need the **direction from the surface towards the camera**, `V`. To calculate it we need the position of the fragment and the position of the camera.
4. Again, we need to make sure to have all our positions / directions in the same coordinate system. We are still working in world space, so what do we need to know about the camera?
   - The position of the fragment in world space. Calculate it in the vertex shader and pass it on to the fragment shader:

     ```glsl
     out vec3 pos;
     ...
     vec4 worldSpacePosition = mModel * vec4(position, 1.0);
     gl_Position = mProjView * worldSpacePosition;
     pos = worldSpacePosition.xyz;
     ```

   - The position of the camera in world space. In `lab5-2-start.py` the camera is placed using `Matrix.makeTranslation(0, 0, -4)`, which is the _inverse_ camera transform, so the camera is located at `(0, 0, 4)`. Add a uniform `uniform vec3 cameraPosition;` to the fragment shader and set it from python after `program.use()`:

     ```python
     program.setUniformVec3('cameraPosition', (0.0, 0.0, 4.0))
     ```

   - Now we can calculate the view direction, from the fragment towards the camera:

     `vec3 V = normalize(cameraPosition - pos);`

   - Had we chosen to work in camera space instead, the camera would always be located at the origin and `V` would simply be `normalize(-pos)`. On the other hand, the normals, positions _and_ the light direction would have to be transformed to camera space. Which space to use is a choice, just be consistent!
5. Calculate the reflected direction of the light.
   - glsl has a built in function for this, `reflect(I, N)`, where `I` is the _incoming_ direction, i.e. pointing from the light _towards_ the surface. Our `L` points towards the light, so we need to negate it:

     `vec3 R = reflect(-L, N);`

6. Calculate the specular term from the phong model.
   - The closer the reflected direction `R` is to the view direction `V`, the stronger the highlight. Again we use the dot product to get the cosine of the angle, and `max` to avoid negative values.
   - Raising the result to a power, the _shininess_ or _glossiness_, controls the size of the highlight. A higher exponent gives a smaller and sharper highlight:

     ```glsl
     float angle = max(dot(R, V), 0.0);
     float specularIntensity = pow(angle, 10.0);
     ```

   - Surfaces facing away from the light should not get any highlight, so only add the specular term if `diffuseIntensity > 0.0`.
7. Use the specular intensity along with the light color to compute the specular contribution to the final pixel color.
   - Add a light color, `const vec3 lightColor = vec3(1.0, 1.0, 1.0);`
   - The highlight is a reflection of the light source itself, so its color comes from the light, not from the surface:

     `finalColor += lightColor * specularIntensity;`

   - The diffuse component is also lit by the light, so multiply it with the light color as well: `surfaceColor * lightColor * diffuseIntensity`.
8. Add all components together.
   - The phong illumination model is the sum of the three components:

     ```glsl
     vec3 finalColor = vec3(0);
     finalColor += surfaceColor * ambientIntensity;               // ambient
     finalColor += surfaceColor * lightColor * diffuseIntensity;  // diffuse
     if (diffuseIntensity > 0.0) {
       finalColor += lightColor * specularIntensity;              // specular
     }
     fragColor = vec4(finalColor, 1.0);
     ```

## 3. EXPERIMENT - Try yourself

1. Experiment with the glossiness and light color
   - Try exponents like `2`, `32` and `128` and see how the size of the highlight changes.
   - Try a colored light, e.g. `vec3(1.0, 1.0, 0.5)`. Notice how both the diffuse and the specular components are affected.
2. Try to change from directional light to point light. What has to be changed?
   - A point light has a _position_ instead of a direction, e.g. `const vec3 lightPos = vec3(2.0, 1.0, 3.0);` (in world space).
   - The light direction is then different for every fragment, from the fragment towards the light: `vec3 L = normalize(lightPos - pos);`
   - Optionally, add attenuation so that the light gets weaker with distance, e.g. divide the diffuse and specular contributions by `1.0 + 0.1 * d * d`, where `d = distance(lightPos, pos)`.
3. Extract constants from the shaders to uniforms
   - Replace e.g. `const vec3 lightColor = ...` with `uniform vec3 lightColor;` and set the value from python using `program.setUniformVec3`, the same way as `cameraPosition`. A uniform that is never set will be `0`, so don't forget to set it!
   - For float uniforms, like the shininess, you can use `program.setUniformFloat`.
4. Try to animate the position of the light, have it circle around the world origin (where the object is located)
   - Make the point light position a uniform, and update it every frame in the main loop using `math.cos` and `math.sin`, for instance:

     ```python
     lightPos = (3 * math.cos(time), 1.0, 3 * math.sin(time))
     program.setUniformVec3('lightPos', lightPos)
     ```
