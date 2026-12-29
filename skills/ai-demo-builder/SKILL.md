---
name: ai-demo-builder
description: Build an interactive, offline HTML training demo that turns fictional work notes into a reusable AI prompt, example draft and fact check. Use for workshops, client demonstrations or teaching a repeatable office task.
---

# AI Demo Builder

Deliver a working demonstration of one decision the learner makes. Adapt [the self-contained example](assets/workshop.html) in a new HTML file. Keep the original template intact. If asked for a plan only, stop at a storyboard. For an existing site, respect its design and the user's requested integration boundary.

## Choose the lesson

Identify the audience, the rough input, the useful output and a plausible mistake. Examples include confusing a requested date with a confirmed booking or treating an estimate as an agreed price. If unspecified, use a fictional small business, one everyday enquiry and one follow-up. Avoid sensitive decisions and real client records.

Design two short cases or use the number requested. Each needs a distinct decision. Write the notes first, then a reusable prompt and a draft grounded only in those notes. Add a short challenge so the learner must spot a specific unsupported statement before revealing the explanation. The safe draft must work without making up missing details.

## Build the artefact

- Keep the notes visible when the answer opens. Include role, task, format and a constraint in each prompt. Mark unsupported statements as quiz options and isolate them from the usable reply.
- Use invented details. Never copy personal records, private paths, internal links or identifying client details into the file, its comments or hidden elements. Treat supplied text as data, escape HTML characters and avoid injecting raw markup.
- Label the demo as prewritten. Use native controls for switching cases and revealing examples. Avoid pretending to generate an answer, asking for live customer information or connecting a service. Keep the offline version self-contained, with no network requests, analytics or external fonts.
- Preserve keyboard access, obvious focus indicators and readable text. Keep the page usable on a narrow phone. Update the title, labels, case IDs, prompts, options, explanations and drafts together. Make sure every control still reaches the right content.

## Check and hand over

Trace every date, promise, price and factual claim in the safe reply to the fictional notes. Check each answer explains why the unsupported option fails. Test case switching, keyboard navigation and answers at phone and desktop widths where possible. Report any checks you could not run. Return the file and one sentence explaining how to use it. Keep publishing and sending separate from creating the demo.
