# Your task

> Production alerts show p95 latency spiking past 250 ms, duplicate alerts for
> the same object, and containers getting OOM-killed every few hours. One
> customer also says some alerts never arrived. All unit tests pass.
>
> Diagnose it, fix it, and prove the fix holds under concurrent load.

You have this repo and `incident.log`. Load is 8 cameras at 25 events/s each.

This is the first part of a 60-minute coding session. Expect the requirements to change.

**Rules**

- Use any AI tools you like, the way you normally work. Share your whole screen,
  including your prompts.
- We are the product owner and the on-call engineer. Ask us anything.
- Reproduce the problems before you change production code.
- Keep `Pipeline(model, sink, clock)`, `start()`, `stop()` and `submit(event)`
  working as they are, and don't change `service/model.py`. We run our own checks
  against them at the end.
- Commit as you go.

For the last 15 minutes the AI tools are closed.
