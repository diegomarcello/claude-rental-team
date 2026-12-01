# External tools

The company can connect to marketing the platforms it already uses, such as Meta and Google. For each one, it decides what Claude is allowed to do.

> **The decision is the company's.** The default is read-only. Publishing, sending messages or activating ads requires a recorded authorization, approved text and an explicit request at that moment.

## Set up

```
/rt-marketing:tools-setup
```

The same step is offered in the [company setup](getting-started.md). Claude asks, one tool at a time, which to connect, the permission level and who is deciding.

## Tools

| Tool | Connection | Possible levels | Publishes through Claude? |
|---|---|---|---|
| Meta Ads | Official MCP server or key | Read, draft, publish | Yes, through the official server, if authorized |
| WhatsApp Business Platform, Cloud API (Meta) | API key | Read, publish | No: a person sends |
| Facebook Page and Instagram | API key | Read, publish | No: a person publishes |
| Google Business Profile | API key, after Google approval | Read, publish | No: a person publishes |
| Google Ads | Official MCP server | Read, draft | No |
| Google Analytics 4 | Official MCP server or key | Read | No |
| Google Search Console | API key | Read | No |

For WhatsApp, Facebook, Instagram and Business Profile, an official server was not confirmed. The publish level records the company's decision, but sending stays manual.

Other platforms can be registered as custom tools, without an automatic connection test.

> **MCP server** is the connector through which Claude Code uses a platform's functions.

## Permission levels

| Level | What Claude can do |
|---|---|
| Read | Query data and reports |
| Draft | Also create drafts or materials that do not go live |
| Publish | Also publish, send or activate, only approved content and on request |

**The effective limit is the access key's permissions.** For read, grant only read permissions on the platform. The setup lists which to grant.

## Connection steps

1. **Decide.** Choose the tool, the level and the owner.
2. **Get the credential** on the platform, with the listed permissions.
3. **Set the key** as an environment variable in the terminal. **Never type it in the conversation.**
4. **Install the official server,** when there is one. A person runs the command.
5. **Require confirmation.** Add the indicated rule to the Claude Code settings, so that each call to the tool asks for permission.
6. **Test** with a read-only query.

## Publish through a tool

Before any publication, Claude must:

1. Confirm that the tool is authorized and that the current text is [approved and current](content-and-marketing.md).
2. Show the text, the destination, the audience and the cost, and ask for confirmation.
3. Use only the functions of the official server. The package has no publishing code of its own: without a server able to publish, a person publishes.
4. Create ads paused when the tool allows it.
5. Record the publication.

These steps are instructions to the model. The confirmation rules of Claude Code and the key's permissions are the controls that do not depend on them.

## Platform rules

| Topic | Care |
|---|---|
| Real estate ads on Meta | Declare the special housing category and the country; there are targeting restrictions on age, gender, ZIP code, radius and lookalike audiences |
| WhatsApp messages | Require prior consent; outside the service window, only approved templates |
| Google Business Profile | API access depends on Google approval |
| Google Analytics | Do not add the write option to the official server |

## Sample requests

| Request | Condition |
|---|---|
| "Which ads brought the most contacts this month?" | Read on the ads or analytics platform |
| "Create the paused campaign for the approved properties" | Draft permission |
| "Publish the approved post on Instagram" | Publish permission, a capable connector and confirmation |
| "Disconnect Google Ads" | Removes the record; also revoke the key on the platform |

## Certificate problem on macOS

If the test reports a certificate failure and Python was installed from python.org, run the **Install Certificates.command** file in the Python folder under Applications. Never turn verification off.

## What was tested

The connection test addresses responded and refused an invalid key. No tool was tested with a real account, and the server installation commands came from the official documentation. Run the first test on an account without production data.
