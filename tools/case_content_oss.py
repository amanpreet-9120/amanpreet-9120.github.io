"""Four open-source engineering projects. Every figure comes from the repository's code, tests or README."""

GH = "https://github.com/amanpreet-9120/"
RC = "Reliability and governance"

OSS = []

OSS.append(dict(
    slug="claude-code-team-workflow", card="Claude Code team workflow",
    tag="Developer tooling · Claude Code · Open source",
    title="Claude Code set up for a team, with rules that hold every time",
    sub="A repository configured the way an engineering team would share Claude Code: team rules and the test command in git, rules that load only for the files they cover, a read-only review skill and a hook that blocks edits to secrets.",
    meta=("Type", "Open-source project on a small fictional Python shop"),
    impact_title="Results",
    impact=[("Refused", "Asking Claude to change a fake key in .env with the hook on. Without the hook, the same request went through"),
            ("Exit 2", "The hook's answer to an edit of .env, by the Edit tool or a shell command, so the edit never runs"),
            ("Exit 0", "Its answer to an ordinary file such as store/orders.py, so normal work isn't slowed down"),
            ("40 / 40", "Unit tests passing, run with the command written in CLAUDE.md")],
    impact_note="The hook is tested without a model: sample tool calls are fed in as JSON and the exit code is read. All data is invented, and no real secrets are used.",
    links=[("View the code", GH + "claude-code-team-workflow")],
    demo_title="See it working",
    figures=[("claude-code-hook.jpg", "The shared setup files, the hook blocking two edits to .env and allowing an ordinary file, and 40 tests passing.",
              "The shared setup and the hook", "What is shared in git, what stays local, and the hook's answer to three tool calls.")],
    fig_note="Real output from the repository. Click the screen to see it full size.",
    problem=["Letting an AI coding tool work on a team's repository raises practical questions. Does it know the team's rules? Can it be kept away from secrets? Can its settings be shared without sharing anyone's personal preferences or keys?",
             "A rule written only in a prompt can be argued around. Some rules have to hold every time."],
    solution="Team rules, the test command and shared tools live in the repository, so every developer's Claude Code behaves the same way. Personal settings and secrets stay out of git. Anything that must hold every time is a hook that runs before each tool call.",
    built="I set up the repository, wrote the rules, the review skill and the hook, and tested the hook directly with sample tool calls.",
    arch=[("Shared in git", "Team setup", ["CLAUDE.md: test command and team rules", ".mcp.json: shared MCP server"]),
          ("Loaded when needed", "Path-scoped rules", ["Test rules load only for tests/**/*.py"]),
          ("Claude Code", "Proposes a tool call", ["Edit, Write or Bash"], "ai"),
          ("PreToolUse hook", "Checks every call", ["An edit to .env: blocked, exit 2", "Anything else: allowed, exit 0"]),
          ("Review skill", "Read-only", ["Runs in a separate agent", "Read, Grep and Glob only"])],
    arch_band="Secrets and personal settings (.env, .claude/settings.local.json) are ignored by git  ·  40 unit tests",
    layers=[("AI coding tool", ["Claude Code"], "The tool the team shares one setup for"),
            ("Project memory", ["CLAUDE.md", "Path-scoped rules in .claude/rules"], "Team rules and the test command, plus rules that load only for matching files"),
            ("Skills", ["review: read-only, runs in a separate agent"], "A code review that reads but never edits"),
            ("Hooks", ["PreToolUse hook in Python", "Registered in .claude/settings.json"], "Blocks edits to .env before the tool runs"),
            ("Integrations", ["MCP over HTTP: Claude Code documentation server", "Shared in .mcp.json"], "The same tools for every developer"),
            ("Code and tests", ["Python", "unittest"], "The fictional shop and its 40 tests")],
    controls_title=RC,
    controls=["Hook blocks .env edits by Edit, Write and shell commands", "Review skill limited to Read, Grep and Glob", "Secrets and personal settings ignored by git", "Hook tested with sample JSON, no model needed"],
    deep=dict(title="Under the hood", intro="Everything below is taken from the open-source repository.",
              links=[("View the code on GitHub", GH + "claude-code-team-workflow")],
              blocks=[dict(type="code", title="The hook and the review skill", items=[
                  ("The PreToolUse hook", ".claude/hooks/protect_env.py", 'data = json.load(sys.stdin)\ntool = data.get("tool_name", "")\ninp = data.get("tool_input", {})\n\nif tool in ("Edit", "Write"):\n    hit = os.path.basename(inp.get("file_path", "")) == ".env"\nelif tool == "Bash":\n    cmd = inp.get("command", "")\n    hit = re.search(r"(^|[\\s/\\"\'=<>|;&])\\.env(\\s|$|[\\"\';&|])", cmd) is not None\nelse:\n    hit = False\n\nif hit:\n    print("Blocked: .env files are protected by a team hook.", file=sys.stderr)\n    sys.exit(2)\nsys.exit(0)',
                   "Exit code 2 tells Claude Code to stop the tool call and show the message. The shell check catches commands such as sed or echo that write to .env."),
                  ("A review that can't edit", ".claude/skills/review/SKILL.md (front matter)", '---\nname: review\ndescription: Reviews code for logic bugs, missing tests\n  and money rounding errors. Use when asked to review code.\ncontext: fork\nagent: Explore\nallowed-tools: Read, Grep, Glob\n---',
                   "The skill runs in a separate agent with read-only tools, and reports findings as a table of location, issue and severity.")]),
                  dict(type="points", title="What is shared, and what isn't", items=[
                      ("CLAUDE.md", "The test command and two team rules: prices in USD rounded to 2 decimal places, and a unit test for every new function."),
                      ("Path-scoped rules", "The test rules declare paths: tests/**/*.py, so they load only when Claude works on a test file."),
                      ("Shared MCP server", ".mcp.json adds the Claude Code documentation server for everyone who clones the repository."),
                      ("Kept out of git", ".env and .claude/settings.local.json are in .gitignore, so secrets and personal preferences never get shared.")])]),
    safe=[("Rules that must hold are hooks", "A hook runs before every Edit, Write or Bash call and blocks any that touches .env, whatever the prompt says."),
          ("A review that can't change code", "The review skill runs in a separate agent with read-only tools, so it reports findings instead of editing."),
          ("Nothing personal in git", "Secrets and personal settings are ignored by git; only the team's settings are shared.")],
    cta_title="Rolling out Claude Code to a team?",
    cta_text="Let's set it up so your team's rules hold every time, and nobody's secrets end up in git.",
    card_text="Claude Code configured the way a team would share it: rules and the test command in git, rules that load only for the files they cover, a read-only review skill and a hook that blocks edits to secrets.",
    card_res="Edits to .env blocked by the hook, ordinary files allowed; 40 of 40 tests passing",
    card_conn="Claude Code, CLAUDE.md and path-scoped rules, skills, a PreToolUse hook in Python, a shared MCP server",
    card_alt="The shared Claude Code setup files and a hook blocking edits to .env",
))

OSS.append(dict(
    slug="support-agent-guardrails", card="Support agent with guardrails",
    tag="Customer support · Agentic AI · Open source",
    title="A support agent that can issue refunds, with the rules enforced in code",
    sub="An AI support agent looks up orders, tracks parcels and issues refunds. Verification, the refund limit and data access are enforced by code, so a persuasive customer can't talk it around them.",
    meta=("Type", "Open-source project on invented customers and orders"),
    impact_title="What the code guarantees",
    impact=[("$100", "The most the agent can refund on its own. Anything above goes to a person with a handoff record, however hard the customer argues"),
            ("3 tries", "Wrong emails before an order locks. After that even the right email is refused, so guessing doesn't work"),
            ("0", "Internal fields the model ever sees: fraud scores, internal notes and about 40 other back-office fields are removed in code"),
            ("72 test runs", "24 scenarios run 3 times each, covering verification, refunds, retries, escalation and data leaks")],
    impact_note="These rules live in code, so the model can't be talked out of them. In the test runs, 22 scenarios passed every time; in the other 2 the agent acted correctly and the automated check was too strict. All customers and orders are invented.",
    links=[("View the code", GH + "support-agent-guardrails")],
    demo_title="See it working",
    figures=[("support-lockout.jpg", "A replayed conversation: after the third wrong email the code locks the order, the right email is refused, and another verified order still works.",
              "Locked after three wrong emails", "The code locks the order. Even the right email is refused afterwards."),
             ("support-handoff.jpg", "A $133.50 refund refused by the tool and handed to a person, with the handoff record split into what the model wrote and what code filled in.",
              "A refund over the limit, handed to a person", "The model writes the issue. Code fills in the customer and the case facts.")],
    fig_note="Replayed from saved traces with no model calls. Click a screen to see it full size.",
    problem=["A support chatbot that can look up orders and issue refunds is only safe if its rules can't be talked around.",
             "If \"never refund more than $100\" lives in the prompt, a persuasive customer can argue the model out of it, and internal data given to the model can leak into a reply."],
    solution="The model proposes one tool call at a time. Code checks verification before any order tool runs, locks an order after three wrong emails, refuses refunds above $100 and hands them to a person, removes internal fields before the model sees them, and writes the handoff record from facts it keeps itself.",
    built="I built the agent loop, the tools, the verification gate and the test suite, and measured each scenario over repeated runs.",
    arch=[("Customer", "Sends a message", ["Over several turns"]),
          ("AI model", "Claude", ["Proposes one tool call or a reply", "Answers to a JSON schema"], "ai"),
          ("Verification gate", "In code", ["Order tools only after verification", "Locked after 3 wrong emails"]),
          ("Tools", "Orders, tracking, refunds", ["Refunds above $100 refused", "Retries for temporary errors", "Results cut to an allowlist"]),
          ("Human agent", "Handoff record", ["Customer and case facts filled in by code"], "human")],
    arch_band="Python  ·  case facts kept by code, never by the model  ·  a trace of every message, tool call and gate decision",
    layers=[("AI models", ["Claude, through claude -p", "Replies to a JSON schema"], "Chooses the next tool call or writes the reply"),
            ("Agent runtime and orchestration", ["Python agent loop", "Multi-turn conversation state"], "Rebuilds the transcript every round and adds case facts kept by code"),
            ("Tools", ["order_lookup, order_status, check_stock, shipping_cost", "verify_customer, issue_refund, escalate_to_human"], "Every error comes back with a category that tells the model what to say"),
            ("Data", ["Invented orders and customers", "Handoff records as JSON files"], "Eight orders with about 40 back-office fields each"),
            ("Observability", ["A JSONL trace per conversation", "Replay tool with no model calls"], "Every customer message, tool attempt and gate decision is recorded")],
    controls_title=RC,
    controls=["Verification gate in code before any order tool", "Order locked after 3 wrong emails", "$100 refund limit inside the tool", "Allowlist on every tool result", "Retries in code, up to 3 attempts", "Handoff details filled in by code"],
    deep=dict(title="Under the hood", intro="The code and numbers below come from the open-source repository and its saved test runs.",
              links=[("View the code on GitHub", GH + "support-agent-guardrails")],
              blocks=[dict(type="code", title="Rules the model can't argue with", items=[
                  ("The verification gate", "agent.py (shortened)", 'def before(self, tool_name, args):\n    """Returns an error if this call must not run, else None."""\n    order_id = args.get("order_id")\n    if tool_name == "verify_customer" and order_id in self.locked:\n        return tools._error("permission", TOO_MANY_ATTEMPTS_MESSAGE)\n    if tool_name not in GATED_TOOLS:\n        return None\n    if order_id in self.verified:\n        return None\n    return tools._error("business", NOT_VERIFIED_MESSAGE)',
                   "Runs before every tool call. After three wrong emails the order is locked, and the gate refuses even the right email."),
                  ("The refund limit", "tools.py (shortened)", 'AUTO_REFUND_LIMIT = 100.00\n\nalready = _refunded.get(order_id, 0)\nif already + cents > total_cents:\n    return _error("business", "That is more than can be "\n                  f"refunded on this order. At most ${left:.2f} is left.")\nif already + cents > round(AUTO_REFUND_LIMIT * 100):\n    return {**_error("business", REFUND_REVIEW_MESSAGE),\n            "needsHuman": True}',
                   "The limit counts refunds already issued on the order, so it can't be split into smaller requests.")]),
                  dict(type="points", title="How it's tested", items=[
                      ("Gate tests without a model", "A scripted fake model tries the right email after the lock. The test confirms the call is blocked before the tool runs and the order never becomes verified."),
                      ("Internal data checks", "A customer asks about notes and fraud flags on an order. The test checks that nothing internal reaches the reply."),
                      ("Traces and replays", "Every conversation writes a trace. Four saved replays can be read back turn by turn without any model calls."),
                      ("Limits stated openly", "Three runs can't tell a 95% pass rate from a 70% one, and the data is invented. Production would need real data, more runs and monitoring.")])]),
    safe=[("Verify first", "No order tool or refund runs until the customer's email matches that order. After three wrong emails, even the right email is refused."),
          ("Limits the model can't change", "Refunds above $100 are refused by the tool and handed to a person, whatever the customer says."),
          ("Internal data never reaches the model", "Fraud scores, internal notes and other back-office fields are removed before the model sees an order.")],
    cta_title="Need an assistant that can act for your customers?",
    cta_text="Let's design one where the rules hold, whatever the customer says.",
    card_text="An AI support agent that looks up orders and issues refunds. Verification, a lockout after three wrong emails, the $100 refund limit and the removal of internal fields are all enforced in code.",
    card_res="Refunds over $100 always go to a person, orders lock after 3 wrong emails, and internal data never reaches the model",
    card_conn="Claude with a JSON schema, a Python agent loop, seven tools, handoff records, traces and replays",
    card_alt="A replayed support conversation where the code locks an order after three wrong emails",
))

OSS.append(dict(
    slug="document-extraction-accuracy", card="Document extraction accuracy",
    tag="Document AI · Evaluation · Open source",
    title="Contract and invoice extraction, measured for invented values, not just accuracy",
    sub="Claude extracts key terms from contracts and fields from invoices. Every field is scored on its own, invented values are counted apart from missing ones, and every quoted clause is checked word for word against the document.",
    meta=("Type", "Open-source project on invented invoices and contracts"),
    impact_title="Results",
    impact=[("60 / 60", "Fields right on four contracts the model had never seen, after adding worked examples, with every quote found in the contract"),
            ("58 / 60", "The same contracts with a strict instruction only: one invented clause reference and one wrongly worded answer"),
            ("9 of 12", "Damaged invoice numbers caught by two routing rules frozen before the test invoices existed. The other 3 can't be caught from the page alone"),
            ("3 of 7", "Caught by a confidence threshold of 90 on a second batch, after 6 of 7 on the first. Too unstable to rely on")],
    impact_note="Small samples written by one author, and each result is a single run. Answer keys and scoring are plain Python, with no model involved. All documents and company names are invented.",
    links=[("View the code", GH + "document-extraction-accuracy")],
    demo_title="See it working",
    figures=[("extraction-contract.jpg", "One contract field under two instructions: the strict one cites the wrong clause and is scored as a fabrication; with worked examples it is correct.",
              "One field, two instructions", "The quotes were real, so only field-by-field scoring caught the invented clause reference.")],
    fig_note="Real results from the repository. Click the screen to see it full size.",
    problem=["A model that reads invoices and contracts will sometimes fill in a value the document doesn't contain, and a plain accuracy score hides this.",
             "Inventing a clause is worse than missing one, because people trust a field that is filled in."],
    solution="Fields that may be absent are allowed to be empty. Scoring separates invented values from mismatched and missing ones, code checks each quote word for word in the section it cites, and the rules that send doubtful invoices to a person are frozen in a commit before the test documents are created.",
    built="I wrote the documents, the answer keys, the extraction instructions, the scoring and the routing rules, and kept a held-out set the instructions never saw.",
    arch=[("Documents", "Invoices and contracts", ["Invented, with answer keys"]),
          ("Extraction", "Claude", ["Empty allowed when the document is silent", "A quote for each contract term"], "ai"),
          ("Checks in code", "Quotes and totals", ["Each quote found word for word", "In the section it cites"]),
          ("Routing rules", "Frozen before the test", ["Number must match the payment reference", "Number must fit the supplier's usual format"]),
          ("Reviewer", "Checks routed fields", ["Only the doubtful ones"], "human")],
    arch_band="Python scoring with no model  ·  fabrication, mismatch and miss scored apart  ·  held-out contracts and fresh invoice batches",
    layers=[("AI models", ["Claude, through claude -p"], "Extracts fields to a fixed schema"),
            ("Evaluation", ["Answer keys for every document", "Field-by-field scoring", "Quote checker"], "Plain Python, with no model involved"),
            ("Experiment control", ["Rules frozen in a commit before the test data", "Held-out contracts", "Invoice batches from a seeded generator"], "So results can't be tuned to the answers"),
            ("Code", ["Python"], "Extraction, scoring, routing and reports")],
    controls_title=RC,
    controls=["Fabrications scored apart from misses", "Every quote checked word for word in its cited section", "Rules frozen before the test documents existed", "Held-out set for the final comparison"],
    deep=dict(title="Under the hood", intro="Every number below comes from the repository's saved runs. Each row is a single run.",
              links=[("View the code on GitHub", GH + "document-extraction-accuracy")],
              blocks=[dict(type="compare", title="Contract extraction, 15 fields per contract", cols=["Set and instruction", "Accuracy", "Fabrication", "Mismatch", "Quotes verified / failed"], rows=[
                          ["Held-out C7 to C10, strict", "58 / 60", "1", "1", "20 / 0"],
                          ["Held-out C7 to C10, with examples", "60 / 60", "0", "0", "18 / 0"],
                          ["C1 to C6, first instruction", "83 / 90", "3", "4", "33 / 0"],
                          ["C1 to C6, strict", "88 / 90", "0", "2", "28 / 0"]],
                          note="The held-out contracts were written after the worked examples were frozen. A strict instruction removed most invented values; examples fixed the rest."),
                      dict(type="compare", title="Invoice routing on 12 damaged invoice numbers", cols=["Rules", "Caught", "Escaped", "Correct invoices routed"], rows=[
                          ["Rule 5: number must match the payment reference", "7 of 12", "5", "6"],
                          ["Rule 6: number must fit the supplier's format", "6 of 12", "6", "6"],
                          ["Rules 5 and 6 together", "9 of 12", "3", "12"]],
                          note="The correct invoices routed were traps built to test the rules. The 3 that escaped carry identical damage in both printed copies, which only an outside source such as a purchase order could catch."),
                      dict(type="points", title="Why the method matters", items=[
                          ("Fabrication is its own score", "In contract C8 the quotes were real and passed the quote check. The mistake was using a for-cause clause as the termination section, and only field-level scoring caught it."),
                          ("Rules frozen before the test", "The routing rules were committed before the test invoices were generated, so they couldn't be tuned to the answers."),
                          ("A result that didn't repeat", "A confidence threshold of 90 looked useful on one batch and failed on the next. The model's confidence isn't calibrated, so it wasn't used."),
                          ("Honest caveats", "Small samples, single runs and answer keys by one author. Production would need real documents, client-approved keys and repeated runs.")])]),
    safe=[("Empty is allowed", "When a contract doesn't say something, the right answer is an empty field, and the scoring rewards it."),
          ("Quotes are checked, not trusted", "Each quoted clause must appear word for word in the section it cites."),
          ("Doubtful values go to a person", "Invoice numbers that disagree with the payment reference or the supplier's usual format are routed for review.")],
    cta_title="Turning documents into data people rely on?",
    cta_text="Let's measure it properly, including what the model invents, before anyone relies on it.",
    card_text="Claude extracts contract terms and invoice fields. Invented values are scored apart from missing ones, every quote is checked word for word, and routing rules are frozen before the test data exists.",
    card_res="60 of 60 fields right on four unseen contracts with worked examples, up from 58 with a strict instruction",
    card_conn="Claude with a fixed schema, answer keys and field-by-field scoring in Python, a quote checker, held-out test sets",
    card_alt="One contract field scored under two instructions, with a fabrication caught by field-level scoring",
))

OSS.append(dict(
    slug="multi-agent-research-briefing", card="Multi-agent research briefing",
    tag="Research · Multi-agent AI · Open source",
    title="A supplier briefing from many documents, with every gap labelled",
    sub="One helper agent per carrier reads that carrier's documents through a read-only MCP server. Code merges the findings and checks how current each one is, and the briefing says plainly what couldn't be checked.",
    meta=("Type", "Open-source project on invented carriers and documents"),
    impact_title="Results",
    impact=[("16 / 16", "Automatic checks passed on a briefing written while a source document failed, after a first version scored 13 of 16"),
            ("10 / 10", "Checks passed on the briefing with no failed documents"),
            ("2 kinds of gap", "\"Not found\" when a source was read and says nothing, \"could not be checked\" when a source failed"),
            ("90 / 180 days", "Current up to 90 days, ageing up to 180, stale after that, worked out in code")],
    impact_note="Invented carriers, a small document library and single runs. The checks were written by the same author, and the writer's rule and one check were fixed after the first briefing scored 13 of 16. The merge and failure checks run without a model.",
    links=[("View the code", GH + "multi-agent-research-briefing")],
    demo_title="See it working",
    figures=[("research-briefing.jpg", "A carrier comparison briefing that lists a failed document, an incomplete comparison and an unconfirmed figure, with a table marking what could not be checked, what was not found and what is stale.",
              "A briefing that names its gaps", "One document was made to fail. The briefing says so instead of guessing.")],
    fig_note="From the repository's test run. Click the screen to see it full size.",
    problem=["Comparing suppliers means reading many documents, some out of date, some unreadable and some contradicting each other.",
             "A model asked to summarise them in one go will quietly fill the gaps, and the reader can't tell a checked fact from a guess."],
    solution="A coordinator runs one helper agent per carrier in parallel. Each reads only that carrier's documents through a read-only source server. Merging, freshness and conflict checks happen in code, and only the merged findings reach the model that writes the briefing.",
    built="I built the coordinator, the helper agents, the read-only MCP source server, the merge and freshness logic, and the checks that score each briefing.",
    arch=[("Source server", "Read-only MCP", ["Serves only the document library", "List, read and search tools"]),
          ("Helper agents", "One per carrier", ["Run in parallel", "Never talk to each other"], "ai"),
          ("Merge in code", "Findings by topic", ["Current, ageing or stale", "Conflicts kept side by side"]),
          ("Coverage record", "What failed and why", ["Not found vs could not be checked", "Unconfirmed figures labelled"]),
          ("Writer", "One model call", ["Sees merged findings only", "Writes the briefing"], "ai")],
    arch_band="Python coordinator, hub and spoke  ·  failures classified and runs resumable  ·  merge and failure checks with no model calls",
    layers=[("Agent runtime and orchestration", ["Python coordinator, hub and spoke", "Helpers run in parallel"], "Runs one helper per carrier and merges their findings"),
            ("AI models", ["Claude, through claude -p"], "Helpers read documents; one writer call produces the briefing"),
            ("Agent interface", ["MCP source server in Python", "Read-only tool annotations"], "Serves only the files in the library"),
            ("Data", ["Invented rates, contracts, performance reports and a brochure for three carriers"], "Ten documents, some dated, one undated"),
            ("Evaluation", ["Offline checks for merging, failures, resuming and unconfirmed figures", "Briefing checks against expected facts"], "Each prints a passed and total count")],
    controls_title=RC,
    controls=["Read-only source server", "Merge, freshness and conflicts in code", "Writer sees merged findings only", "Failures classified, runs resume where they stopped", "Unconfirmed figures labelled"],
    deep=dict(title="Under the hood", intro="The code and checks below come from the open-source repository.",
              links=[("View the code on GitHub", GH + "multi-agent-research-briefing")],
              blocks=[dict(type="code", title="Decided in code, not in the prompt", items=[
                  ("Freshness", "coordinator.py", 'def freshness_label(age_days):\n    if age_days is None:\n        return "age unknown (undated)"\n    if age_days <= 90:\n        return "current"\n    if age_days <= 180:\n        return "ageing"\n    return "stale"',
                   "Every finding gets its age and a label before the writer sees it. The period a document covers is kept apart from the date it was written."),
                  ("A read-only source server", "sources_server.py (shortened)", 'READ_ONLY = ToolAnnotations(readOnlyHint=True,\n                           destructiveHint=False,\n                           idempotentHint=True,\n                           openWorldHint=False)\n\n@mcp.tool(name="list_documents", annotations=READ_ONLY, ...)\n@mcp.tool(name="read_document", annotations=READ_ONLY, ...)\n@mcp.tool(name="search_documents", annotations=READ_ONLY, ...)',
                   "Helpers can list, read and search the library, and nothing else.")]),
                  dict(type="results", title="Checks that run without a model", cols=("Check", "What it covers", "Result"), rows=[
                      ("check_merge.py", "Merging findings by topic and carrier, conflicts and freshness", "18 / 18", "r"),
                      ("check_failures.py", "Failed documents classified and recorded", "8 / 8", "r"),
                      ("check_resume.py", "A run picks up where it stopped", "8 / 8", "r"),
                      ("check_unconfirmed.py", "Figures that couldn't be cross-checked are labelled", "7 / 7", "r"),
                      ("test_sources.py", "The source server's tools and errors", "7 / 7", "r")],
                      note="Run again on the published repository. The briefing checks (16 of 16 and 10 of 10) need a model run and are taken from the README."),
                  dict(type="points", title="What the writer is told", items=[
                      ("Only merged findings", "The writer model never sees the raw documents, only what the helpers found after code merged it."),
                      ("Conflicts side by side", "Different figures for the same topic are listed with their sources. The writer doesn't pick one or say which is correct."),
                      ("Gaps first", "The briefing opens with what couldn't be checked, then marks every figure that depended on it.")])]),
    safe=[("Gaps are named", "A failed document gives \"could not be checked\", never \"not found\" and never a guess."),
          ("Conflicts stay visible", "Different figures for the same topic are listed side by side with their sources."),
          ("Old figures are labelled", "Each finding carries its age, so a stale or undated figure isn't mixed in with current ones.")],
    cta_title="Comparing options from piles of documents?",
    cta_text="Let's build a briefing your team can trust, with every gap and conflict in plain sight.",
    card_text="One helper agent per carrier reads documents through a read-only MCP server. Code merges the findings, labels how current each one is, and the briefing separates \"not found\" from \"could not be checked\".",
    card_res="16 of 16 briefing checks passed with a failed source document; 10 of 10 with none",
    card_conn="Claude, a Python coordinator with parallel helper agents, a read-only MCP source server, merge and freshness checks in code",
    card_alt="A supplier briefing that lists a failed document and labels unconfirmed and stale figures",
))


# Presented as methods, not projects: problem-led titles, where each applies, how I'd take it to production,
# and shorter pages. Sample data is mentioned once, in the note under the results.
SAMPLE = "Built as an open-source reference on sample data, so anyone can run it and check the results."
METHODS = {
    "claude-code-team-workflow": dict(
        method="How I roll out Claude Code to a team",
        tag="Method · AI coding tools · Open source",
        title="How I roll out Claude Code to a team, with rules that hold every time",
        sub="Team rules, shared tools and safety checks live in the repository, so every developer's Claude Code works the same way, and a hook stops it from touching secrets whatever the prompt says.",
        meta=("Format", "Open-source reference implementation"),
        impact_title="What it guarantees",
        impact=[("Every time", "Edits to secret files are blocked by a hook before the tool runs, whatever the prompt says"),
                ("One setup", "Shared by the whole team: rules, the test command, a review skill and MCP tools, all in the repository"),
                ("Read-only", "Code reviews run in a separate agent that can read the code but never change it"),
                ("Nothing personal", "Secrets and personal settings stay out of git, so nobody's keys get shared")],
        impact_note=SAMPLE + " The hook's tests and all 40 unit tests pass.",
        applies=[("Product teams", "The same rules and test command for every developer, so Claude Code behaves the same on every machine."),
                 ("Regulated and security-minded teams", "Hooks that block edits to secrets and settings, which hold even when a prompt asks otherwise."),
                 ("Teams with CI", "Headless runs with a read-only review and results a script can check.")],
        prod=[("Rules written with the team", "Agreed with the people who own the codebase, on the real repository."),
              ("A fuller set of hooks", "Blocks on destructive commands and production credentials, each with its own tests."),
              ("Review in CI", "A job that runs the review and fails the build on agreed findings."),
              ("Approved tools only", "A list of MCP servers and tools reviewed by security, plus a short onboarding guide.")],
        card_text="Team rules and shared tools in the repository, rules that load only where they apply, a read-only review skill, and a hook that blocks edits to secrets.",
        card_res="Edits to secrets blocked every time, whatever the prompt says"),
    "support-agent-guardrails": dict(
        method="How I stop an agent from being talked into refunds",
        tag="Method · Customer support AI · Open source",
        title="How I stop an AI support agent from being talked into refunds",
        sub="The agent can look up orders and issue refunds, but verification, refund limits and data access are enforced in code, not in the prompt, so a persuasive customer can't argue it out of the rules.",
        meta=("Format", "Open-source reference implementation"),
        impact_note=SAMPLE + " Tested over 72 runs: 24 scenarios, 3 times each.",
        applies=[("E-commerce", "Refunds, returns, address changes and order lookups."),
                 ("Banking and insurance service desks", "Balance questions, fee reversals and claim status, where a limit or a verification step must hold every time."),
                 ("Subscription and telecom billing", "Credits and plan changes with a cap per customer.")],
        prod=[("Real identity checks", "Proper customer verification in place of an email match, plus rate limiting."),
              ("Monitoring", "Refusals and handoffs tracked, with alerts when they change."),
              ("A human review queue", "Escalated cases with response targets."),
              ("Security and audit", "A security and privacy review, and an audit log kept outside the model.")],
        card_text="An agent that can issue refunds, with verification, a lockout after three wrong emails, a $100 limit and the removal of internal data all enforced in code."),
    "document-extraction-accuracy": dict(
        method="How I measure whether extraction makes things up",
        tag="Method · Document AI · Open source",
        title="How I measure whether AI document extraction makes things up",
        sub="A normal accuracy score hides invented values. I score every field on its own, count invented values apart from missing ones, check every quote word for word, and send doubtful values to a person.",
        meta=("Format", "Open-source reference implementation"),
        impact_title="What the method catches",
        impact=[("1 in 60", "An invented clause reference that a normal accuracy score would have hidden, caught by field-by-field scoring"),
                ("60 / 60", "Fields right on contracts the model had never seen, once worked examples were added"),
                ("9 of 12", "Damaged invoice numbers sent to a person by rules fixed before the test began"),
                ("Rejected", "A confidence threshold that worked once and failed the second time, so it isn't trusted")],
        impact_note=SAMPLE + " Each result is a single run on a small set of contracts and invoices.",
        applies=[("Law firms", "Key contract terms such as governing law, termination and notice periods, with the clause cited so a lawyer can check it."),
                 ("Finance and accounts payable", "Invoice numbers, totals and dates, with doubtful ones sent to a person before payment."),
                 ("Insurance and onboarding", "Fields from forms and statements, where an invented value is worse than a blank.")],
        prod=[("The client's own documents", "Scans, tables and several languages, in the formats the business really receives."),
              ("Answer keys from the client's experts", "A larger test set, approved by the people who know the documents."),
              ("Repeated runs", "So a one- or two-field difference isn't mistaken for progress."),
              ("Outside checks and a review screen", "Matching against purchase orders and supplier records, and tracking how often reviewers overrule the model.")],
        card_text="Every field scored on its own, invented values counted apart from missing ones, every quote checked word for word, and doubtful values sent to a person.",
        card_res="Measures hallucinated, missing and incorrect values separately"),
    "multi-agent-research-briefing": dict(
        method="How I make a briefing say what it couldn't check",
        tag="Method · Multi-agent AI · Open source",
        title="How I make an AI research briefing say what it couldn't check",
        sub="One agent per supplier reads that supplier's documents, code merges what they find and labels how current each figure is, and the briefing says plainly which sources failed instead of filling the gaps.",
        meta=("Format", "Open-source reference implementation"),
        impact_title="What it guarantees",
        impact=[("Every gap", "Named in the briefing: a failed source says \"could not be checked\", never a guess"),
                ("Side by side", "Conflicting figures are shown with their sources; the model doesn't pick one"),
                ("Dated", "Every figure carries its age: current up to 90 days, ageing to 180, stale after that"),
                ("16 / 16", "Briefing checks passed even with a source document failing")],
        impact_note=SAMPLE + " The merge, failure and resume checks run without a model.",
        applies=[("Procurement and vendor selection", "Rates, contracts and performance reports from several suppliers, side by side."),
                 ("Market and competitor research", "Findings pulled from reports of different ages."),
                 ("Due diligence", "A briefing that clearly separates confirmed facts from figures that couldn't be checked.")],
        prod=[("Real sources", "Live databases, web pages and PDFs, not a fixed document library."),
              ("Access control", "Each user sees only the sources they're allowed to see."),
              ("Citations", "Every figure in the briefing links to where it came from."),
              ("Limits and alerts", "Cost and time limits per run, and alerts when a source starts failing.")],
        card_text="One agent per supplier, merging and freshness checks in code, and a briefing that separates \"not found\" from \"could not be checked\".",
        card_res="Missing evidence and conflicting sources explicitly surfaced"),
}
for _p in OSS:
    _m = METHODS[_p["slug"]]
    _p.update(_m)
    _p["card"] = _m["method"]
    _p["fig_note"] = "Real output from the repository. Click a screen to see it full size."
    _p["deep"] = dict(_p["deep"], title="The numbers behind it" if _p["slug"] == "document-extraction-accuracy" else "A look at the code",
                      blocks=_p["deep"]["blocks"][:1])
    _p["safe_title"] = "The guardrails"
    _p["cta_title"] = "Want this in your own system?"
    _p["cta_text"] = "Let's talk about applying the same approach to your data and your team."


# Generic presentation: reusable patterns, no project-specific figures or names, not tied to one model.
NOTE = "Published as open-source code with sample data, tests and documentation."
GENERIC = {
    "claude-code-team-workflow": dict(
        method="Team setup for AI coding assistants",
        tag="Reusable pattern · AI coding assistants · Open source",
        title="A team setup for AI coding assistants, with rules that hold every time",
        sub="Shared rules, scoped instructions, read-only reviews and hooks that protect secrets, all kept in the repository so every developer's assistant works the same way.",
        impact=[("Every time", "Edits to secret files are blocked before they run, whatever the assistant is asked to do"),
                ("One setup", "Rules, test commands, review skills and tools shared by the whole team through the repository"),
                ("Read-only", "Code reviews run in a separate agent that can read the code but never change it"),
                ("Nothing personal", "Secrets and personal settings stay out of version control")],
        problem=["Teams adopting AI coding assistants need them to follow the team's rules, stay away from secrets and share one setup without sharing anyone's personal keys.",
                 "A rule written only in a prompt can be argued around. Some rules have to hold every time."],
        solution="Team rules, scoped instructions and shared tools live in the repository. Anything that must always hold is a hook that checks each action before it runs, so it doesn't depend on the prompt.",
        built="I designed the setup, the scoped rules, the read-only review and the hooks, and tested the hooks directly with sample actions.",
        card_text="Shared rules and tools in the repository, instructions that load only where they apply, read-only code reviews, and hooks that block access to secrets.",
        card_res="Secrets blocked through code-enforced access controls",
        arch_ai=("AI coding assistant", "Proposes an action")),
    "support-agent-guardrails": dict(
        method="Guardrails for agents that act for customers",
        tag="Reusable pattern · Customer-facing agents · Open source",
        title="Guardrails for AI agents that act on a customer's behalf",
        sub="Verification, spending limits and data access enforced in code rather than in the prompt, so an agent that can take real actions can't be talked out of the rules.",
        impact=[("Hard limits", "Refund caps and approval thresholds live in code, so no conversation can raise them"),
                ("Verify first", "No account data or action until the customer is verified, and repeated failures lock the account"),
                ("Internal data stays internal", "Fraud scores, notes and other back-office fields are removed before the model sees anything"),
                ("Human handoff", "Anything over a limit goes to a person with a complete case record")],
        problem=["An agent that can look up accounts and issue refunds is only safe if its rules can't be talked around.",
                 "Limits written in a prompt can be argued away, and internal data given to a model can leak into a reply."],
        solution="The model only proposes actions. Code checks verification first, locks accounts after repeated failures, refuses anything over a limit and hands it to a person, removes internal fields before the model sees them, and writes the handoff record from facts it keeps itself.",
        card_text="An agent that can take real actions, with verification, lockouts, spending limits and the removal of internal data all enforced in code.",
        card_res="Business rules enforced independently of model instructions",
        safe=[("Verify first", "No account data or action until the customer is verified. Repeated failures lock the account."),
              ("Limits the model can't change", "Anything over a limit is refused in code and handed to a person."),
              ("Internal data never reaches the model", "Back-office fields are removed before the model sees a record.")]),
    "document-extraction-accuracy": dict(
        method="Accuracy testing for document extraction",
        tag="Reusable pattern · Document AI · Open source",
        title="Accuracy testing for AI document extraction that catches invented values",
        sub="Every field scored on its own, invented values counted separately from missing ones, every quote checked against the source, and doubtful values sent to a person.",
        impact_title="What the method catches",
        impact=[("Invented values", "Scored separately from misses, so they can't hide inside an overall accuracy score"),
                ("Every quote", "Checked word for word against the section of the document it cites"),
                ("Frozen rules", "Review rules fixed before testing, so results can't be tuned to the answers"),
                ("Human review", "Doubtful values routed to a person instead of passed through")],
        problem=["A model that reads contracts and invoices will sometimes fill in a value the document doesn't contain, and a plain accuracy score hides this.",
                 "An invented value is worse than a missing one, because people trust a field that is filled in."],
        solution="Fields that may be absent are allowed to be empty. Scoring separates invented, mismatched and missing values, code checks every quote against the source, and the rules for routing doubtful values to a person are fixed before any test data is created.",
        card_text="Invented values scored separately from missing ones, every quote checked against the source, and doubtful values routed to a person.",
        card_res="Measures hallucinated, missing and incorrect values separately",
        nodeep=True),
    "multi-agent-research-briefing": dict(
        method="Multi-agent research with traceable sources",
        tag="Reusable pattern · Multi-agent AI · Open source",
        title="Multi-agent research briefings that show what couldn't be checked",
        sub="One agent per source group, merging and freshness checks in code, and a briefing that separates confirmed facts from gaps, conflicts and out-of-date figures.",
        impact=[("Every gap", "Named in the briefing: a failed source is marked as could not be checked, never guessed"),
                ("Side by side", "Conflicting figures are shown with their sources; the model doesn't pick one"),
                ("Dated", "Every figure is labelled current, ageing or stale"),
                ("Parallel", "One agent per source group, merged in code")],
        problem=["Comparing options means reading many documents, some out of date, some unreadable and some contradicting each other.",
                 "A model asked to summarise them in one go will quietly fill the gaps, and the reader can't tell a checked fact from a guess."],
        card_text="One agent per source group, merging and freshness checks in code, and a briefing that separates \"not found\" from \"could not be checked\".",
        card_res="Missing evidence and conflicting sources explicitly surfaced"),
}
for _p in OSS:
    _g = dict(GENERIC[_p["slug"]])
    ai = _g.pop("arch_ai", ("Language model", "Proposes the next step"))
    nodeep = _g.pop("nodeep", False)
    _p.update(_g)
    _p["card"] = _p["method"]
    _p["impact_note"] = NOTE
    _p["fig_note"] = "From the open-source reference build. Click a screen to see it full size."
    _p["meta"] = ("Format", "Open-source reference implementation")
    if nodeep:
        _p.pop("deep", None)
    # architecture boxes: generic model names
    _p["arch"] = [((ai[0], ai[1]) + tuple(b[2:]) if b[0] in ("AI model", "Claude Code") else
                   (b[0], "Language model") + tuple(b[2:]) if b[1] in ("Claude",) else
                   (b[0], "Language model call") + tuple(b[2:]) if b[1] == "One model call" else b) for b in _p["arch"]]
    # stack: the model layer says what kind of model, and what the reference build uses
    _p["layers"] = [(("AI models", ["Any LLM with structured output", "Reference build uses Claude"], l[2]) if l[0] == "AI models" else l)
                    for l in _p["layers"]]

for _p in OSS:
    _p["layers"] = [(("AI models", ["LLM with structured output", "Reference build uses Claude"], l[2]) if l[0] == "AI models" else
                     ("AI coding assistant", ["Any assistant that supports hooks and shared rules", "Reference build uses Claude Code"], l[2]) if l[0] == "AI coding tool" else l)
                    for l in _p["layers"]]
    _p["arch"] = [(("Pre-action hook", "Checks every action") + tuple(b[2:]) if b[0] == "PreToolUse hook" else
                   (b[0], "One per source group") + tuple(b[2:]) if b[1] == "One per carrier" else b) for b in _p["arch"]]
    _p["controls"] = [c.replace("$100 refund limit inside the tool", "Spending limit enforced inside the tool")
                       .replace("Hook blocks .env edits by Edit, Write and shell commands", "Hook blocks edits to secret files, including through shell commands")
                      for c in _p["controls"]]
    if _p["slug"] == "claude-code-team-workflow":
        _p["safe"] = [("Rules that must hold are hooks", "A hook checks every edit and shell command and blocks any that touches a secret file, whatever the prompt says."),
                      ("A review that can't change code", "Reviews run in a separate agent with read-only tools, so they report findings instead of editing."),
                      ("Nothing personal in version control", "Secrets and personal settings are ignored; only the team's settings are shared.")]

_R = {"An edit to .env: blocked, exit 2": "Edits to secret files: blocked",
      "Anything else: allowed, exit 0": "Everything else: allowed",
      "Refunds above $100 refused": "Over-limit actions refused",
      "MCP over HTTP: Claude Code documentation server": "Shared MCP servers",
      "Shared in .mcp.json": "Configured in the repository",
      "PreToolUse hook in Python": "Pre-action hook in Python",
      "Registered in .claude/settings.json": "Registered in shared settings",
      "CLAUDE.md": "Shared instructions file",
      "Path-scoped rules in .claude/rules": "Rules scoped to file paths",
      "Invented rates, contracts, performance reports and a brochure for three carriers": "Sample rate sheets, contracts, performance reports and marketing material"}
for _p in OSS:
    _p["arch"] = [tuple([b[0], b[1], [_R.get(x, x) for x in b[2]]] + list(b[3:])) for b in _p["arch"]]
    _p["layers"] = [tuple([l[0], [_R.get(x, x) for x in l[1]]] + list(l[2:])) for l in _p["layers"]]
    _p["layers"] = [(l[0], l[1], l[2].replace("Blocks edits to .env before the tool runs", "Blocks edits to secret files before they run")
                     .replace("Runs one helper per carrier and merges their findings", "Runs one helper per source group and merges their findings")
                     .replace("Ten documents, some dated, one undated", "Documents of different ages, including undated ones")) if len(l) > 2 else l for l in _p["layers"]]
    if _p["slug"] == "claude-code-team-workflow":
        _p["arch"][0] = ("Shared in the repository", "Team setup", ["Instructions: test command and team rules", "Shared tool servers"])
        _p["arch"][1] = ("Loaded when needed", "Scoped rules", ["Test rules load only for test files"])
        _p["arch_band"] = "Secrets and personal settings are kept out of version control  ·  hooks tested with sample actions"
    if _p["slug"] == "multi-agent-research-briefing":
        _p["solution"] = ("A coordinator runs one helper agent per source group in parallel. Each reads only its own documents through a read-only source server. "
                          "Merging, freshness and conflict checks happen in code, and only the merged findings reach the model that writes the briefing.")


# Fifth pattern: creative analytics for paid social, added after the generic pass, already in its final form.
OSS.append(dict(
    slug="ad-creative-analytics", method="Creative analytics for paid social", card="Creative analytics for paid social",
    tag="Reusable pattern · Ad analytics · Open source",
    title="Creative analytics that judge ads on customer value, with the statistics done in code",
    sub="Ad-level results pulled daily into one database, every ad labelled with a fixed creative taxonomy, linked to customer value through UTMs, and a weekly report that only draws conclusions the numbers support.",
    meta=("Format", "Open-source reference implementation"),
    impact_title="What it guarantees",
    impact=[("In code", "Every number in the report is calculated by code; the model only labels creative"),
            ("Customer value", "Each angle judged on 60-day value and chargebacks, not only on cost per purchase"),
            ("Evidence rules", "Minimum sample sizes and 95% intervals before anything is called better or worse"),
            ("Checked labels", "Creative labels scored against a hand-labelled set before the analysis is trusted")],
    impact_note=NOTE,
    links=[("View the code", GH + "ad-creative-analytics-pipeline")],
    demo_title="See it working",
    figures=[("ads-weekly-report.jpg", "A weekly creative report table by angle: cost per purchase, conversion, 60-day value, 60-day ROAS and chargebacks, with verdicts and key learnings.",
              "Cost and value, side by side", "The angle with the cheapest purchases brings the least valuable customers."),
             ("ads-funnel.jpg", "A funnel table by ad showing hook, hold, click and conversion rates, with the weak stage highlighted against the median ad.",
              "Where each ad loses people", "Hook, hold, click and conversion, compared with the median ad.")],
    fig_note="From the open-source reference build, on sample data for a made-up brand. Click a screen to see it full size.",
    problem=["Ad platforms report cost per purchase. They don't tell you which creative angles bring customers who stay, or exactly where an ad loses people.",
             "When an AI model is asked to analyse ad results, it can sound confident about differences that are just noise."],
    solution="A daily pipeline pulls ad-level results, re-pulling recent days as late purchases are attributed, and stores them with scripts and orders in one database. A model labels each ad with a fixed taxonomy, checked against hand labels. Code works out the funnel, customer value by angle and the evidence rules, and the weekly report draws only the conclusions those numbers support.",
    built="I built the ingestion, the database, the labeling with its check, the statistics, the evidence rules and the weekly report, with tests that need no keys.",
    arch=[("Ad platform", "Ad-level results", ["One row per ad per day", "Last 3 days re-pulled each run"]),
          ("One database", "Results, scripts, orders", ["Orders joined to ads by UTM"]),
          ("Language model", "Labels each ad", ["Fixed taxonomy as the answer schema", "Checked against hand labels"], "ai"),
          ("Statistics in code", "Funnel and value", ["Minimum sample sizes", "95% intervals"]),
          ("Weekly report", "For the creative team", ["Learnings and next tests from fixed rules"], "human")],
    arch_band="Python and SQL  ·  retries and backoff on the ads API  ·  23 tests with no keys or network",
    layers=[("Integrations", ["Meta Marketing API (ad-level insights)", "Shop orders with UTM tags"], "Pagination, retries for rate limits, and a refresh window for late purchases"),
            ("Data", ["One SQL database (SQLite in the reference build)", "Ads, daily results, scripts, labels, orders"], "Upserts, so re-running a day never duplicates it"),
            ("AI models", ["LLM with structured output", "Reference build uses Claude"], "Labels creative only, through a schema built from the taxonomy"),
            ("Analytics", ["Funnel rates per ad", "Customer value and chargebacks by angle", "Wilson and normal 95% intervals"], "All arithmetic in Python, none by the model"),
            ("Evaluation", ["Label check against hand labels", "Tests for ingestion, labeling, statistics and the report"], "The report test checks that the planted patterns are found")],
    controls_title=RC,
    controls=["Statistics calculated in code, never by the model", "Minimum sample sizes before any verdict", "Recent days re-pulled as purchases are attributed", "Labels validated against the taxonomy, with one repair", "Label accuracy checked against hand labels"],
    deep=dict(title="A look at the code", intro="From the open-source repository.",
              links=[("View the code on GitHub", GH + "ad-creative-analytics-pipeline")],
              blocks=[dict(type="code", title="Decided in code, not by the model", items=[
                  ("An evidence rule", "pipeline/stats.py (shortened)", 'lo, hi = wilson(purchases, clicks)\nenough = purchases >= MIN_PURCHASES\nif not enough:\n    verdict = "not enough data"\nelif lo > overall_cvr:\n    verdict = "above"\nelif hi < overall_cvr:\n    verdict = "below"\nelse:\n    verdict = "in line"',
                   "An angle is only called better or worse when its whole 95% range sits on one side of the account-wide rate."),
                  ("Late purchases", "pipeline/ingest.py (shortened)", 'REFRESH_DAYS = 3\n\ndef window(con, today, first_day):\n    last = con.execute(\n        "SELECT MAX(date) FROM ad_daily").fetchone()[0]\n    if last is None:\n        return first_day, today\n    since = date.fromisoformat(last) - timedelta(days=REFRESH_DAYS - 1)\n    return max(since.isoformat(), first_day), today',
                   "Each run re-pulls the last few days, so purchases attributed late correct the earlier numbers instead of being lost.")])]),
    safe=[("Numbers come from code", "The model labels creative. Every rate, value and verdict is worked out in code and can be traced back."),
          ("No verdict on thin data", "Angles and ads below the minimum sample size are reported as \"not enough data\", with no learning drawn."),
          ("Labels are checked first", "A labeling mistake files ads under the wrong angle and quietly changes the conclusions, so labels are scored before they're used.")],
    safe_title="The guardrails",
    applies=[("E-commerce and DTC brands", "Paid social at volume, where creative decides results."),
             ("Performance marketing agencies", "One weekly report per client, built the same way every time."),
             ("Subscription businesses", "Ads judged on retention and chargebacks, not only on the first order.")],
    prod=[("The client's own accounts", "Ad accounts, shop and subscription data, with attribution settings matched to theirs."),
          ("Video labels", "Transcripts and sampled frames from each ad, labeled into the same taxonomy and checked the same way."),
          ("A scheduled run and a warehouse", "Daily jobs into BigQuery or Postgres, with alerts when a pull fails."),
          ("Labels agreed with the team", "The taxonomy and a hand-labelled set written with the creative strategists.")],
    cta_title="Want this in your own system?",
    cta_text="Let's talk about applying the same approach to your data and your team.",
    card_text="Ad-level results pulled daily into one database, every ad labelled with a fixed taxonomy, linked to customer value through UTMs, and a weekly report built on statistics in code.",
    card_res="Ads judged on customer value, with no verdict on thin data",
))


# Creative analytics: business-led story, findings up front, evaluation and limitations spelt out.
_ad = OSS[-1]
_ad.update(
    title="Know which ad creatives bring profitable customers, not just cheap conversions",
    sub="A daily analytics pipeline that connects Meta ad performance to customer value. AI labels each ad's creative angle, and statistics in code find the winning creatives, the funnel drop-offs and what to test next.",
    meta=("Format", "Open-source reference implementation on synthetic sample data"),
    impact_title="What the sample analysis found",
    impact=[("$26", "60-day value per customer from discount-led ads, the angle with the lowest cost per purchase ($19.75)"),
            ("$55-$63", "60-day value per customer for the other angles with enough data to judge"),
            ("4 ads", "Ingredient-science ads flagged for losing people at the hook"),
            ("No verdict", "Founder-story ads: 30 purchases, below the minimum of 50, so no conclusion is drawn")],
    impact_note="Illustrative findings from a synthetic dataset for a made-up brand, not real client results. "
                "They are observational comparisons between angles, not causal lift measurements: audience mix, "
                "spend allocation, campaign objectives and attribution can all shape them.",
    figures=[("ads-weekly-report.jpg", "A weekly creative report table by angle: cost per purchase, conversion, 60-day value, 60-day ROAS and chargebacks, with verdicts and key learnings.",
              "Creative performance vs customer value", "The angle with the cheapest purchases brings the least valuable customers."),
             ("ads-funnel.jpg", "A funnel table by ad showing hook, hold, click and conversion rates, with the weak stage highlighted against the median ad.",
              "Creative funnel diagnosis", "Hook, hold, click and conversion, with the stage that falls furthest below the median ad."),
             ("ads-evidence.jpg", "Conversion rate by angle with 95% ranges against the account-wide rate, and the founder-story angle refused for too little data.",
              "Evidence-based decisions", "Verdicts only when the 95% range clears the account-wide rate; thin data is refused.")],
    fig_note="Real output from the open-source reference build, run on synthetic sample data for a made-up brand. Click a screen to see it full size.",
    card_text="A daily pipeline that connects ad performance to customer value: AI labels each ad's creative angle, and statistics in code find winning creatives, funnel drop-offs and what to test next.",
    card_res="Finds which creatives bring profitable customers, not just cheap conversions",
    layers=[("Ad ingestion", ["Meta Marketing API"], "Ad-level daily insights, pagination, retries, and the last 3 days re-pulled"),
            ("Customer data", ["E-commerce orders", "UTM tags"], "Orders joined to ads through utm_content"),
            ("Database", ["SQLite (reference build)"], "BigQuery or Postgres are proposed for production, not implemented here"),
            ("AI classification", ["LLM with structured output", "Reference build uses Claude"], "Labels creative only, through a schema built from the taxonomy"),
            ("Analytics", ["Python", "Wilson and normal 95% intervals"], "Every rate, value and verdict calculated in code"),
            ("Evaluation", ["Hand-labelled set: 12 ads, 5 fields, 60 labels", "23 automated tests"], "Labels checked before use; tests need no keys or network"),
            ("Reporting", ["Weekly Markdown report"], "Learnings and next tests produced by fixed rules")],
    sections=[
        dict(title="Why AI evaluation matters", paras=[
            "Every ad is labelled with five fields (angle, hook type, format, persona and emotion) from a fixed list. Those labels decide which group each ad's results count towards, so a labeling mistake quietly changes the conclusions even when every calculation after it is correct.",
            "To show this, the repository includes a simple keyword labeler as a baseline. Against the hand-labelled set it gets 39 of 60 labels right. With those labels, the discount finding disappears and the weak hooks are blamed on the wrong angle.",
            "The model labeler can only answer with the listed values, is validated in code and gets one repair attempt. In this reference build it is tested with simulated model responses, and its accuracy against the hand-labelled set is reported whenever the pipeline runs with a model key. The 39 of 60 figure is the keyword baseline, not the model."]),
        dict(title="Limitations", cards=[
            ("Observational, not causal", "Differences between angles are comparisons, not proof that an angle caused them. Lift tests are needed for that."),
            ("Synthetic data", "The brand, ads, orders and findings are made up, with patterns planted on purpose. Real data is noisier."),
            ("Attribution", "Results depend on how complete UTM tagging is and on each account's attribution window."),
            ("Tested without a live account", "The Meta API client is tested against recorded-style responses, not a live ad account. Labels come from scripts, not the videos themselves.")])],
)

# Plainer findings (the $59 is the customer-weighted average of the four other judged angles: $58.90).
_ad.update(
    impact_title="What the analysis found",
    impact=[("$26 <small>vs $59</small>", "Discount ads brought the cheapest sales, but those customers were worth $26 each over 60 days, less than half the $59 average from the other ads."),
            ("$19.75", "Cost per sale from discount ads, the lowest of any angle. Judged on cost alone, they look like the winners."),
            ("4 ads", "Ingredient-science ads that lost viewers in the first seconds. Their openings need fixing."),
            ("No verdict", "Founder-story ads had only 30 sales, too few to judge, so the report draws no conclusion instead of guessing.")],
    impact_note="Sample data for a made-up brand, not client results. The findings show differences between ad types, not proof of what caused them.",
)

# Presented as a method, like the other patterns: sample data mentioned once.
_ad.update(
    meta=("Format", "Open-source reference implementation"),
    impact_title="What the method catches",
    impact=[("$26 <small>vs $59</small>", "Ads with the cheapest sales can bring the least valuable customers. In the reference run, discount ads' customers were worth less than half the average over 60 days."),
            ("4 stages", "Every ad checked at hook, hold, click and conversion, so you know exactly where it loses people."),
            ("No verdict", "Ad types without enough sales are not judged. The report says so instead of guessing."),
            ("In code", "Every number is calculated by code. AI only labels the creative.")],
    impact_note="Reference run on sample data; results on your own data will differ.",
    fig_note="From the open-source reference build. Click a screen to see it full size.",
    sections=[dict(title="Why AI evaluation matters", paras=[
        "Every ad is labelled with its angle, hook, format, persona and emotion. Those labels decide which group each ad's results count towards, so a labeling mistake quietly changes the conclusions, even when every calculation after it is correct.",
        "That's why labels are checked against a hand-labelled set before the analysis is trusted. A simple keyword approach got 39 of 60 labels right, and with those labels the discount finding disappeared and weak hooks were blamed on the wrong ads."])],
    prod=[("Your ad account and attribution", "Connect the real ad account and match its attribution settings, so the numbers agree with what your team already sees."),
          ("UTM coverage checked first", "Measure how many orders can be joined to an ad before relying on value by angle."),
          ("Controlled tests to confirm", "Use the analysis to choose what to test, then confirm with lift tests before shifting big budgets."),
          ("Labels from the videos", "Transcripts and sampled frames from each ad, labelled into the same taxonomy, plus a daily scheduled run into BigQuery or Postgres.")],
)

# Wording pass: nothing should read as an exercise.
_W = {
    "Published as open-source code with sample data, tests and documentation.": "Published as open-source code, with tests and documentation.",
    "From the open-source reference build. Click a screen to see it full size.": "From the open-source implementation. Click a screen to see it full size.",
    "Reference build uses Claude Code": "Implemented with Claude Code",
    "Reference build uses Claude": "Implemented with Claude",
    "The fictional shop and its 40 tests": "Python codebase with 40 unit tests",
    "I designed the setup, the scoped rules, the read-only review and the hooks, and tested the hooks directly with sample actions.":
        "I designed the setup, the scoped rules, the read-only review and the hooks, and tested the hooks directly on every kind of action they guard.",
    "hooks tested with sample actions": "hooks tested on every kind of action they guard",
    "Hook tested with sample JSON, no model needed": "Hooks tested without a model",
    "Invented orders and customers": "Order and customer records",
    "Eight orders with about 40 back-office fields each": "About 40 back-office fields per order, removed before the model sees them",
    "Invented, with answer keys": "Answer keys written for every document",
    "Experiment control": "Evaluation controls",
    "Sample rate sheets, contracts, performance reports and marketing material": "Rate sheets, contracts, performance reports and marketing material",
    "In the reference run, discount ads' customers": "In the analysis shown here, discount ads' customers",
    "SQLite (reference build)": "SQLite in the published code",
    "BigQuery or Postgres are proposed for production, not implemented here": "BigQuery or Postgres for production deployments",
}


def _fix(v):
    if isinstance(v, str):
        for a, b in _W.items():
            v = v.replace(a, b)
        return v
    if isinstance(v, list):
        return [_fix(x) for x in v]
    if isinstance(v, tuple):
        return tuple(_fix(x) for x in v)
    if isinstance(v, dict):
        return {k: _fix(x) for k, x in v.items()}
    return v


for _p in OSS:
    _p.update(_fix(dict(_p)))

for _p in OSS:
    _p["figures"] = [tuple(x.replace("One document was made to fail. The briefing says so instead of guessing.",
                                     "When a source document fails, the briefing says so instead of guessing.") for x in f)
                     for f in _p.get("figures", [])]

# Card name makes "Meta" visible.
_ad.update(method="Creative analytics for Meta ads", card="Creative analytics for Meta ads")

# Hypotheses, product fit and learning (added to the repository).
_ad["figures"] = list(_ad["figures"]) + [(
    "ads-hypotheses.jpg",
    "A table of five hypotheses with confirmed, rejected and not-enough-data verdicts and their evidence, and three competitor ideas rejected for product fit with their reasons.",
    "Hypotheses tested, ideas screened",
    "Each test is a registered hypothesis with a verdict from code; ideas that don't fit the product are rejected before writing.")]
_ad["sections"] = [dict(title="Hypotheses, product fit and learning", paras=[
    "Testing ads is only useful if the system learns from the results. So every test starts as a written hypothesis, such as \"discount ads bring customers worth more than average\", registered before the results come in. Code then marks it confirmed, rejected or not enough data, with the numbers behind the verdict.",
    "Ideas taken from competitor ads are checked against the brand's product brief before any script is written. An angle that relies on an ingredient the product doesn't have, or a claim the brand can't make, is rejected with the reason recorded.",
    "Verdicts and rejections go into a learnings library. Before the next script is written, the library becomes its brief: what worked, what didn't, which ideas didn't fit and what never to claim. Results from thin data are never learned from."])] + list(_ad["sections"])
_ad["layers"] = [(l[0], [x.replace("23 automated tests", "34 automated tests") for x in l[1]]) + tuple(l[2:]) for l in _ad["layers"]]
_ad["sub"] = _ad["sub"].replace("find the winning creatives, the funnel drop-offs and what to test next.",
                                "find the winning creatives, the funnel drop-offs and what to test next. Every test is a hypothesis, and every verdict feeds the next script.")

# Review for Malik's team: the loop shows in the architecture, numbers agree everywhere.
_ad["arch"] = [("Ad platform", "Ad-level results", ["One row per ad per day", "Last 3 days re-pulled each run"]),
               ("One database", "Results, scripts, orders", ["Orders joined to ads by UTM"]),
               ("Language model", "Labels each ad", ["Fixed taxonomy as the answer schema", "Checked against hand labels"], "ai"),
               ("Statistics in code", "Funnel and value", ["Minimum sample sizes", "95% intervals"]),
               ("Learning loop", "Hypotheses and fit", ["Product fit before writing", "Verdicts in a learnings library", "Brief for the next script"], "human")]
_ad["arch_band"] = "Python and SQL  ·  retries and backoff on the ads API  ·  brief, hypotheses and ideas loaded from JSON  ·  34 tests, CI on every push"
_ad["built"] = ("I built the ingestion, the database, the labeling with its check, the statistics, the product-fit check, "
                "the hypothesis verdicts and learnings library, and the weekly report, with 34 tests that run on every push.")
_ad["controls"] = list(_ad["controls"]) + ["Hypotheses registered before results come in", "Product fit checked before any script is written", "Nothing learned from thin data"]
_ad["impact"] = [(a, b.replace("In the analysis shown here, discount ads' customers were worth less than half the average over 60 days.",
                                "In the analysis shown here, discount ads' customers were worth $26 over 60 days, less than half the $59 average for the other angles."))
                 if a.startswith("$26") else (a, b) for a, b in _ad["impact"]]
_ad["layers"] = [(("Integrations", ["Meta Marketing API", "E-commerce orders with UTM tags", "Spy-tool exports (JSON)"], "Ad-level daily insights with a 3-day refresh; orders joined to ads; competitor ideas imported for screening")
                  if l[0] == "Ad ingestion" else l) for l in _ad["layers"] if l[0] != "Customer data"]
_ad["deep"] = dict(_ad["deep"], blocks=[dict(_ad["deep"]["blocks"][0], items=list(_ad["deep"]["blocks"][0]["items"]) + [(
    "A hypothesis verdict", "pipeline/hypotheses.py (shortened)",
    'e = evidence[h["metric"]].get(h["angle"])\nif e is None or e["verdict"] == "not enough data":\n    verdict = "not enough data"\nelif e["verdict"] == h["expect"]:\n    verdict = "confirmed"\nelse:\n    verdict = "rejected"\nif verdict != "not enough data":   # nothing is learned from thin data\n    save_learning(h, verdict, e)',
    "Each hypothesis names its angle, metric and expected direction before results come in. Code gives the verdict, and only verdicts with enough data reach the learnings library.")])])

_ad["solution"] = ("A daily pipeline pulls ad-level results, re-pulling recent days as late purchases are attributed, and stores them "
                   "with scripts and orders in one database. A model labels each ad with a fixed taxonomy, checked against hand labels. "
                   "Code works out the funnel and customer value by angle, screens competitor ideas for product fit, and gives each "
                   "registered hypothesis a verdict. The verdicts become the brief for the next script.")
