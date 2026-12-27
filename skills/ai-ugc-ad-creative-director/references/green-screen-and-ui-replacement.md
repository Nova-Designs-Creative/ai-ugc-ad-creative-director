# Green screen and product UI replacement

This is a production requirement, not a style choice. Generated interfaces come out blurry, misspelled or invented.

## Contents

- Deciding the treatment
- The green-screen block
- Shot design that keys cleanly
- Keyframe-first method
- Product assets
- Accepting or rejecting a clip

## Deciding the treatment

Check every scene for laptops, monitors, phones, tablets, smart displays, browser windows, dashboards, code editors and apps, including devices in the background.

Then ask: **does the viewer need to see what is on it?**

| Situation | Treatment |
|---|---|
| Creator handles or shows a device and its content matters | **1. Green Screen Replacement** (default) |
| Viewer must read or follow clicks for more than about 2 seconds | **2. Actual Screen Recording**, full frame |
| Creator points at empty space or gestures while UI floats beside them | **3. Post-Production UI Overlay** |
| Long demo where the creator's reaction matters | **4. Picture-in-Picture Demonstration** |
| Device visible but irrelevant, such as a closed or dark laptop | **5. Clean Blank Display** |
| No device in frame | **6. No Screen Content Required** |

Write the treatment's exact name on the scene card.

Good pairing: a 2 to 4 second green-screen shot establishes that the creator is using the product, then a cut to a real recording does the explaining. Screens inside a vertical video are small, so do not ask a green-screen shot to carry readable detail.

## The green-screen block

Paste into every prompt whose scene uses treatment 1, changing only the device name:

```text
SCREEN: The [laptop] display is a solid, flat, uniform chroma green (#00B140), edge to edge, evenly lit, matte and identical in every frame, like a sheet of plain green paper. The display shows no text, icons, buttons or logos, and is free of gradients, reflections and glare. Only the display area is green; the bezel, body, hands, clothing and room keep their natural colours. The full display and all four corners stay visible and unobstructed. The device keeps its real shape and proportions and stays nearly still.
```

State it as the look of the display. Do not mention what the software does or name the product in the same prompt, because models will try to draw it.

For treatment 5 use:

```text
SCREEN: The [laptop] display is switched off, plain matte black, with no text, icons or reflections.
```

## Shot design that keys cleanly

- **Angle:** the display faces the camera within about 30 degrees. Steeper angles shrink the UI and make edges shimmer.
- **Size:** the display fills at least a third of the frame width.
- **Movement:** locked or barely moving camera while the screen is visible. If the creator turns the device toward the camera, have the turn finish early and hold for at least 2 seconds; replace only the held part, or cut in once it settles.
- **Hands:** keep fingers off the display. If a tap is needed, use one finger briefly near an edge, and expect masking work.
- **Focus:** the display stays in focus. Defocused edges key badly.
- **Wardrobe and room:** no green clothes. Move plants away from the device.
- **Blue instead of green:** if green cannot be avoided in the scene, use flat chroma blue (#0047BB) and say so on the scene card and in the edit plan.
- **One green device per shot.**

## Keyframe-first method

Use this when text-only generation gives an uneven green or a fake interface:

1. Generate a still of the shot with the green display.
2. Check it. If the green is patchy, paint the display flat green in any image editor.
3. Get approval, then use it in the video:
   - **Muse Video 2.0 (default)** has no start-frame input, so attach the still as an image reference and say the device and its flat green display match it. This guides the shot but does not guarantee it.
   - If the green still comes out wrong, repair a good take with Muse's `video_edit` mode, or generate that one shot on a model with a **start frame**.

Fixing a still is cheap compared with regenerating video.

## Product assets

- User screenshots and recordings are authoritative. Do not redraw, "improve", relabel or fill gaps in the interface.
- If an asset is missing, list exactly what to capture: screen, state, sample data, aspect ratio, length.
- Never replace a missing asset with a mock-up that looks real. Leave it as an open item.
- Remove personal data, customer names, API keys and internal URLs before use.

Capture instructions for the user are in `product-demonstration.md`. Removal and replacement steps are in `post-production-workflow.md`.

## Accepting or rejecting a clip

Scrub the clip frame by frame around movement. Reject it if:

- the green flickers, shifts hue or shows a gradient
- any text, icon or cursor appears
- the device warps, or a corner leaves frame during the section to be replaced
- green spills onto the face or hands enough to notice
- fingers merge with the display

Minor spill or one soft edge is fixable in the edit. A warping device is not.
