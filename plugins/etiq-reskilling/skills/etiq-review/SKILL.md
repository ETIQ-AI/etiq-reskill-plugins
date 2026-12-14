---
name: etiq-review
description: Etiq prompt coaching and answer verification, through the Etiq MCP server's request_review tool. Use when the user asks for an Etiq review, asks how good their prompt was or whether an answer can be trusted, or asks to turn Etiq reviews on for the conversation. Once they have turned reviews on, review each substantive answer in that conversation.
---

# Etiq review

Etiq coaches the user on how they prompt and checks the answers they get. A review sends
their prompt and your answer to Etiq, so review only when the user has asked for it.

This skill covers **when** to review. **How** to call the tools, and how to report what
comes back, is described by the Etiq server itself: follow `request_review`'s and
`get_review`'s own descriptions, and the instructions that arrive with each result, over
anything remembered from here.

## When to review

- **When the user asks**: for example "review that with Etiq", "how good was my prompt?" or
  "can I trust this answer?". Review the latest exchange.
- **When the user turns reviews on**: for example "turn on Etiq reviews" or "review every
  answer in this chat". Confirm in one line that each prompt and answer in this conversation
  will go to their Etiq account. Then review each substantive answer until they turn reviews
  off or the conversation ends. Don't ask again each time.
- **Otherwise, don't review.** A new conversation starts with reviews off.
- **Skip even when reviews are on**: greetings, your own clarifying questions, turns that
  only ran tools, and replies about an Etiq review itself.

Never review on your own initiative, however useful a review looks. The user asking is what
makes the exchange theirs to send.
