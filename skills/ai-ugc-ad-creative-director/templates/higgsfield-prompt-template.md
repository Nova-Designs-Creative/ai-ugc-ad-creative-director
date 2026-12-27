# Higgsfield prompts

One block per generated clip. Use the heading `### Prompt S1`, or `### Prompt S1a` and `### Prompt S1b` when a scene is split. For scenes made only from a screen recording, write "No generation needed" instead of a prompt.

## Shared settings

| Setting | Value |
|---|---|
| Model | Muse Video 2.0, `muse_video_2_0`, mode `generate` {{or the model the user named}} |
| Aspect ratio | 9:16 |
| Resolution | 720p {{or as the model allows}} |
| Audio | {{native speech on / off}} |
| Character references | {{hero, three-quarter, desk}} |

### Prompt S{{1}}

Generate {{4}}s. References: {{which}}. Trim to {{3}}s.

```text
Vertical 9:16 smartphone video, {{shot type}}, casual creator content, natural and unpolished, visible skin texture.

{{CHARACTER LOCK, unchanged}}

{{Position and continuity from the previous scene.}}

ACTION: {{One or two physical beats in time order.}}

EXPRESSION: {{Small, specific facial and body cues.}}

CAMERA: {{Framing, height, movement.}}

DIALOGUE: {{She/He/They}} says exactly: "{{words from the scene card}}" {{Delivery.}}

AUDIO: {{"In the voice from the audio reference", or a voice description identical in every prompt.}} Quiet room tone. No background music.

{{SCREEN block from references/green-screen-and-ui-replacement.md when a device is in frame. Otherwise: "No electronic devices or screens in frame."}}

CONSTRAINTS: One continuous shot. One person only, natural hands, same outfit, hair and room throughout. Clean frame without captions or logos.
```

For a clip where the creator is silent, replace the DIALOGUE line with "{{She}} does not speak."

For clips without the creator's face, replace the character lock with "Hands only, no face in frame", and describe skin tone and sleeve to match.
