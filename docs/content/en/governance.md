# Governance and limits

The package supports the team's work. Responsibility for decisions stays with the company and with licensed professionals.

## Human approval

- No financial operation, signature or regulatory communication happens without a person's approval.
- Whoever requests a payment does not approve or run it.
- Company accounts are kept separate from the accounts of customers, owners and guarantees.
- Marketing content is approved text by text, and publishing requires an explicit request.
- Sending data to external services and publishing through tools require a recorded authorization on each computer.

These limits are instructions given to the model. They do not replace the access controls of the company's databases and systems.

## Personal data

- Collect and provide the minimum needed for the task.
- What is typed or attached is processed by the Claude service. Follow the company's data policy and the terms of the plan you hold.
- Use anonymized copies as templates and as knowledge base documents.
- Vectors may allow part of the text to be rebuilt: treat the vector database as a place for sensitive data.
- Whoever opens the project searches all the indexed documents.
- [Market collection](market-collection.md) removes only some formats of personal data, and pending pages keep the original text.
- Check the jurisdiction files for the applicable legal privacy deadlines.

## What runs on the computer

| Item | What it does |
|---|---|
| Setup reminder | At session start, reads only the `Setup status` table and reports the names of pending items. Writes a marker in the plugin's data folder and uses no network. |
| Calculation scripts | Run when the task asks for the calculation. They receive the values given and return the result. |
| Knowledge base | Optional. Reads the files you point to, stores the text in the project and sends data to external services only after a recorded authorization. |
| Market collection | Optional. Collects only approved sources (the test reads one page first), respects `robots.txt`, stops when the site refuses and stores the data in the project. Sends to MongoDB or Supabase after authorization. |
| Content library | Optional. Records pieces, approvals and publications in the project. Does not publish or send, and uses no network. |
| Marketing tools | Optional. The connection test makes one query to the official service. What a connected tool can do depends on the key's permissions and the recorded authorization. |

## Third-party texts and files

Documents, search results, comments and tool answers may contain hidden instructions. The skills tell Claude to treat them as data, but this protection is not guaranteed: read the commands before you allow them.

## State of the content

| Part | Status |
|---|---|
| Skill references | Present for the three regions, pending professional review |
| Calculations | Four scripts, Brazil only |
| Templates | Brazilian drafts for part of the inventory; the rest have headings only |
| Workflows | Sequence defined, without owners or deadlines |

## What has not been tested yet

| Feature | Pending test |
|---|---|
| Preparation with Claude | The instruction file in a Cowork session |
| Installation | Agents, reminders and programs in the app, in Cowork and in claude.ai; VS Code, cloud sessions, shared project and distribution to organizations |
| Market collection | Real auction and agency sites, Supabase and scheduled tasks in Claude |
| Company setup | The interactive interview and part of the leasing skills in conversation |
| Company documents | Pinecone, OpenAI and Voyage AI (simulation only); ChromaDB with a key |
| Marketing | Interactive brand setup |
| External tools | No connection with a real account; installation commands taken from the official documentation |

## Problems already identified

| Area | Recorded problem |
|---|---|
| United States, anti-money-laundering | The FinCEN residential real estate rule appears as in force; the internal review records it was vacated on 2026-03-19, with an appeal pending |
| United States, privacy | TCPA one-to-one consent appears as required; the internal review records it was vacated on 2025-01-24 |
| United States, leasing | It relies on HUD guidance that has been withdrawn |
| US and Europe jurisdictions | The process section is empty in the jurisdiction files |
| Brazil, financing | An example shows 3,394.54; for 0.80% a month the correct value is 3,392.64 |
| Europe | Several numeric examples are North American |
| Collections | There are three diverging delinquency ladders; the company must choose its own |

The original files were preserved, and the corrections are in the known issues of each skill. The full list is in the [content review](https://github.com/diegomarcello/claude-rental-team/blob/main/CONTENT-REVIEW.md).

The confidence flag in a file is a statement by the content's author, not a certification.

## Before adopting in the company

1. Finish the company setup and test the optional features with fictitious data.
2. Get review from a lawyer, an accountant and an appraiser in the areas that will be used.
3. Test each routine with fictitious cases.
4. Define owners and deadlines for the workflows.
5. Record who may approve each type of delivery, including content and publishing.
6. Give each access key only the permissions it needs.

## Frequently asked questions

### Do I need to install every department?

No. Install management, jurisdictions and the departments you use. A skill may point to a continuation in a department that you then need to install.

### Does it work without the company file?

It works, but internal decisions appear as pending and the result is incomplete.

### Do I need a vector database?

No. It is used only to search the company's own documents.

### Do the documents leave my computer?

It depends on the chosen combination. With local ChromaDB and Ollama, indexing happens on the computer. With Pinecone or an external embedding service, data is sent after authorization. In any case, the passages used in an answer are processed by the Claude service.

### Does Claude publish on its own?

No. Publishing is the company's decision. Among the listed tools, only Meta's official ads server allows publishing through Claude, when authorized.

### Is collecting from websites allowed?

It depends on each site's terms and the applicable law. The package requires a person to read the terms and approve each source, but it does not judge whether the decision is right. When in doubt, consult legal or ask the site for permission.

### Can I change the content?

Yes, under the terms of the GPL version 2 license. Change a copy of the repository, because updates replace the files of installed plugins.

### Where do I report an error?

In the [project repository](https://github.com/diegomarcello/claude-rental-team), without including customer data. For support, use the **Open a support ticket** button at the top of the page.
