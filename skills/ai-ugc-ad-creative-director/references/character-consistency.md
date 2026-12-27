# Character consistency

Each clip is generated separately, so the model knows nothing about the previous one. Consistency comes from repeating the same inputs, in this order of strength:

1. Reference images (strongest)
2. A saved character or element, where the platform supports it
3. A word-for-word character lock in every prompt
4. The same model, aspect ratio and resolution for every clip

Use as many as are available.

## The character lock

One paragraph of 50 to 90 words covering appearance, outfit, accessories, setting and light. Write it once, then paste it **unchanged**. Rewording "auburn wavy bob" as "reddish short hair" invites a different person.

Example:

> Woman in her late 20s, medium-brown skin, oval face, thick natural brows, small mole on left cheek, dark brown curly hair in a loose low bun with flyaways, thin silver hoop earrings, plain rust-orange crew-neck sweatshirt. Small home office corner, pale wall, wooden desk, tall snake plant behind her left shoulder, white floor lamp, corkboard with blank paper. Soft daylight from a window at camera left.

Leave out expression and action, which change per scene. Avoid items a model tends to vary: patterns, logos, readable text, stacked jewellery, intricate tattoos.

## Reference images

If the user supplies references, they are the authority; fix the text to match the image. Confirm they have permission to use a real person's likeness.

If there are none, create a small set before any video:

1. **Hero portrait:** front-facing, neutral expression, chest-up, final outfit, final setting.
2. **Three-quarter view:** same person, outfit and light.
3. **Desk shot:** same person seated, with a green-screen device if the ad uses one.

Generate the hero first and get the user's approval, then derive the others **from the hero**, not from text alone. Everything downstream inherits its flaws.

## Voice

Voice drifts more than faces. Choose one approach:

- **Reference audio:** one clean 10 to 12 second sample of the chosen voice supplied with every clip, where the model accepts audio references.
- **Unify afterwards:** generate with native audio, then run every clip through the same voice conversion.
- **Record or generate the full voiceover once** and use it over screen recordings and B-roll. On-camera lines then need lip-sync.

Without reference audio, describe the voice in identical words in every prompt. With it, refer to the sample instead of adding adjectives.

## Continuity between clips

Track these per scene: seated or standing, side the device is on, which hand holds it, light direction, props in frame, hair up or down.

- **Change the framing at each cut.** Going from chest-up to close-up hides small differences and looks like a normal jump cut. Two near-identical framings make every mismatch obvious.
- **Continuous action across a cut:** extend clip A with Muse's `video_extend` mode, or use its last frame as the start frame on a model that supports one. Do not chain more than two or three, because quality degrades.
- **Alternate** creator shots with screen recordings. A cutaway resets the viewer's comparison.

## When a clip drifts

Check in order: lock pasted unchanged? references attached? too much action in one clip? Fix that and regenerate only that clip. If drift is minor, crop tighter or cover with B-roll. If the face is different, never use it.

## Several creators

Only when the concept needs it. Give each a separate lock with contrasting hair, clothing colour and build, and avoid having both speak in one clip. For a one-person skit, keep the face lock and change only the outfit and side of the room.
