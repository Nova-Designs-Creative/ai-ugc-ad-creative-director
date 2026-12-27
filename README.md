# AI UGC Ad Creative Director

A Claude skill that plans creator-style UGC video ads for apps, SaaS, AI tools and other digital products. Give it a product link and it takes you from research to a plan you can generate, edit and post.

## What it makes

- Hooks, ad concepts and a recommended pick
- An AI creator persona, script and scene-by-scene breakdown
- Higgsfield prompts that keep the same creator in every clip (Muse Video 2.0 by default)
- Green-screen phone and laptop shots, so your real app goes on the screen instead of an AI-made copy
- Editing steps for CapCut or DaVinci Resolve

It has three ad modes: creator-style testimonial, problem-solution, and product feature showcase.

## Install

**Claude app:** open the Plugins page, choose **Add marketplace**, paste this repository's web address, then install **ai-ugc-ad-creative-director**.

**Claude Code:** run these two commands. Replace `OWNER` with the account name in this repository's address.

```
/plugin marketplace add OWNER/ai-ugc-ad-creative-director
/plugin install ai-ugc-ad-creative-director@ai-ugc-ad-tools
```

## Use

Ask Claude something like:

> Create a problem-solution UGC ad for https://example.com

You can also ask for one piece, such as "give me 10 hooks for my app".

## Good to know

- Planning works in Claude alone. To make the videos, use the prompts in your own Higgsfield account, which uses your credits. If Higgsfield is connected to Claude, the skill asks before it spends any.
- You supply the screen recordings of your product.
- AI creators are not real customers. The skill avoids made-up results and fake personal experience. Label AI-generated ads where the platform or law requires it.

This project is not affiliated with Anthropic, Higgsfield, TikTok, CapCut or Blackmagic Design.
