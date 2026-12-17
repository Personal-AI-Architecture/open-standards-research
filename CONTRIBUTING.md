# Contributing

Search the [catalog](catalog.md) for aliases first. Copy a [template](templates/README.md) and use the [vocabulary](schema/vocabulary.json). Keep one file per stable ID in technologies. Use a separate use case for each decision. Preserve existing anchor mappings and historical evidence. Quote ISO review dates. Provide source objects with id, url and optional accessed date. Refer to those IDs in evidence. Link primary sources, describe direct observations separately and record conflicting evidence. Use [Polar](technologies/polar.md) as a syntax example.

Update related comparisons and link reports. For executed trials set report to a cited source ID and record outcome. Validation requires criteria and a passed outcome. Production evidence also needs deployment context. Never elevate status from a marketing claim. Keep private data out of public reports.

Choose a directory section using the [classification guide](methodology.md#directory-sections). Summarize the license scope and steward from the cited research. Add one concrete portability question. Use `pending` for unresolved cases and `Unknown` for missing facts. Keep the service separate from its SDK and preserve prior assessments. Changing a section does not change the research or adoption status.

Edit frontmatter and prose outside view markers. The generator owns directory.md, catalog.md, review.md, standards-and-frameworks.md, generated/catalog.json and marked sections. Use Python 3.12 from the root.

```sh
python -m pip install -r requirements.txt
python scripts/library.py build
python scripts/library.py check
python -m unittest discover -s tests
python scripts/library.py audit --days 180
```

Review generated changes and submit a pull request summarizing evidence, limitations and affected decisions. Preserve competing conclusions and link superseding records.
