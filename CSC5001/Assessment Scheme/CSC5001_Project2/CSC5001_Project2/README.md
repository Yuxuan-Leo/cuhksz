# CSC5001 Coding Project 2

    CSC5001_Project2_System_Design.pdf     the brief
    CSC5001_Project2_Report_Template.tex   report template, to be filled in
    CSC5001_Project2_Report_Template.pdf   the same, compiled
    cost.py                                the cost model, complete
    baselines.py                           the four standard methods, four TODO lines
    solver.py                              your planner, to be written
    run.py                                 prices every method on every session
    data/                                  the five sessions

## Running it

Python 3 only, nothing to install.

    python run.py

For each session the table gives the cost in basis points, whether the plan is legal, the running
time in seconds and the memory in kilobytes. Before the TODO lines are filled in, every method is
reported as illegal rather than priced.

## What to do

Fill the four TODO lines in `baselines.py`, then write `plan(sess, sc)` in `solver.py` as a dynamic
program. The brief gives the cost model, the four standard methods, a worked example to check your
program against, and what the report has to contain.
