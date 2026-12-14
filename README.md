# Toad fence

Practice repository for the exercise "Debugging functions" (Day 3) of the course
*A Primer in Scientific Programming*.

## What the program does

In spring, common toads cross a road on their way to the pond where they spawn.
A fence along the road stops them, and they fall into buckets. Every morning,
volunteers empty the buckets, count the toads and carry them across the road.

`toad_fence.py` holds the counts of 10 nights for two sections of the fence and
prints a short report for each section:

- the total number of toads
- the busiest night (the night with the most toads)
- the mean number of toads per night

## How to run it

Open the folder in VS Code, open `toad_fence.py` and click the Run button.
Or in the terminal:

```
python3 toad_fence.py
```

(On Windows: `python toad_fence.py`)

## Careful

The program has **three bugs**. Find them with the debugger in VS Code,
fix them one by one and commit each fix.
