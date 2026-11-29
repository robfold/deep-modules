# HTML report

The survey ends in one self-contained HTML file. It opens offline: no CDN, no external scripts, no external fonts. Styles live in one inline `<style>` block. Diagrams are inline SVG or plain HTML boxes.

## Where it goes

1. Resolve the temp directory: `$TMPDIR`, else `/tmp`; `%TEMP%` on Windows.
2. Write `<tmpdir>/architecture-survey-<timestamp>.html`. A new file for each run.
3. Open it (`open` on macOS, `xdg-open` on Linux, `start` on Windows) and print the absolute path.

Never write the report into the repository.

## Scaffold

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Architecture survey: {{repository}}</title>
  <style>
    body { margin: 0; font: 15px/1.5 system-ui, sans-serif; color: #1f2937; background: #fafaf9; }
    main { max-width: 64rem; margin: 0 auto; padding: 3rem 1.5rem; }
    article { background: #fff; border: 1px solid #e5e7eb; border-radius: 8px; padding: 1.5rem; margin: 2rem 0; }
    .pair { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; }
    .badge { display: inline-block; font-size: 12px; padding: 2px 8px; border-radius: 999px; }
    .strong { background: #d1fae5; } .explore { background: #fef3c7; } .speculative { background: #e5e7eb; }
    .label { font-size: 11px; text-transform: uppercase; letter-spacing: .08em; }
    .seam { stroke-dasharray: 4 4; } .leak { stroke: #dc2626; }
    code, .files { font-family: ui-monospace, monospace; font-size: 13px; }
  </style>
</head>
<body>
  <main>
    <header><!-- repository, date, legend --></header>
    <section id="candidates"><!-- one <article> per candidate --></section>
    <section id="top"><!-- top recommendation --></section>
  </main>
</body>
</html>
```

## Header

Repository name, date, the scope you scanned (the named area, or the history window used for hotspots), and a legend: solid box = module, dashed line = seam, red line = leak, thick dark box = deep module. No introduction paragraph.

## Candidate card

Each candidate is one `<article>` with:

- **Title** that names the deepening: "Merge the order intake modules", not "Refactor orders".
- **Badges**: strength (`Strong`, `Worth exploring`, `Speculative`) and dependency category (`in-process`, `local stand-in`, `remote but owned`, `third party`).
- **Files**: a monospace list.
- **Before / after diagram**: two columns, side by side, about 320px tall.
- **Problem**: one sentence.
- **Solution**: one sentence.
- **Wins**: bullets of six words or fewer, in vocabulary terms. "Locality: pricing bugs in one module." Not "cleaner code".
- **History**: commit count and size for the hotspot, and the coupling share for any surprising pair, each with the command and date range that produced it (see [hotspots.md](hotspots.md)).
- **Evidence**: three short lists: confirmed facts, inferences, unknowns. Every fact cites a file, a commit, or a test.
- **Decision-record note** if the candidate conflicts with an existing record: one line on why it is worth reopening.

If a diagram needs a paragraph to be understood, redraw the diagram.

## Diagram patterns

Pick the pattern that fits the candidate. Vary them across cards.

- **Boxes and arrows** for call flow and dependencies. Modules as boxes, calls as SVG lines, leaks in red. After: one thick box with the old modules faded inside.
- **Cross-section** for layered pass-throughs. Before: several thin bands a call passes through. After: one thick band named for the merged responsibility.
- **Mass diagram** for an interface as wide as its implementation. Two rectangles per module. Before: the interface rectangle is nearly as tall as the implementation rectangle. After: short interface, tall implementation.
- **Call-graph collapse** for scattered helpers. Before: nested boxes for the call tree. After: the same tree inside one box, faded.

## Top recommendation

One card: the candidate to tackle first, one sentence on why, citing its strongest evidence, and an anchor link to its card.

## Words

Use exactly: module, interface, implementation, depth, deep, shallow, seam, adapter, leverage, locality. Do not substitute component, service, unit, API, signature, boundary, layer, or wrapper. Use `GLOSSARY.md` terms for domain names when the file exists. No hedging openers.

## Check before opening

- The file is in the temp directory, not the repository.
- No `src` or `href` points outside the file, except in-page anchors.
- Every candidate has files, a deletion-test result, a history line, and an evidence section.
- The report names code, not the people who wrote it.
- Strength labels match the rules in the skill.
