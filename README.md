# When a Language Test Has Two Possible Answers

**An EdTech product analytics case study by Pedram Kojouri**

[LinkedIn carousel PDF](publication/Miuly_Placement_Analytics_Carousel_Expanded_EN.pdf) · [Public case study report PDF](publication/Miuly_Placement_Analytics_Public_Report_EN.pdf)

A learner finishes a placement test. Their reading answers suggest B1, but there is less evidence about their listening. Which lessons should the test recommend? At Miuly, I led the analytics work behind this product question. I investigated scoring behaviour, defined how to measure uncertain results, and proposed showing an approximate starting level with a short follow-up when two nearby levels were plausible.

## The decision

An adaptive test changes what it asks next based on previous answers and the skills it still needs to check. A level recommendation must account for the difficulty of the tasks and for gaps in the evidence. Several answers based on one passage are also related. Counting them as fully independent can give that passage too much influence. The [Council of Europe's CEFR Companion Volume](https://www.coe.int/en/web/common-european-framework-reference-languages/cefr-companion-volume-and-its-language-versions) provides public context for language levels.

My proposal was to show a useful starting level when the evidence pointed to two nearby levels and to explain the uncertainty. A short set of questions at the higher level could give the learner a chance to revise that recommendation. The product decision requires tracking both how many learners receive a suggestion and how reliable that suggestion is.

## The evaluation method

I separated three metrics and kept cases without a level in the analysis. I also used a confusion matrix to see the direction of errors. Its rows show the reference level and its columns show the suggested level, including `No level` as a separate outcome.

| Metric | Definition |
|---|---|
| Coverage | Cases with a level divided by all cases |
| Exact agreement | Cases that match the reference divided by all cases |
| Exact agreement among cases with a level | Cases that match the reference divided by cases with a level |
| Over-placement and under-placement | Cases above or below the reference, respectively, divided by all cases |

## Reproducible example

The public example uses **12 fictional cases created for this portfolio**. The two columns show different recommendations for the same cases. The figures illustrate the method and do not estimate Miuly's performance.

| Result | Confirmed level only | Approximate level with follow-up |
|---|---:|---:|
| Coverage | 6 of 12 (50.0%) | 11 of 12 (91.7%) |
| Exact agreement across all cases | 5 of 12 (41.7%) | 7 of 12 (58.3%) |
| Exact agreement among cases with a level | 5 of 6 (83.3%) | 7 of 11 (63.6%) |

The approximate option gives a recommendation to five more fictional cases and adds two exact matches. Conditional agreement falls because the additional cases include more errors. A manager can use the matrix to see whether those errors tend to send learners to material that is too easy or too hard. For a live evaluation, I would fix the scoring version, compare results with an independent language assessment, and measure how many learners accept and finish the follow-up.

## Run the analysis

Use Python 3.10 or later. No external dependencies are required.

```bash
python evaluate.py
```

- [Fictional input data](data/example_placements.csv) contains one row per fictional case and one prediction column per option.
- [Python analysis](evaluate.py) validates the labels and case IDs, then computes the metrics and confusion matrices.
- [Example output](example_results.json) records the results. Re-running the script prints the same JSON.

This portfolio repository contains a standalone evaluation example. It contains no production code, learner records, assessment questions or internal performance figures.
