# Submitting and releasing a plugin

How a plugin in this repository reaches Claude's and ChatGPT's directories, and how a new
version follows. The examples are for `etiq-reskilling`. Each directory reviews two things,
the plugin and the MCP server behind it, so a listing needs both submitted.

Reviewer credentials go into each portal's own form, never into this repository. Both
directories reject a package that contains them.

## Before either submission

- The MCP server is live at `https://reskill.etiq.ai/mcp`, and its tools pass both scans:
  every tool has a `title` and explicit `readOnlyHint`, `destructiveHint` and
  `openWorldHint`.
- The privacy policy and terms the manifests link to cover this product. Both directories
  require the policy to say what is collected, why, who receives it, how long it is kept,
  and how a user deletes it.
- `python3 scripts/check.py` passes, and `claude plugin validate plugins/etiq-reskilling`
  passes.
- A reviewer test account exists. It has sample reviews and no MFA, email codes or magic
  links.

## Claude

Both submissions are made at [claude.ai/directory/manage](https://claude.ai/directory/manage).

### 1. The MCP server, as an "MCP connector"

| Field | Value |
|---|---|
| Server URL | `https://reskill.etiq.ai/mcp` (Streamable HTTP) |
| Authentication | OAuth 2.1 with PKCE. The server supports CIMD and Dynamic Client Registration, and Claude's callback `https://claude.ai/api/mcp/auth_callback` |
| Allowed link URIs | `https://reskill.etiq.ai`, the panel's "Review in detail" link |
| Documentation | `https://github.com/ETIQ-AI/etiq-reskill-plugins/tree/main/plugins/etiq-reskilling#readme` |
| Screenshots | 3–5 PNGs at least 1000px wide, of the Etiq review panel in a Claude response (the response only) |
| Example prompts | The three under "Usage" in the plugin's README |
| Test account | Give it to the reviewer when they ask by email |

### 2. The plugin, as a "Plugin bundle"

| Field | Value |
|---|---|
| Repository | `ETIQ-AI/etiq-reskill-plugins` |
| Plugin path | `plugins/etiq-reskilling` |
| Branch or tag | `main` |

Select **Validate** and fix anything marked Blocking. The listing details come from
`.claude-plugin/plugin.json` and the README. Answer the data-handling questions from the
privacy policy and the README's "What is sent, and where it goes". The plugin itself sends
data only to its declared connector.

The repository can be private while validating, but it must be public before the listing
goes live.

### Releasing a new version

Push to `main`. The directory scans each new commit (with the GitHub push webhook, at once),
and a version that passes is published by the plugin's publish setting. Raise `version`
first.

## ChatGPT

Submit at [platform.openai.com/plugins](https://platform.openai.com/plugins). This needs an
OpenAI organisation whose business identity is verified, and a member with Apps Management
Write.

1. Build the package: `scripts/build-chatgpt-zip.sh` creates
   `dist/etiq-reskilling-chatgpt-directory.zip`. It needs `zip`.
2. Upload it, and connect the MCP server under **With MCP**.
3. **Verify the domain.** The dashboard issues a token. Etiq's server team configures
   `https://reskill.etiq.ai/.well-known/openai-apps-challenge` to return it, and then
   **Verify Domain** passes.
4. Sign in through OAuth when the dashboard asks, with the test account.
5. Fix every setup and validation finding, and wait for the tool scan to finish.
6. Enter the annotation justifications below, and the test account's sign-in details,
   under **Review details**.
7. Set `review.demo_recording_url` in `plugin.json` to a video walkthrough reviewers can
   open, rebuild and re-upload. Then submit.

The five positive and three negative test cases, and the release notes, are in `plugin.json`
under `extensions["com.openai"]`.

### Annotation justifications

| Tool | readOnly | destructive | openWorld | Justification |
|---|---|---|---|---|
| `request_review` | false | false | true | Stores the user's prompt, the answer and the review in their own Etiq account, and starts the review. It only ever adds a new review, and never changes or deletes anything. Verification fetches the sources and links the answer cites, which can be anywhere on the public web |
| `get_review` | true | false | false | Reads one of the signed-in user's own reviews. It changes nothing and reaches nothing outside their Etiq account |
| `review_panel` | true | false | false | The same read as `get_review`, called only by the Etiq panel to draw a review. The model never calls it |

### Releasing a new version

A change to the package (manifests, skill, icons, test cases) needs a new ZIP uploaded and
reviewed. Raise `version` and set `publication.release_notes` first. Changes to the server's
tools need no upload: OpenAI scans the server daily, and holds a new or changed tool until it
is approved.

## Release checklist

- [ ] `version` raised in both `plugin.json` files
- [ ] `python3 scripts/check.py` and `claude plugin validate plugins/<plugin>` pass
- [ ] The skill still matches the server's tools and parameters
- [ ] The README's "What is sent" section is still true
- [ ] Pushed to `main` (Claude), and a new ZIP uploaded (ChatGPT) if the package changed
