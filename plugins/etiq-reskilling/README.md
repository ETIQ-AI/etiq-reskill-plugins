# Etiq Reskilling

Etiq coaches you on how you prompt and checks the answers you get, so you build real AI
skills while you work. This plugin connects Claude or ChatGPT to your Etiq Reskilling account.
It holds the Etiq MCP server and the `etiq-review` skill.

## What it does

When you ask, Etiq reviews the latest exchange in your conversation. A review has two parts:

- **Coaching** scores your prompt and suggests how to ask better. It's usually ready in
  about 10 seconds.
- **Verification** checks the answer. Does it address what you asked? Is it supported by
  the sources it cites? Does it raise privacy or other risks? It can take several minutes.

In Claude and ChatGPT the results appear in a panel beside the answer as they finish. Every
reviewed conversation is also kept in [Etiq Work Mode](https://reskill.etiq.ai/work/), where it
counts towards your progress.

## Setup

You need an Etiq Reskilling account. Sign up at [reskill.etiq.ai](https://reskill.etiq.ai).

1. Install the plugin from your assistant's directory. Or add the connector by hand, with the
   URL `https://reskill.etiq.ai/mcp`. In Claude Code, install it from Etiq's marketplace:

   ```sh
   /plugin install etiq-reskilling --marketplace ETIQ-AI/etiq-reskill-plugins
   ```

2. The first time Etiq is used, your assistant asks you to sign in with your Etiq account
   and to approve access. You can disconnect at any time in the assistant's connector
   settings.

## Usage

Reviews are off at the start of every conversation. Turn them on in either of two ways:

- **Review one answer**: "Review that with Etiq", "How good was my prompt?", "Can I trust this
  answer?"
- **Review the whole conversation**: "Turn on Etiq reviews for this chat". The assistant then
  reviews each substantive answer until you turn reviews off or the conversation ends.

Example prompts:

- "Write three subject lines for our returns-policy email, then review my prompt with Etiq."
- "Turn on Etiq reviews. Summarise the main causes of the 2008 financial crisis."
- "What does the ICO say about AI and personal data? Cite sources and check it with Etiq."

## Tools

| Tool | What it does | Changes data |
|---|---|---|
| `request_review` | Starts a review of a prompt and its answer. Returns a review id at once | Yes: stores the review in your Work Mode |
| `get_review` | Fetches a review's coaching and verification as each part finishes | No |
| `review_panel` | Used only by the Etiq panel, to draw the results. Your assistant never calls it | No |

## What is sent, and where it goes

This plugin sends data only to Etiq's server, `https://reskill.etiq.ai`, and only when a
review runs. It runs no code on your machine and reads nothing from it.

Each review sends:

- the prompt you are being reviewed on, verbatim
- the assistant's answer to it, verbatim
- up to 5 earlier exchanges, only when the prompt can't be understood without them (for
  example "shorten that")
- any sources the answer cites, and any links in it

Nothing else from the conversation is sent, and the plugin never reads your assistant's
memory, files or chat history.

On Etiq's side:

- The review is stored in your Etiq account. Other learners can't see it. Etiq staff can
  read it, but can't change it.
- Your prompt and answer are sent to Etiq's AI model provider to produce the coaching and
  verification.
- Cited sources and links are fetched from the web, so the answer can be checked against
  them.
- Etiq records which tool was called and from which assistant, to measure usage. It never
  records the text of a prompt or answer.

See Etiq's [privacy policy](https://www.etiq.ai/privacy-policy) for how this data is
handled and kept, and how to ask for it to be deleted.

## Troubleshooting

- **The assistant doesn't review**: reviews are off until you ask. Say "Turn on Etiq reviews".
- **Sign-in fails, or the tools disappear**: disconnect Etiq in your assistant's connector
  settings and connect again.
- **Verification is still pending after several minutes**: answers that cite many sources take
  longer. Ask "What did the Etiq review find?" later, or open the conversation in Work Mode.

## Licence

The plugin is free to install and use under the [Etiq Reskilling Plugin Licence](LICENSE).
Your Etiq account and the service itself are covered by Etiq's
[terms](https://www.etiq.ai/terms-conditions).

## Support

Contact [Etiq](https://www.etiq.ai/contact) or email info@etiq.ai.
