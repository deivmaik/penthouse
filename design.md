# Penthouse

A duplex on the top two floors of a tower. The living room is 7.00 m high, with a full wall of glass to the south over the city at dusk. A gallery upstairs looks down into it.

## The idea

One tall room does the work, and everything else stays quiet around it. Three materials carry the whole home: dark walnut, one veined marble, and brushed brass in thin lines only. The light is low and warm, so the city stays the brightest picture in the room.

## Main sizes

| | |
|---|---|
| Living room height | 7.00 m |
| Lower floor height, under the gallery | 3.20 m |
| Upper floor level | +3.60 m |
| Upper floor height | 3.40 m |
| Glass wall, living room | 10.00 m wide, 7.00 m high |
| Gallery guard | 1.10 m, clear glass |
| Stair | 20 rises of 0.180 m, goings of 0.280 m |

## Areas

Areas are measured to the inside faces of the walls.

| Lower floor | m² | Upper floor | m² |
|---|---|---|---|
| Living room with library | 124.0 | Study | 21.6 |
| Dining | 31.4 | Gallery | 14.4 |
| Kitchen | 33.9 | Landing | 12.5 |
| Entrance hall | 16.1 | Main bedroom | 39.0 |
| Guest toilet | 5.1 | Bathroom | 25.3 |
| Pantry | 11.4 | Dressing room | 20.1 |
| **Home, lower** | **221.8** | **Home, upper** | **133.0** |

The home is 354.8 m² in all. The lift, its lobby and the escape stair add 24.0 m² on each floor and are not counted. The open space over the living room, 88.0 m², is not counted either.

## Decisions

- **One great marble wall.** It runs the full 7 m from floor to ceiling, bookmatched, so the gallery and the living room share it. The fireplace is a long low cut in it. The same stone comes back only on the kitchen and washstand tops, the bedroom console and one shower wall.
- **The stair hangs off the walnut wall.** Stone treads, no risers and a clear glass guard keep the view open from the hall to the glass.
- **The piano stands by the glass**, and the sofa is long and low, so neither blocks the city.
- **One chandelier.** Alabaster discs in thin brass rings hang at different heights, the lowest at +3.00 m.
- **Kitchen and dining are one room** behind the stair wall, with the same glass and the same view.
- **The bedroom, bath and dressing room form one suite**, away from the gallery. The stone tub stands at the glass.

## Files

- `index.html`: walk through the home in a browser. It opens in the living room at eye height, 1.60 m.
- `penthouse.glb`: the 3D model, in meters, for Blender, SketchUp, Rhino and others. It has the same three cameras as the pictures. The lamps and the city are left out, because each app brings its own light.
- `penthouse-open.glb`: the same model without the roof, to see every room from above.
- `render-1-living-room.png`, `render-2-from-the-gallery.png`, `render-3-main-bedroom.png`: 2400 x 1500, rendered straight from the same model.
- `plan-lower.pdf`, `plan-upper.pdf`: floor plans, 1:50 on A2. `section.pdf`: section A–A, 1:50 on A3. Each also comes as SVG.
- `src/`: the code that made all of this. `spec.py` holds every size once. The model, the plans, the section and the areas all read it.

## What is assumed

The escape stair goes on down through the tower. The 3D model shows only these two floors.

This is a concept design, not for construction. The glass is taken to face south. Wall, floor and roof thicknesses are sensible guesses and no engineer has checked them. The city outside is a made-up picture, not a real place.
