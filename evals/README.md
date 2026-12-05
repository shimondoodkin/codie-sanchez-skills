# Evals

`fictional-deal/` is a synthetic acquisition scenario (a pool-service route business with generous add-backs, a concentration risk and a short lease) with LLM grading criteria. Every name and number in it is invented test data.

Run it with the Claude Code plugin evaluator from the repository root, for example:

```sh
claude plugin eval . --eval-dir evals --runs 1 --no-publish
```

Flags vary between Claude Code versions; check `claude plugin eval --help`. A passing run shows the skills keep unknowns unknown, challenge add-backs and stay inside the advice boundary. It does not show that any valuation is correct for a real business.
