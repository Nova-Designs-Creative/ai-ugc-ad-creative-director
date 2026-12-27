# Higgsfield prompt engineering

Higgsfield is a platform hosting many video models. Default to **Muse Video 2.0** and read `muse-video-2.md` for its limits and prompting habits. This file covers what applies to any model. If the user picks another, check its limits before fixing clip lengths.

## Planning clips

- One prompt per clip, one main action per clip.
- **Edit length and generate length differ.** For a shot shorter than the model's minimum (4 seconds on Muse), generate the minimum and trim. Put both numbers on the scene card.
- Most UGC clips work best at 4 to 8 seconds, even when a model allows 30. Shorter clips drift less, and one bad moment costs less to redo.
- Generate a second or so more than needed for clean cut points.
- Split a scene when it has more than one location, more than two actions, a device turn plus long dialogue, or over about 20 spoken words.
- Treatment 2 scenes (Actual Screen Recording) need no generation. Write "No generation needed" and point to the capture brief.

## Prompt order

Models weight early text more. Keep this order:

1. **Format line:** vertical 9:16 phone video, shot type, UGC look
2. **Character lock**, pasted unchanged
3. **Position and continuity:** where they are, what they hold, state carried over
4. **Action:** one or two beats in time order
5. **Expression and body language**
6. **Camera:** framing, height, movement
7. **Dialogue** in quotation marks, with delivery
8. **Audio:** voice description, room tone, "no music"
9. **Screen block**, when a device is in frame
10. **Constraints**

Use `templates/higgsfield-prompt-template.md`. Typical length is 150 to 260 words.

## Writing each part

**Format line.** "Vertical 9:16 smartphone front-camera video, casual creator selfie, natural and unpolished." Avoid cinematic, film, 8K, commercial, bokeh, masterpiece; they pull toward polish.

**Action.** Use time order with physical verbs: "She lowers the phone from her ear, glances at it, then looks into the lens." Emotions alone ("she is frustrated") produce mugging.

**Expression.** Name small muscles: "one eyebrow raised, lips pressed together, half smile at the end".

**Camera.** "Phone held at arm's length, slight natural sway." "Phone propped on the desk, locked." Lock the camera for device shots.

**Dialogue.** Exact words from the scene card, one speaker, in quotes. Spell out numbers, symbols and awkward names the way they sound, and note the change. Add "She says exactly:" to discourage improvising.

**Audio.** Always "no background music": music added per clip cannot be cut together. Ask for quiet room tone.

**Constraints.** Keep them few and mostly positive: one person; natural hands; same outfit and room throughout; clean frame without captions or logos. Long lists of forbidden things can make them appear. Captions are added in the edit because generated ones misspell.

## Reference inputs

- Attach the approved hero image, plus the desk shot for device scenes.
- Use references for identity and setting. Where the model has a start frame, use it only when the clip must open on that exact picture.
- Do not attach product screenshots as references to a video prompt. The model will redraw them.

## Settings to list with each prompt

Model, aspect ratio 9:16, generate length, resolution, audio on or off, references and their role, number of takes. Use the same model for every clip that shows the creator.

## Fixing results

Change one thing at a time.

| Problem | Fix |
|---|---|
| Looks like a commercial | Strip quality words; name the phone, window light, imperfect framing |
| Overacted | Replace emotions with small physical cues; "conversational volume" |
| Speech rushed or cut off | Shorten the line or add 1 to 2 seconds |
| Wrong or extra words | Shorter sentence; repeat "says exactly"; respell |
| Extra fingers, odd grip | Hands out of frame, or resting on the desk |
| Interface appears on the device | Remove product words; move the screen block earlier; keyframe-first method |
| Different face | See `character-consistency.md` |
| Waxy skin | "visible skin texture, no beauty filter" |

After three failed attempts at the same shot, redesign the shot. It is usually asking for too much.

**Test first.** Generate the hardest clip first, normally the device shot, then the hook. If those work, the rest will.
