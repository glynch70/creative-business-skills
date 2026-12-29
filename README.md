# Creative Business Skills

Two free AI skills for people who make content or teach small teams how to use AI. Try both with the same fictional bike shop, from filming a handlebar makeover to replying to a booking enquiry.

| If you have… | Try | What you get |
| --- | --- | --- |
| Four clips and one afternoon to edit | [Content From One](skills/content-from-one/SKILL.md) | A timed Reel, a process post and a customer question, all grounded in the same shoot |
| A customer enquiry to use in a workshop | [AI Demo Builder](skills/ai-demo-builder/SKILL.md) | An offline exercise with rough notes, a reusable prompt, two possible replies and an answer to reveal |

## Try the examples without installing anything

[Download the ZIP](https://github.com/glynch70/creative-business-skills/archive/refs/heads/main.zip) and extract it.

- **Content From One** — read the [worked example](examples/one-shoot.md). Four shots make a 15-second edit. Compare how each post uses the material differently. The example includes notes and timings, without video files.
- **AI Demo Builder** — open `skills/ai-demo-builder/assets/workshop.html` in your browser from the extracted folder. Switch between Booking and Collection, pick a reply in your head and reveal the answer. Everything in this example is prewritten. It runs offline without an account or API key.

## Add one or both skills to Codex

Copy the folder you want from `skills/` into your project's `.agents/skills/` directory. Keep the whole folder, including its helper files. For example, the first skill's instructions should end up at `.agents/skills/content-from-one/SKILL.md`. If the skill does not appear, restart Codex.

Try these prompts with your own redacted material or use the fictional examples.

### Content From One

> Use $content-from-one. I have four shots of a bike. A is a 6-second wide shot with black tape, B is 8 seconds of removing it, C is 9 seconds of wrapping orange tape and D is 4 seconds of the finished bars. Plan a 15-second Reel, a LinkedIn post about the process and a Facebook question. I only have shot notes. Use suggested cuts and keep all three as drafts.

### AI Demo Builder

> Use $ai-demo-builder to make a standalone HTML exercise for a joinery team. Use two fictional enquiries, one about an unconfirmed fitting date and one about a missing measurement. Let the learner compare replies before revealing the answer. Keep the page offline.

Only the local examples and timing checker run without an AI service. Whatever you submit in a chat goes to your chat provider. Remove identifying or confidential details first.

## Check a cut list

With Python 3.9 or later, run these from the repository root. No extra packages are needed.

```sh
python3 skills/content-from-one/scripts/check_edit.py examples/cuts.csv --target 15
python3 -m unittest discover -s tests -v
```

The [CSV](examples/cuts.csv) gives each clip's ID, available duration, start and exclusive end in decimal seconds. The checker totals hard cuts, flags repeated footage and catches impossible cuts. It cannot inspect a video or account for speed changes and transitions. Exit codes are 0 for on target, 1 for a timing mismatch and 2 for invalid input.

## Help improve the skills

Try the [review exercises](REVIEW.md). [Report an issue](https://github.com/glynch70/creative-business-skills/issues/new) with a fictional input, the expected result and the actual result. Please keep client information out of issues and pull requests.

Created by [Garry Lynch](https://github.com/glynch70) · [MIT licence](LICENSE) · Also available [Before You Quote](https://github.com/glynch70/before-you-quote)
