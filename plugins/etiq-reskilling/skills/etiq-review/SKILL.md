---
name: etiq-review
description: Etiq prompt coaching and answer verification, through the Etiq MCP server's request_review tool. Use when the user asks for an Etiq review, asks how good their prompt was or whether an answer can be trusted, or asks to turn Etiq reviews on for the conversation. Once they have turned reviews on, review each substantive answer in that conversation.
---

# Etiq review

Etiq coaches the user on how they prompt and checks the answers they get. A review sends
their prompt and your answer to Etiq, so review only when the user has asked for it.

## When to review

- **When the user asks**: for example "review that with Etiq", "how good was my prompt?" or
  "can I trust this answer?". Review the latest exchange.
- **When the user turns reviews on**: for example "turn on Etiq reviews" or "review every
  answer in this chat". Confirm in one line that each prompt and answer in this conversation
  will go to their Etiq account. Then review each substantive answer until they turn reviews
  off or the conversation ends. Don't ask again each time.
- **Otherwise, don't review.** A new conversation starts with reviews off.
- **Skip even when reviews are on**: greetings, your own clarifying questions, turns that only
  ran tools, and replies about an Etiq review itself.

## How to call `request_review`

- `prompt`: the user's latest message, **verbatim**. Don't summarise it, fix it, or add
  context. The coaching is about what they actually typed.
- `answer`: your full reply, verbatim, including any code blocks.
- `history`: only the earlier exchanges the latest prompt can't be understood without, such
  as the answer that "shorten that" refers to. Oldest first, at most 5. Omit it when the
  prompt stands on its own, and whenever you send `previous_review_id`.
- `previous_review_id`: the `review_id` of your last review in this conversation. Every
  review result repeats it. Omit it on the conversation's first review. Without it, the
  user's Etiq Work Mode gets a new copy of the conversation for every review.
- `references`: sources you cited, as cited. `links`: URLs in your answer, verbatim.
  These add minutes to verification, so send them only when they exist.

## Showing the results

- If an Etiq panel appears, it updates itself. Say a review is running, then stop.
- If the result arrives as a background task, wait for it. Don't call `get_review`.
- Otherwise, call `get_review` after `poll_after_seconds`. Share the **coaching** as soon
  as it lands. Verification can follow later. If it's still pending, say so and carry on.
  Don't loop.
- Pass the review's findings on faithfully. Don't argue with a failed check. If it found
  a real problem in your answer, offer to fix it.
