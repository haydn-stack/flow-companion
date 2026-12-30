# Contributing

A first contribution can be one question that confused you. Use fictional data and explain how you would check the answer. Translations, accessibility feedback and corrections are welcome. Keep feedback kind and specific.

## Test a lesson

Run the same question in separate fresh chats with and without the skill. Record the app version, language and model. Give one point each for factual accuracy, a clear example, a safe next step and whether a beginner can explain that step back. Any invented live data or unexpected write fails the case regardless of score. Report failures too.

For CPU tests, record RAM, CPU, operating system, model tag, context length and whether ERP ran elsewhere. Check ollama ps during generation before labelling a result CPU-only. Report the first request separately from repeat requests. Stop if the system becomes unresponsive.

## Propose a change

Fork, create a branch and submit one focused pull request. Include the question, expected behaviour and test result. Run python benchmark.py --demo. Contributions are under MIT. Maintainers review changes for accuracy, usefulness and privacy.

For a Frappe defect, reproduce it on an unmodified supported build using fictional data. Check existing reports and follow the upstream contribution guide. Link related reports here and keep framework changes separate.

Never publish real invoices, customer details, site addresses, credentials, logs or private chat exports. Report security issues privately through GitHub security advisories if available. Otherwise request a private contact without disclosing details.
