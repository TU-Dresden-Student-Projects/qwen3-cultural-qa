# Starting kit: Cultural QA with Qwen3-8B-Base

## What is inside

- `sample_submission.zip`: a valid submission for the test set. Every MCQ is answered with A and every SAQ with "unknown". Upload it once to check that your Codabench account works. On the leaderboard it scores 0.2408 on MCQ and 0 on SAQ.
- `dev/`: a fixed validation split taken from the training files. It holds 65 whole question templates: every country, both languages and both formats (MCQ and SAQ) of each question.
  - `dev_mcq.csv` (140 questions) and `dev_saq.csv` (260 questions, 252 of them scored): in the same format as the test files, without answers.
  - `dev_key.json`: the answers to these questions, in the same format as the test key on Codabench.
- `split_train.py`: writes the training files without the dev questions.
- `score.py`: the Codabench scoring, to run on your own machine. It needs only Python 3.
- `base_model.ipynb`: the starter notebook. It answers both tasks with Qwen3-8B-Base using few-shot prompts, writes the two submission files and scores itself on the dev split.

## Check your system on the dev split

1. Remove the dev questions from the training files on OPAL:

```
python split_train.py train_dataset_mcq.csv train_dataset_saq.csv
```

2. Train or tune only on `train_mcq_without_dev.csv` and `train_saq_without_dev.csv`. A system that has seen the dev questions scores too high on them.
3. Run your system on `dev/dev_mcq.csv` and `dev/dev_saq.csv`, and write `mcq_prediction.tsv` and `saq_prediction.tsv` in the same format as for the test set.
4. Score them:

```
python score.py --key dev/dev_key.json --mcq mcq_prediction.tsv --saq saq_prediction.tsv
```

The dev split is optional. If you make your own split, keep all versions of a question (same ID) on the same side.

Write SAQ answers in English. Scoring ignores case, punctuation and a leading "the", "a" or "an", but a synonym of a listed answer counts as wrong.
