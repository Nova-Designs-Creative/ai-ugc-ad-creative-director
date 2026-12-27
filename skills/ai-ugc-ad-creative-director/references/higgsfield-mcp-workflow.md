# Working with Higgsfield through MCP

Read only when Higgsfield tools are connected. Tools, models and prices change, so what the live tools report wins over this file. A connection does not mean every Higgsfield feature is available: check the tool list, and say plainly when something must be done in the app.

## Before generating

All of these must be true:

- The user approved the concept, script and character.
- Each prompt is complete: character lock, screen block where needed, dialogue, settings.
- References are uploaded or saved, and their IDs are known.
- The chosen model supports the needed duration, 9:16, native speech and reference images.
- The total cost has been quoted and the user has said yes.

A yes covers what was quoted. Ask again before extra takes, upscales, character training or other models. Free or unlimited allowances are also the user's to spend, so ask before using them.

## Sequence

1. **Choose the model.** Use Muse Video 2.0 (`muse_video_2_0`) unless the user names another, and read its current entry in the model catalog to confirm it is available and its limits. If it is not, use the server's default and tell the user. Do not leave the model on automatic, which picks a different one.
2. **Set up the character.** Generate the hero portrait as an image, get approval, derive the other views from it. Save it as a reusable element if the chosen video model supports elements.
3. **Upload other media** with the upload tools. Generation tools take media IDs, not web addresses.
4. **Estimate** the full set of clips with the cost tool.
5. **Test** the hardest clip, usually the green-screen device shot. Show it and check it against the acceptance list in `green-screen-and-ui-replacement.md`.
6. **Generate** the remaining clips with identical model settings. Pass 9:16 explicitly; some tools default to landscape.
7. **Review** each clip: face, voice, exact words, hands, green display, continuity.
8. **Redo** only failed clips, changing one thing at a time. If a request times out, check its status before resubmitting, so it is not charged twice.
9. **Unify the voice** if it varies.
10. **Hand over** clips named by scene, with the edit plan. Do not post or publish anything unless asked.

## Useful capabilities, if present

| Need | Look for |
|---|---|
| Model limits | Model catalog or explore tool |
| Cost | Video and image cost estimators, balance |
| Same face | Saved elements or characters, reference images |
| Same voice | Audio references, voice change |
| Lip-sync to recorded audio | A lip-sync model in the catalog |
| Continue a shot | Video extension, or last frame as start frame |
| Study a reference ad | Video analysis. It takes an uploaded file or a YouTube link, so a TikTok link has to be saved and uploaded by the user |
| Trending music evidence | TikTok music listing |

A virality or performance predictor, if offered, gives a model's estimate. Report it as that, never as evidence that an ad will perform.

## Snapshot, December 2026

Read from the live catalog. Treat as a starting point and recheck.

- This skill defaults to Muse Video 2.0; its limits are in `muse-video-2.md`. A 5-second 9:16 clip was quoted at 5 credits. Always get a fresh quote.
- The server's own default was Seedance 2.6, the first fallback when a shot needs a start frame or 1080p: 4 to 30 seconds in whole seconds, 720p, 1080p or 4K, 9:16, native audio on by default, with image, video and audio references. References and start or end frames require its `omni_reference` mode.
- Saved elements were placed in the prompt as `<<<element-id>>>` for that model. Others, such as Kling 4.0, took them as a separate parameter.
- Trained Soul characters worked only with Soul image models. For video, use a Soul still as a reference image or save an element.
- Seedance 2.5 offered 480p drafts that could be finalized within seven days, useful for cheap tests.
- Marketing Studio offered one-step UGC ads of 12 to 15 seconds. Avoid it when the ad must show real UI, because it does not follow the per-scene green-screen plan.
