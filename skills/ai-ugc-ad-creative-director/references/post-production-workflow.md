# Post-production workflow

Ask which editor the user has, or give CapCut steps and add DaVinci Resolve steps only for shots that need them. Menu names move between versions, so name the feature as well as the path.

## Contents

- Choosing the editor and method
- Assembly order
- Screen replacement in CapCut
- Screen replacement in DaVinci Resolve
- Making the insert believable
- Cuts, zooms and interrupts
- Captions, sound and music
- Timeline, export and publishing checks

## Choosing the editor and method

Use the simplest method that survives a phone-sized viewing.

| Shot | Method | Editor |
|---|---|---|
| Full-frame recording | Crop and zoom | Either |
| UI card beside creator | Overlay with pop-in | Either |
| Device still, facing camera squarely | Chroma key, UI underneath, scale and rotate | Either |
| Device still, at an angle | Chroma key plus corner pin | Resolve |
| Device or camera moving | Planar track plus corner pin | Resolve |
| Movement ruins the track | Freeze or slow the held section, cut around it, or regenerate locked | Either |

Position, scale and rotation alone cannot match perspective, so check whether the user's CapCut version offers a four-corner distort. If it does not, and the screen is visibly in perspective, use Resolve for that shot, export it, and bring it back.

## Assembly order

1. Create a 1080×1920 project at the frame rate of the generated clips (about 24 fps for Muse Video 2.0). Its 720p clips are scaled up to fill the frame, while recordings and UI inserts keep full sharpness. Name clips by scene, S1, S2a and so on.
2. Lay the best takes in order and cut the **audio** first: remove breaths, gaps and slow starts.
3. Check it as a radio edit with eyes closed. Fix pacing here.
4. Insert screen recordings.
5. Do screen replacements.
6. Add zooms and interrupts, then captions, then sound effects, then music.
7. Watch on a phone, once muted and once with sound.

## Screen replacement in CapCut

1. Import the green clip and the real screenshot or recording.
2. Put the UI on the main track and the green clip on an overlay track above it. The UI shows **through** the display, so fingers and bezel stay in front.
3. Select the green clip, open Cutout, then Chroma key. Pick the green from the middle of the display.
4. Raise intensity until the green just disappears, then stop. Adjust the shadow setting to recover edges.
5. If skin, hair or a plant is also being removed, mask the clip so the key affects only the device: duplicate it, keep an unkeyed copy underneath with the UI between, and mask the keyed copy to the device area.
6. Scale, move and rotate the UI to fill the display with slight overlap past the edges.
7. Match brightness, contrast and warmth.
8. Play frame by frame at the start, the middle and any movement.

## Screen replacement in DaVinci Resolve

**Locked shot:** put the UI on V1 and the green clip on V2. Key the green in the Color page with the 3D Keyer and an alpha output, using despill. Scale the UI to fit, or do both in Fusion when perspective matters.

**Angled or moving shot, in Fusion:**

1. Open the green clip in Fusion.
2. Add a Planar Tracker, choose a clear reference frame, and draw around the **device body and bezel**. The flat green has no detail to track.
3. Track forward and backward, then set the operation mode to Corner Pin.
4. Connect the UI and place the four corners exactly on the display's corners.
5. Key the display in the original clip with Delta Keyer. Use a garbage matte so only the device area is keyed.
6. Merge the keyed footage **over** the pinned UI, so hands stay in front.
7. Check the corners at the first, middle and last frame.

## Making the insert believable

- Lower the UI's contrast slightly. Real screens filmed by a phone are never pure black or pure white.
- Match colour temperature to the room, blur by about half a pixel to match camera sharpness, and add matching grain.
- Add a faint reflection at 5 to 10 percent only if the room would produce one.
- Suppress leftover green on hands and bezel.
- Round the corners to match the device.
- If the UI is a recording, make sure clicks line up with the hand movements.

**Accuracy check:** compare the final frame with the original asset. Nothing cropped misleadingly, nothing altered, text legible or clearly not meant to be read.

## Cuts, zooms and interrupts

- **Jump cuts** on sentence breaks. Cut a few frames tight on both sides.
- **Punch-ins** of 105 to 120 percent on a key word; stay near 110 on 720p clips so they do not go soft. Instant, not eased, unless building to a reveal.
- **Interrupts** every 2 to 4 seconds: a cutaway, a UI card, an emphasized caption, a brief silence.
- Skip wipes, spins, glitches and template transitions. One noticeable effect per ad is plenty.

## Captions

- Auto-generate, then correct by hand, especially the product name.
- 2 to 5 words at a time, bold plain sans-serif, white with a dark outline or box, one accent colour.
- Keep clear of platform buttons. A conservative working area avoids the top 10 percent, the bottom 25 percent and the right 15 percent; check the platform's current safe-zone template.
- Hook text sits on screen from the first frame.
- Do not cover the product UI. Move captions up during demonstrations.

## Sound and music

- Voice first: light noise reduction, gentle compression, equal loudness across clips.
- Put one continuous room-tone layer under everything. It hides differences between clips.
- Effects: soft click, whoosh or pop on real events only, roughly three to six in 30 seconds.
- Music sits low under speech, about 18 to 24 dB below the voice, and can drop out for the payoff.
- Use music licensed for **commercial** use, such as TikTok's Commercial Music Library. Popular sounds usually are not cleared for ads.

## Timeline

For ads of 20 seconds or more, or whenever there is a screen replacement, fill in the timeline in `templates/post-production-template.md`.

## Final CTA

Creator on camera, product name in text, one action. Hold for 1 to 1.5 seconds after the last word. No animated logo end card.

## Export

1080×1920, H.264 MP4, native frame rate, about 12 to 20 Mbps, AAC audio. Export a version without captions for reuse.

## Before publishing

- Claims, price and offer match the live site
- AI-generated content label switched on, and other disclosure from `claims-and-disclosure.md` in place
- Music cleared for ads
- No personal data in any screen recording
- Hook works muted
- Two or three hook variants exported for testing, with the body unchanged so results are comparable
