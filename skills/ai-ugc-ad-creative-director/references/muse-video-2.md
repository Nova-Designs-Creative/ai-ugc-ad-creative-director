# Muse Video 2.0 on Higgsfield (default video model)

Use Meta's Muse Video 2.0 for every generated clip unless the user names another model or a shot needs something it cannot do. Limits below come from the live Higgsfield catalog in December 2026; recheck through the tools or app when precision matters.

## What it does

| Item | Value |
|---|---|
| Higgsfield model ID | `muse_video_2_0` |
| Modes | `generate`, `video_edit`, `video_extend` |
| Length | 4 to 30 whole seconds; default 5 |
| Resolution | 720p only, about 24 fps |
| Aspect ratios | 9:16, 16:9, 4:3, 3:4, 1:1, 21:9. Always pass 9:16 |
| Image references | Up to 20 |
| Video references | Up to 5, each at least 4 seconds, 30 seconds in total |
| Audio references | Up to 5 |
| Saved elements | Supported, placed in the prompt |
| Speech, effects, ambience | Generated with the picture |
| **Not available** | Start or end frame, seed, separate negative-prompt field, 1080p output |

## What that changes in the plan

- **Length:** the minimum is 4 seconds, so a 2 or 3 second scene is generated at 4 and trimmed. Published prompting guides put the sweet spot near 10 seconds, so there is no reason to go long for UGC.
- **720p:** fine for faces in a phone feed. Edit in a 1080×1920 project so screen recordings, inserted UI and captions stay at full sharpness. Frame creators a little tighter instead of relying on heavy punch-ins. Upscale only the final picks, and only if they look soft.
- **No start frame:** reference images guide a shot; they do not fix its first frame. For exact starting pictures use a fallback model.

## Prompting

- Write one shot as a scene: who, where, what happens, camera, sound.
- **Dialogue** in double quotes, once, beside its speaker. For a silent shot write "She does not speak", because characters may talk uninvited.
- **State what is wanted.** Naming an unwanted thing can summon it. Keep exclusions to a few short ones: blank display, no captions, no music.
- **References need a job.** Say what each supplies: "the woman from the first reference image", "the same desk as the second". On Higgsfield, image references are reported to be written `<<<image_1>>>`, counted in attachment order, and saved elements `<<<element-id>>>`. Other hosts write `@Image1`. Confirm the current form in the tool description, and never tag a file that is not attached.
- **Character:** several angles of the same person work better than one photo.
- **Voice:** attach one clean 10 to 12 second sample to every speaking clip, then drop the voice adjectives and say "in the voice from the audio reference". Without a sample, use an identical voice description each time. Only use a voice the user has the right to use.
- **Single take:** add "one continuous shot, no cuts".
- **Held props:** name the object and restate it, or it may vanish.
- **Music** can appear even when told not to. If it does, separate the voice from the music or regenerate. Do not build the edit around it.

## Several shots in one generation

It can follow timed beats such as "0–4s: … Hard cut to 4–8s: …". Two short talking shots of the same creator in one clip of about 8 to 10 seconds can improve face and voice consistency. Still write a separate prompt per scene by default, and never put a green-screen shot in a multi-shot clip, because one bad beat costs the whole clip.

## Editing and extending

- `video_edit` changes one existing clip. Useful for a wrong prop, or for turning a display flat green when the performance is already good: "Change only the laptop display to solid, flat, uniform chroma green, edge to edge. Keep everything else identical." Recheck the face and the words afterwards.
- `video_extend` continues a clip and returns only the new part. Write only what happens next.

## When to use another model

| Need | Look for |
|---|---|
| Shot must open on an exact approved still | A model with a start-frame input |
| 1080p or 4K straight from the generator | A model listing that resolution |
| Lip-sync to a finished recording | A lip-sync model |
| Muse fails the same shot three times after redesign | The platform's default video model |

Mixing models can change the face and colour, so use the alternative for shots without the creator's face, or cover the join with a screen recording. Tell the user when you recommend switching.

Sources: Higgsfield model catalog; third-party guides that quote Meta's prompting advice (oakgen.ai/blog/muse-video-2-prompt-guide, atlascloud.ai/blog/tips/muse-video-2-prompt-guide), read December 2026.
