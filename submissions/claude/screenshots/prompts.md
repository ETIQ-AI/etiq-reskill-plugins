# Screenshots for the Claude connector listing

Uploaded at [claude.ai/directory/manage](https://claude.ai/directory/manage) under the
**MCP connector** submission. The plugin bundle submission takes no screenshots.

Each file is cropped to the response, with the prompt that produced it typed into the
portal's own per-screenshot field. Those prompts are below, ready to paste.

## 1-coaching-weak-prompt.png — 1537x755

> Write three subject lines for an email announcing our new returns policy.

Coaching scores the prompt 33/100 and names the two things missing: what actually changed
in the policy, and a character limit. All three checks pass, so the panel reads as coaching.

## 2-verification-sources.png — 1538x810

> What does the UK's ICO say about using AI with personal data? Answer in about 120 words and cite your sources with their titles and URLs.

Verification fetched the cited ico.org.uk pages and found statements they do not support.
The strongest shot in the set: it shows the answer being checked against real sources
rather than scored in the abstract.

## 3-reviews-on-conversation.png — 1536x822

> Summarise the main causes of the 2008 financial crisis in five bullet points.

The panel appears although this message asks for no review, because reviews were turned on
earlier in the conversation. Captured after sending `Turn on Etiq reviews for this chat.`
as the first turn.

## 4-coaching-strong-prompt.png — 1522x816

> You are an email marketer for a UK clothing retailer. Write three subject lines, each under 50 characters, in a warm plain-English tone with no exclamation marks, for an email telling existing customers our returns window is increasing from 14 to 30 days. Return them as a numbered list.

The same task as shot 1, prompted properly: 97/100 against 33/100. Pair them and the score
visibly tracks prompt quality.

## What was edited

Cropped out of every shot: the connector pane's tab strip and its `Unverified` badge, the
composer and model footer, and the panel's scrollbar at the right edge.

In shot 4 only, the prompt could not be cropped away — it is long enough that every cut
hiding it also cut the verdict text. The area it occupied is painted over with the
conversation pane's own background colour, `rgb(25,25,25)`, so it reads as empty scroll
space rather than a redaction box.

Nothing inside the Etiq panel was altered in any shot, and no image was scaled: every
pixel of every review is as the product rendered it.
