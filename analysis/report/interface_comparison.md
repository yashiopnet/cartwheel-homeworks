# Review interface comparison (HW4 Part A)

I built my review app under `analysis/review_app/`, adapted from the reference
interface (`analysis/server.py` + `analysis/ui/index.html`).

## One design I retained from the reference
The three-view layout — **content**, **map**, and **progress** — and the
free-text inline annotation model: select the failing text, type a short note,
and the note appears as a margin note aligned to the highlight. Free-text notes
(no dropdowns or quality labels) is exactly what open coding needs, so I kept it.

## One design I changed after inspecting my traces
Two problems I hit reviewing raw traces in the standard Langfuse view:
1. a tool's **result** was shown far from the **reply** that used it, so I had to
   scroll back and forth to check whether the reply matched the tool output; and
2. a **multi-turn** conversation was split into **separate traces** (Cartwheel
   records one trace per turn), so a follow-up turn appeared with no view of the
   earlier turn's tool calls.

Fixes in my app:
- The sample data is **grouped by session** (`cartwheel.scenario_id`): all turns
  of a conversation are combined, in chronological order, into one reviewable
  thread. A follow-up turn is never shown in isolation.
- Each **tool call is rendered together with its tool result** in one container,
  inside the conversation, so the reply and the data it relied on are read together.

## One limitation remaining
The **map view** (2D cluster scatter) is not populated — I have not computed a
projection/clustering of the 250 traces, so `graph.json` is empty. Breadth
coverage therefore comes from agent-pushed sample batches and the sample manifest,
not from clicking around the scatter map. Computing the projection is a follow-up.
