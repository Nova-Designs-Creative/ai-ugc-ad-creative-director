# Worked example

**Pinloop is an invented product.** This shows format and level of detail for steps 7 to 10. Take the structure, not the lines or the creator. Facts assumed for the example: a visitor opens a shared link, clicks any element to leave a pinned comment without an account, and each comment becomes a task.

This plan passes `scripts/check_plan.py`.

## Script

| Field | Detail |
|---|---|
| Title | Nine voice notes |
| Advertising mode | Problem-Solution |
| Target audience | Freelance web designers with 2 to 8 active clients |
| Platform | TikTok, reused on Reels and Shorts |
| Core message | Clients can click what they mean instead of describing it |
| Evidence basis | C: AI creator. Acted situation and demonstration, no claim of personal use |

Target duration: 30s

**Creator:** Mara, dry and practical, quietly delighted by good tools. Finishes thoughts with a look rather than a word. Energy 5 of 10.

**Micro-hooks:** Scene 3 (live test, answered in Scene 4) and Scene 5 (delayed detail, answered in Scene 6).

**Straight read:** Client feedback should not be a nine-part voice note. Move the thing near the other thing. Which thing? There are forty things. So watch what happens if they get this link instead. They click the actual button, type the note, and it sticks right there on the page. But the part that fixes the chaos? Watch. Every comment turns into a task, so nothing gets lost in the chat. It's called Pinloop. Send your next client the link, not your phone number.

## Character lock

```text
Woman in her late 20s, medium-brown skin, oval face, thick natural brows, small mole on left cheek, dark brown curly hair in a loose low bun with flyaways, thin silver hoop earrings, plain rust-orange crew-neck sweatshirt. Small home office corner, pale wall, wooden desk, white floor lamp behind her left shoulder, corkboard with blank paper. Soft daylight from a window at camera left.
```

## Scenes

### Scene 1

| Field | Description |
|---|---|
| Scene number | 1 |
| Duration | 3s edit / 4s generate |
| Dialogue | "Client feedback should not be a nine-part voice note." |
| Visual | Creator close to the lens, already unimpressed |
| Creator action | Leans in, one slow blink after the line |
| Camera | Close-up, propped phone, locked |
| Expression | Flat, one eyebrow raised |
| On-screen text | "9 voice notes. 1 homepage." |
| Product interaction | None |
| Screen treatment | No Screen Content Required |
| Transition | Hard cut on 'note' |

### Scene 2

| Field | Description |
|---|---|
| Scene number | 2 |
| Duration | 5s edit / 6s generate |
| Dialogue | "Move the thing near the other thing. Which thing? There are forty things." |
| Visual | Creator with a phone at her ear, repeating the message, then looking at the lens |
| Creator action | Listens, repeats the words, lowers the phone |
| Camera | Chest-up, slight handheld sway |
| Expression | Squint, then a tired half laugh |
| On-screen text | POV: client feedback |
| Product interaction | None |
| Screen treatment | Clean Blank Display: the phone screen faces away from camera |
| Transition | Jump cut to a wider framing |

### Scene 3

| Field | Description |
|---|---|
| Scene number | 3 |
| Duration | 4s edit / 5s generate |
| Dialogue | "So watch what happens if they get this link instead." |
| Visual | Laptop on the desk facing camera, creator beside it |
| Creator action | Glances at the laptop, then back to the lens |
| Camera | Medium shot, locked |
| Expression | Small knowing smile |
| On-screen text | "just send a link" |
| Product interaction | Shows a project page open in the product |
| Screen treatment | Green Screen Replacement: insert screenshot A, project page |
| Transition | Cut to a full-frame recording of the same page |

### Scene 4

| Field | Description |
|---|---|
| Scene number | 4 |
| Duration | 6s edit / no generation |
| Dialogue | (VO) "They click the actual button, type the note, and it sticks right there on the page." |
| Visual | Real recording: a visitor clicks a button on a web page, types a comment, and the pin stays |
| Creator action | Off camera |
| Camera | Screen recording, cropped to the active region, slow push to the pin |
| Expression | Off camera |
| On-screen text | None, keep the UI clear |
| Product interaction | Leaving a pinned comment |
| Screen treatment | Actual Screen Recording: recording B, commenting |
| Transition | Cut back to creator when the pin lands |

### Scene 5

| Field | Description |
|---|---|
| Scene number | 5 |
| Duration | 3s edit / 4s generate |
| Dialogue | "But the part that fixes the chaos? Watch." |
| Visual | Creator alone, tighter than Scene 3, points down to the lower third where a card pops in |
| Creator action | Points downward on 'Watch' |
| Camera | Close-up, locked |
| Expression | Eyebrows up, brief pause |
| On-screen text | None |
| Product interaction | A comment card appears beside her |
| Screen treatment | Post-Production UI Overlay: comment card cropped from recording C |
| Transition | The card expands into the next scene |

### Scene 6

| Field | Description |
|---|---|
| Scene number | 6 |
| Duration | 5s edit / 5s generate |
| Dialogue | (VO) "Every comment turns into a task, so nothing gets lost in the chat." |
| Visual | Recording of comments appearing as a task list, creator in a corner nodding at it |
| Creator action | Watches something below the lens, nods once |
| Camera | Recording full frame, creator in the top-left corner |
| Expression | Quietly satisfied |
| On-screen text | "comment → task" |
| Product interaction | Comments listed as tasks |
| Screen treatment | Picture-in-Picture Demonstration: recording C, task list |
| Transition | Corner shot grows to full frame |

### Scene 7

| Field | Description |
|---|---|
| Scene number | 7 |
| Duration | 4s edit / 5s generate |
| Dialogue | "It's called Pinloop. Send your next client the link, not your phone number." |
| Visual | Creator to camera, relaxed |
| Creator action | Shrugs on the last phrase |
| Camera | Chest-up, slight handheld sway |
| Expression | Half smile |
| On-screen text | Pinloop |
| Product interaction | None |
| Screen treatment | No Screen Content Required |
| Transition | Hold 1 second, end |

## Prompts

| Setting | Value |
|---|---|
| Model | Muse Video 2.0, `muse_video_2_0`, mode `generate` |
| Aspect ratio and resolution | 9:16, 720p |
| Character references | Approved hero portrait and three-quarter view on every clip; desk shot added for S3 |
| Voice | One 10–12s sample as audio reference if available; otherwise the description below, unchanged |

Generate S3 first. It is the hardest shot.

### Prompt S1

Generate 4s. Trim to 3s.

```text
Vertical 9:16 smartphone video, close-up from a phone propped at eye level, casual creator content, natural and unpolished, visible skin texture.

Woman in her late 20s, medium-brown skin, oval face, thick natural brows, small mole on left cheek, dark brown curly hair in a loose low bun with flyaways, thin silver hoop earrings, plain rust-orange crew-neck sweatshirt. Small home office corner, pale wall, wooden desk, white floor lamp behind her left shoulder, corkboard with blank paper. Soft daylight from a window at camera left.

She sits at the desk, face filling most of the frame.

ACTION: She leans slightly toward the lens, says the line, then gives one slow blink and holds still.

EXPRESSION: Flat and unimpressed, one eyebrow raised, lips pressed together at the end.

CAMERA: Close-up, eye level, phone propped on the desk, locked.

DIALOGUE: She says exactly: "Client feedback should not be a nine-part voice note." Deadpan.

AUDIO: Warm, slightly low female voice, relaxed pace, dry humour, conversational volume. Quiet room tone. No background music.

No electronic devices or screens in frame.

CONSTRAINTS: One continuous shot. One person only, natural hands, same outfit, hair and room throughout. Clean frame without captions or logos.
```

### Prompt S2

Generate 6s. Trim to 5s.

```text
Vertical 9:16 smartphone video, chest-up handheld shot, casual creator content, natural and unpolished, visible skin texture.

Woman in her late 20s, medium-brown skin, oval face, thick natural brows, small mole on left cheek, dark brown curly hair in a loose low bun with flyaways, thin silver hoop earrings, plain rust-orange crew-neck sweatshirt. Small home office corner, pale wall, wooden desk, white floor lamp behind her left shoulder, corkboard with blank paper. Soft daylight from a window at camera left.

Same desk, sitting back in her chair, holding a plain black phone to her ear with her right hand.

ACTION: She listens with a squint, repeats the message slowly, then lowers the phone and looks into the lens for the last sentence.

EXPRESSION: Squinting in concentration, then a tired half laugh.

CAMERA: Chest-up, eye level, slight handheld sway.

DIALOGUE: She says exactly: "Move the thing near the other thing. Which thing? There are forty things." The first sentence slow, as if quoting someone. The rest quicker, to the camera.

AUDIO: Warm, slightly low female voice, relaxed pace, dry humour, conversational volume. Quiet room tone. No background music.

SCREEN: The phone is held to her ear, its display facing away from the camera and never visible.

CONSTRAINTS: One continuous shot. One person only, natural hands, same outfit, hair and room throughout. Clean frame without captions or logos.
```

### Prompt S3

Generate 5s. Trim to 4s.

```text
Vertical 9:16 smartphone video, medium shot from a phone on a small tripod, casual creator content, natural and unpolished, visible skin texture.

Woman in her late 20s, medium-brown skin, oval face, thick natural brows, small mole on left cheek, dark brown curly hair in a loose low bun with flyaways, thin silver hoop earrings, plain rust-orange crew-neck sweatshirt. Small home office corner, pale wall, wooden desk, white floor lamp behind her left shoulder, corkboard with blank paper. Soft daylight from a window at camera left.

An open silver laptop sits on the desk directly facing the camera, filling the lower half of the frame. She sits just behind and to the right of it, both hands resting on the desk.

ACTION: She glances down at the laptop, then looks back into the lens as she speaks. Her hands stay on the desk.

EXPRESSION: Calm, a small knowing smile.

CAMERA: Medium shot, laptop height, completely locked.

DIALOGUE: She says exactly: "So watch what happens if they get this link instead." Light, inviting.

AUDIO: Warm, slightly low female voice, relaxed pace, dry humour, conversational volume. Quiet room tone. No background music.

SCREEN: The laptop display is a solid, flat, uniform chroma green (#00B140), edge to edge, evenly lit, matte and identical in every frame, like a sheet of plain green paper. The display shows no text, icons, buttons or logos, and is free of gradients, reflections and glare. Only the display area is green; the bezel, body, hands, clothing and room keep their natural colours. The full display and all four corners stay visible and unobstructed. The device keeps its real shape and proportions and stays nearly still.

CONSTRAINTS: One continuous shot. One person only, natural hands, same outfit, hair and room throughout. Clean frame without captions or logos.
```

### Prompt S4

No generation needed. Use recording B from the capture list.

### Prompt S5

Generate 4s. Trim to 3s.

```text
Vertical 9:16 smartphone video, close-up from a phone propped at eye level, casual creator content, natural and unpolished, visible skin texture.

Woman in her late 20s, medium-brown skin, oval face, thick natural brows, small mole on left cheek, dark brown curly hair in a loose low bun with flyaways, thin silver hoop earrings, plain rust-orange crew-neck sweatshirt. Small home office corner, pale wall, wooden desk, white floor lamp behind her left shoulder, corkboard with blank paper. Soft daylight from a window at camera left.

She sits at the desk in front of the pale wall, framed high, with clear empty space in the lower third.

ACTION: She pauses for a beat after the question, then points one finger straight down toward the bottom of the frame.

EXPRESSION: Eyebrows lifted, brief pause, slight smile.

CAMERA: Close-up, eye level, locked, extra space below her chin.

DIALOGUE: She says exactly: "But the part that fixes the chaos? Watch." Quieter, like sharing a tip.

AUDIO: Warm, slightly low female voice, relaxed pace, dry humour, conversational volume. Quiet room tone. No background music.

No electronic devices or screens in frame.

CONSTRAINTS: One continuous shot. One person only, natural hands, same outfit, hair and room throughout. Clean frame without captions or logos.
```

### Prompt S6

Generate 5s. The voiceover is recorded separately in the same voice.

```text
Vertical 9:16 smartphone video, chest-up shot from a propped phone, casual creator content, natural and unpolished, visible skin texture.

Woman in her late 20s, medium-brown skin, oval face, thick natural brows, small mole on left cheek, dark brown curly hair in a loose low bun with flyaways, thin silver hoop earrings, plain rust-orange crew-neck sweatshirt. Small home office corner, pale wall, wooden desk, white floor lamp behind her left shoulder, corkboard with blank paper. Soft daylight from a window at camera left.

She sits centred at the desk against the pale wall.

ACTION: She looks at something just below the lens, nods once, and settles back.

EXPRESSION: Quietly satisfied, relaxed mouth.

CAMERA: Chest-up, eye level, locked.

DIALOGUE: She does not speak.

AUDIO: Quiet room tone. No background music.

No electronic devices or screens in frame.

CONSTRAINTS: One continuous shot. One person only, natural hands, same outfit, hair and room throughout. Clean frame without captions or logos.
```

### Prompt S7

Generate 5s. Trim to 4s.

```text
Vertical 9:16 smartphone video, chest-up handheld selfie, casual creator content, natural and unpolished, visible skin texture.

Woman in her late 20s, medium-brown skin, oval face, thick natural brows, small mole on left cheek, dark brown curly hair in a loose low bun with flyaways, thin silver hoop earrings, plain rust-orange crew-neck sweatshirt. Small home office corner, pale wall, wooden desk, white floor lamp behind her left shoulder, corkboard with blank paper. Soft daylight from a window at camera left.

Same desk, leaning back in her chair.

ACTION: She speaks to the lens, gives a small shrug on the final words, and holds a half smile.

EXPRESSION: Relaxed half smile.

CAMERA: Chest-up, arm's length, slight natural sway.

DIALOGUE: She says exactly: "It's called Pinloop. Send your next client the link, not your phone number." Casual, no sales tone.

AUDIO: Warm, slightly low female voice, relaxed pace, dry humour, conversational volume. Quiet room tone. No background music.

No electronic devices or screens in frame.

CONSTRAINTS: One continuous shot. One person only, natural hands, same outfit, hair and room throughout. Clean frame without captions or logos.
```

## Edit plan

**Assets the user supplies**

| Asset | Capture |
|---|---|
| Screenshot A | Project page, browser at 125 percent, demo data, 16:10 |
| Recording B | On a demo site: click a button, type "make this one bigger", save. About 8s |
| Recording C | Task list filling as three comments arrive. About 7s |
| Voiceover | Scenes 4 and 6, same voice as the clips |

**Timeline**

| Time | Clip | Voice | Screen work | Caption emphasis | Sound | Visual interrupt |
|---|---|---|---|---|---|---|
| 0:00–0:03 | S1 | Client feedback… | None | nine-part | Room tone starts | Instant punch-in to 110% on "nine" |
| 0:03–0:08 | S2 | Move the thing… | None | forty things | Voice-note beep | Cut at "Which thing?" |
| 0:08–0:12 | S3 | So watch… | Screenshot A into laptop | this link | Music enters low | New angle |
| 0:12–0:18 | Recording B | They click… | Full frame, crop to button | None over UI | Click on real click | Push to the pin |
| 0:18–0:21 | S5 | But the part… | Card overlay | Watch | Pop on card | Card appears |
| 0:21–0:26 | Recording C + S6 | Every comment… | Creator top left | task | Soft tick per task | Tasks appear |
| 0:26–0:30 | S7 | It's called… | None | Pinloop | Music lifts slightly | Return to full frame |

**Screen replacement, Scene 3 (CapCut):** screenshot A on the main track, S3 above it, chroma key on the display, scale and rotate the screenshot to overlap the edges slightly, lower its contrast a little, check the first and last frame. The shot is locked and faces the camera, so no tracking. If the display looks angled, do this shot in Resolve with a corner pin.

**Publishing checklist**

- [ ] Click-to-comment, no account for the client, and comment-to-task are all true today
- [ ] Inserted screens match the supplied assets, demo data only
- [ ] AI-generated content label on
- [ ] Music cleared for ads
- [ ] Hook variant exported for testing with Scenes 2 to 7 unchanged

**Main risk:** the display in S3 may show invented interface. Fallback: attach a desk still with the display painted flat green as a reference, repair the take with `video_edit`, or cut S3 to a creator-only shot and let recording B carry the reveal.
