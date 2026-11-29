# Hotspots and change coupling

Use this in step 2 when the user did not name an area. Version control remembers where the work happens; the code alone does not. Treat every number here as a lead, not a verdict: read the code before a file becomes a candidate.

## 1. Change frequency

Count how often each file appears in the history and sort:

```sh
git log --format=format: --name-only | grep -v '^$' | sort | uniq -c | sort -rn | head -20
```

Most files sit in a long tail that is rarely touched. A small set attracts most commits. Drop files that are not code (change logs, lock files, generated files) and files that no longer exist.

## 2. Hotspots

A **hotspot** is complicated code that changes often. Combine the two dimensions:

- **Change frequency**: the commit count from step 1, as the proxy for how often people pay to work there.
- **Size**: lines of code per file (`wc -l`, or `cloc` if it is installed), as a rough, language-neutral proxy for complexity.

Rank by both. A large file that never changes is not a hotspot; a small file that changes often is cheap to work in.

For a large hotspot, go one level down: count which functions the diffs touch most (an **X-ray**). A 2,000-line file is too big to act on; the 200 lines inside it that keep changing are not.

When you have time, look at the **trend**: did the hotspot's size or indentation depth grow over its recent revisions? Read the trend, not the absolute number.

## 3. Change coupling

**Change coupling** means two files keep changing in the same commits. It is invisible in the code. Find it from history:

```python
import collections, itertools, subprocess

log = subprocess.run(
    ["git", "log", "--since=12 months ago", "--format=%x00", "--name-only"],
    capture_output=True, text=True, check=True,
).stdout
commits = [set(filter(None, c.splitlines())) for c in log.split("\x00")]
commits = [c for c in commits if 1 < len(c) <= 30]  # skip one-file and bulk commits
touched = collections.Counter(f for c in commits for f in c)
pairs = collections.Counter(p for c in commits for p in itertools.combinations(sorted(c), 2))
for (a, b), together in pairs.most_common(50):
    share = together / min(touched[a], touched[b])
    if together >= 5 and share >= 0.5:
        print(f"{together:4} {share:4.0%}  {a}  <->  {b}")
```

A published starting point is: changed together in at least 20 commits, and in at least half of the commits to either file. Lower the count for a small history and say so in the report.

Then sort the pairs by **surprise**:

- **Expected**: a test and the code it tests; an interface and its implementations. Not a candidate.
- **Surprising**: two files with no dependency between them in the code, or two files in unrelated areas. Look for duplicated knowledge: copied code, repeated test data, repeated assertions, or a rule that lives in two places.

Copied code matters when the copies keep changing together. A copy that evolves in its own direction is not a problem.

## 4. Read the tests first

The length of a test's setup often tracks how hard the code under test is to read. In a hotspot, open the tests before the implementation. Tests that change together point at a missing abstraction in the tests, in the code, or both.

## 5. Limits

- Code that the team has stopped touching on purpose will not show up as a hotspot. If the user says such code exists, ask whether it is in scope.
- A rename or a moved folder splits one file's history in two. Check `git log --follow` for the top candidates.
- Record every number with the command that produced it and the date range, so the user can rerun it.
