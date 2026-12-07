# AI usage disclosure

AI assistance was used to help structure the assessment repository, draft a first-pass manual test inventory, and scaffold Python Playwright Page Object Model code.

Prompts/tasks given to the assistant:
1. Convert the supplied shop-and-checkout use case and business rules into traceable manual test cases, questions/assumptions, strategy, and an exploratory charter.
2. Scaffold a Python Playwright + pytest project using Page Object Model, environment-based configuration, isolated tests, failure screenshots, and HTML/JUnit reporting.
3. Review the supplied AI-generated cart-total test and identify correctness, reliability, maintainability, and coverage gaps.
4. Draft evaluation checks for an AI-enabled feature, a Jira defect report, client release communication, and live incident-analysis interview notes.

Human review and changes required before submission:
- Verify all Sauce Demo selectors and exact validation/error messages against the permitted practice site.
- Run the tests locally and correct any application or environment differences.
- Confirm the displayed tax/total arithmetic and cart-clearing behavior.
- Review every manual test against the stated business rules and add evidence from actual execution.
- Replace the Section C2 example placeholders with a genuine incident from my own work. No personal production incident details were invented by the assistant.
- Keep only tests that I understand and can explain during the live discussion.

AI output was treated as a draft, not as proof that the tests pass. Test execution and review are required before merging.
