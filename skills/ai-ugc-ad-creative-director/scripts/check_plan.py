#!/usr/bin/env python3
"""Mechanical checks for a finished UGC ad plan (Markdown).

Usage: python check_plan.py plan.md

Reads the headings and tables defined in templates/scene-breakdown-template.md
and templates/higgsfield-prompt-template.md. Standard library only.
Exit code: 0 = no errors, 1 = errors found, 2 = plan could not be read.
"""
import re
import sys

MAX_WPS = 3.3  # above this, generated speech tends to rush or drop words
FIELDS = ["Scene number", "Duration", "Dialogue", "Visual", "Creator action",
          "Camera", "Expression", "On-screen text", "Product interaction",
          "Screen treatment", "Transition"]
TREATMENTS = ["Green Screen Replacement", "Actual Screen Recording",
              "Post-Production UI Overlay", "Picture-in-Picture Demonstration",
              "Clean Blank Display", "No Screen Content Required"]
# Parts of the green-screen block that must survive into the prompt.
GREEN_PARTS = {
    "solid chroma green or blue display": r"solid, flat, uniform chroma (green|blue)",
    "no text or interface on the display": r"display shows no text",
    "only the display is coloured": r"only the display area is (green|blue)",
    "display unobstructed": r"unobstructed",
}
COPY_WORDS = ["revolutionary", "game-changer", "game changer", "seamless", "unlock",
              "elevate", "supercharge", "streamline", "effortless", "leverage",
              "cutting-edge", "next level", "say goodbye to", "look no further"]
DEVICE = re.compile(r"\b(laptop|phone|tablet|monitor|computer|ipad|macbook)\b", re.I)


def norm(text):
    text = text.replace("\u2019", "'").replace("\u2018", "'")
    text = text.replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", text).strip()


def words(text):
    return re.findall(r"[A-Za-z0-9\u00c0-\u024f]+(?:['-][A-Za-z0-9\u00c0-\u024f]+)*", norm(text))


def section(text, start):
    """Text from start up to the next heading of level 1-3 outside code fences."""
    out, fenced = [], False
    for line in text[start:].splitlines():
        if line.startswith("```"):
            fenced = not fenced
        elif not fenced and re.match(r"#{1,3} ", line):
            break
        out.append(line)
    return "\n".join(out)


def fence(text):
    m = re.search(r"```[a-z]*\n(.*?)```", text, re.S)
    return m.group(1).strip() if m else ""


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError) as e:
        print(f"Could not read plan: {e}")
        return 2

    errors, warnings = [], []
    scenes, prompts = {}, {}

    for m in re.finditer(r"^### Scene (\d+)[^\n]*\n", text, re.M):
        rows = {}
        for line in section(text, m.end()).splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if line.strip().startswith("|") and len(cells) >= 2:
                rows[cells[0].lower()] = " | ".join(cells[1:])
        if int(m.group(1)) in scenes:
            errors.append(f"Scene {m.group(1)} appears twice")
        scenes[int(m.group(1))] = rows
    for m in re.finditer(r"^### Prompt S(\d+)([a-z]?)[^\n]*\n", text, re.M):
        body = section(text, m.end())
        prompts.setdefault(int(m.group(1)), []).append((m.group(1) + m.group(2), fence(body), body))

    if not scenes:
        print('No scenes found. Scene headings must look like "### Scene 1".')
        return 2

    for ph in sorted(set(re.findall(r"\{\{.*?\}\}", text))):
        errors.append(f"Unfilled placeholder: {ph}")

    lock_at = re.search(r"^#{2,3} Character lock[^\n]*\n", text, re.M | re.I)
    lock = norm(fence(section(text, lock_at.end()))) if lock_at else ""
    if not lock:
        errors.append("No character lock found (heading plus a text block)")

    total = 0.0
    for n, rows in sorted(scenes.items()):
        tag = f"Scene {n}"
        for field in FIELDS:
            if not rows.get(field.lower()):
                errors.append(f"{tag}: missing field '{field}'")

        dur = re.search(r"([\d.]+)\s*s", rows.get("duration", ""))
        secs = float(dur.group(1)) if dur else 0
        if not secs:
            errors.append(f"{tag}: no readable duration, expected e.g. '3s edit / 4s generate'")
        total += secs

        spoken = rows.get("dialogue", "")
        is_vo = spoken.upper().startswith("(VO)")
        spoken = re.sub(r"^\(VO\)\s*", "", spoken, flags=re.I)
        said = [] if spoken.lower().strip(". ") == "none" else words(spoken)
        if secs and len(said) / secs > MAX_WPS:
            errors.append(f"{tag}: {len(said)} words in {secs:g}s is "
                          f"{len(said) / secs:.1f} words/s (limit {MAX_WPS})")

        treatment = rows.get("screen treatment", "").lower()
        if treatment and not any(t.lower() in treatment for t in TREATMENTS):
            errors.append(f"{tag}: screen treatment is not one of the six named options")
        green = "green screen replacement" in treatment
        look = f"{rows.get('visual', '')} {rows.get('creator action', '')}"
        if "no screen content required" in treatment and DEVICE.search(look):
            warnings.append(f"{tag}: a device is mentioned but no screen treatment is set")

        found = prompts.get(n, [])
        if not found:
            errors.append(f"{tag}: no '### Prompt S{n}' section (write 'No generation needed' if so)")
        real = [(i, p) for i, p, body in found if p]
        for i, p, body in found:
            if not p and "no generation needed" not in body.lower():
                errors.append(f"Prompt S{i}: empty prompt")
        if green and found and not real:
            errors.append(f"{tag}: green-screen scene has no generation prompt")
        for i, p in real:
            flat = norm(p)
            if green:
                for label, pattern in GREEN_PARTS.items():
                    if not re.search(pattern, flat, re.I):
                        errors.append(f"Prompt S{i}: green-screen block incomplete, missing: {label}")
            if lock and lock not in flat and "no face in frame" not in flat.lower():
                errors.append(f"Prompt S{i}: character lock missing or reworded")
            if "9:16" not in flat:
                warnings.append(f"Prompt S{i}: 9:16 not stated")
            if "no background music" not in flat.lower():
                warnings.append(f"Prompt S{i}: 'No background music' not stated")
        if real and said and not is_vo:
            quoted = " ".join(q for _, p in real for q in re.findall(r'says exactly: "([^"]+)"', norm(p)))
            if [w.lower() for w in words(quoted)] != [w.lower() for w in said]:
                errors.append(f"{tag}: dialogue in the prompt does not match the scene card")

        for w in COPY_WORDS:
            if re.search(rf"\b{re.escape(w)}", spoken, re.I):
                warnings.append(f"{tag}: '{w}' sounds like marketing copy")

    for n in sorted(set(prompts) - set(scenes)):
        errors.append(f"Prompt S{n} has no matching scene")

    target = re.search(r"Target duration:\**\s*([\d.]+)\s*s", text, re.I)
    if not target:
        warnings.append("No 'Target duration: 30s' line, total length not checked")
    elif abs(total - float(target.group(1))) > float(target.group(1)) * 0.1:
        errors.append(f"Scenes total {total:g}s but the target is {target.group(1)}s")

    for e in errors:
        print("ERROR  ", e)
    for w in warnings:
        print("WARNING", w)
    clips = sum(1 for v in prompts.values() for _, p, _ in v if p)
    print(f"{len(scenes)} scenes, {total:g}s, {clips} generated clips, "
          f"{len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
