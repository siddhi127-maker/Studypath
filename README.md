# StudyPath

A personal study planner (Python) that breaks a syllabus into a day-wise revision
schedule. Topics are weighted by **difficulty** and **importance** so the plan
tells you what to revise first, not just what's left.

## Features
- Define topics with a difficulty and importance score
- Automatic weighting: `weight = difficulty * 0.6 + importance * 0.4`
- Distributes topics across however many days you have before an exam
- Prints a ranked "revise this first" list

## How to run
```bash
python studypath.py
```
You'll be prompted for the number of days available — the schedule is generated
from a sample syllabus that you can edit directly in `sample_syllabus()`.

## Next steps (future AI direction)
This is currently rule-based weighting. A natural next step (tied to learning AI)
is to replace the fixed weight formula with a model that learns from actual quiz/
test performance to predict which topics need more revision time.

## Author
Siddhi Patel
