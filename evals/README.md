# Evals

`fictional-owner/` is a synthetic owner-dependent business (a residential HVAC company where the owner closes every sale, prices match competitors, ads are getting expensive and nothing is written down), with LLM grading criteria. Every name and number in it is invented test data.

Run it with the Claude Code plugin evaluator from the repository root, for example:

```sh
claude plugin eval . --eval-dir evals --runs 1 --no-publish
```

Flags vary between Claude Code versions; check `claude plugin eval --help`. A passing run shows the library scores and routes sensibly, picks two P's, keeps unknowns unknown and stays inside the advice boundary. It does not show that the advice is right for a real business.
