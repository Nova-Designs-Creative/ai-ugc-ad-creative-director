# Quality control

Do this after the full plan exists and before delivering it. Look for faults as someone who did not write it. Fix what you find, then deliver the fixed version with a brief note of what changed. Do not hand over a list of weaknesses you could have repaired.

## Stop conditions

Any "no" must be fixed or listed as an open item:

- Every product claim traces to a confirmed fact
- No first-person experience claim without evidence basis A or B
- Every device scene has a named screen treatment, and every Green Screen Replacement prompt contains the full green-screen block
- No prompt asks a model to render interface text
- Character lock identical in every creator prompt
- Every scene at or under 3.3 words per second, and total within about 10 percent of target
- Dialogue in prompts matches the scene cards word for word
- AI label and disclosure in the publishing checklist

If code can run, `scripts/check_plan.py` covers the mechanical ones.

## Creative judgment

Run the retention review in `micro-hooks-and-retention.md`, then:

**Concept**
- Could a competitor run this by swapping the name? If so, sharpen it.
- Can you say who it is for in one line?

**Creator**
- Read the dialogue without the persona. Can you still tell who is talking?
- Does any line sound like a website?
- Would a real person do these movements in this room?

**Product**
- After one viewing, could a stranger say what the product does and why they would want it?
- Is the product on screen for long enough to understand?

**Production**
- Which clip is most likely to fail? Is there a simpler fallback?
- Do neighbouring clips change framing so cuts look intentional?
- Has the user been told exactly which assets to supply?

## Reporting

Keep it to three things: what you changed after review, the biggest remaining risk with its fallback, and which hook variants to test. Describe strengths as reasons to expect interest, never as predicted results.
