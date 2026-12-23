# Make an object the library doesn't have

**Render one hero for each game**: the character or object that no other game has. It does more for a screen than any other step. Then one to three props of its world. Take the rest from the library.

Same materials, same light, same camera, so the new sprite sits next to the others without looking pasted in.

1. Write a recipe in the project, for example `recipes/teapot.py`, with a `build()` that returns the list of objects, about 2 units tall, centred on the origin. Start from `blender/recipes/rocket.py` (3/4 object), `bolt.py` (flat icon) `mushroom.py`, or `owl.py` and `little_chef.py` (characters with a face).
2. Axes: X is right, Z is up, **the front is -Y**. `VIEW = 'object'` (default) looks from the left at 28 degrees, with a ground shadow: rotate a face about -17 degrees around Z to meet the camera. `VIEW = 'icon'` is almost frontal, no shadow.
3. Building blocks, all from `bubble_studio`:
   ```
   lathe(name, [(radius, z), ...], mat=m)            anything round, profile from bottom to top
   uv_sphere(name, radius, loc, scale, mat=m)        eyes, bellies, wings, puffs
   rounded_box(name, (x, y, z), bevel, m)            then set .location and .rotation_euler
   tube(name, [(x, y, z), ...], radius, m)           smiles, handles, stems (returns a list)
   cylinder(name, radius, depth, loc, m, bevel=, rot=)   torus(name, major, minor, loc, rot, m)
   sharp_poly_shape(name, [(x, y), ...], depth, bevel, m)   puffy_shape(...)   flat icons from an outline
   letter('A', '#EF4444')                            puffy letters and short words (returns a list)
   mat_plastic(name, '#hex', rough=.38, coat=.65)    almost everything
   mat_metal  mat_gem  mat_glass  mat_wood  mat_food  mat_weave
   ```
   A face: two dark glossy eyes (`rough=.12, coat=1, grain=0`) with a small white glint on the same side, low and wide apart, cheeks, a `tube` smile.
4. Render, then **look at the picture**:
   ```
   pip install bpy pillow
   python3 <skill>/blender/render_asset.py recipes/teapot.py --out ./assets
   ```
   Add `--samples 16` for quick drafts, `--size 800` for a hero. A render takes 5 to 15 seconds on a laptop CPU.

What makes it look right: 3 colours at most, chunky proportions, every edge rounded, one detail that identifies the object at 48 px. If it needs a label to be recognised, simplify it.

Something standing on something else (owl on a stump) is one recipe, not two sprites: the ground shadow is painted at the bottom of each sprite. See `owl_on_stump.py`.

Don't model characters, logos or products that belong to someone else.
