# Use the data in Mixpanel or Amplitude

Eight of the 12 job ads I read name a product analytics tool, most often Mixpanel or Amplitude. This guide puts real behaviour into your own free project, so you can say in an interview: "I built these reports myself."

**Status:** the event file and the sender are tested. Nothing has been sent to a real project, and the menu names below come from the tools' own help pages, so a button may look a little different.

## Pick one tool

| | Mixpanel | Amplitude |
|---|---|---|
| Free plan (December 2026) | 1 million events a month | 2 million events a month |
| Card needed | No | No |
| This project uses | 88,115 events | 88,115 events |

Learn one well. The ideas are the same in both.

## Part 1. Send the events (20 minutes)

1. Create a free account and an empty project. This step is yours: read the terms and use your own email. Set the project's time zone to **UTC**.
2. Copy the key: in Mixpanel the **project token**, in Amplitude the **API key**. Both are in the project settings. Treat it like a password: never put it in a file or on GitHub.
3. Run `python run_all.py`. It writes `events.jsonl`, with dates moved to the last months, because the tools hide very old events.
4. Look before you send: `python mixpanel_amplitude/send_events.py mixpanel`
5. Send:
   ```
   $env:ANALYTICS_KEY = "your key"
   python mixpanel_amplitude/send_events.py mixpanel --send
   ```
   Write `amplitude` instead of `mixpanel` if you chose that one.

What the file holds: 1,901 learners of one course, ten weeks, seven kinds of events. Dates and hours are made up, and so is the "Course Started" event on day 0. Who came, on which day, for what, is real.

## Part 2. Build five reports (1 to 2 hours)

Check your numbers against `expected_in_the_tool.csv`.

**1. Trend.** Report type **Insights** (Mixpanel) or **Event Segmentation** (Amplitude). Event: `Opened Home Page`, count unique users, per week. Question: is use going up or down?

**2. Funnel.** Steps: `Course Started`, `Opened Lesson`, `Opened Quiz`, `Handed In Work`. Conversion window: 30 days. You should see 1,901, 1,569, 519 and 290 people. Write one sentence on the biggest drop. Then ask: is it a problem, or does the quiz simply open later in the course?

**3. Retention.** Start event `Course Started`, return event `Opened Home Page`, by week. Choose **On** (Mixpanel) or **Return On** (Amplitude), not "On or After". You should see about 68.5%, 67.5%, 76.5%. Then switch to "On or After" and explain to yourself why the numbers rise.

**4. Cohort.** Make a group of users who did `Opened Lesson` in the first 7 days. Compare their retention with everyone else. This is the first week idea from the main project, now with a mouse.

**5. Flows.** Look at what people do right after `Opened Home Page`. Name one path you did not expect.

Save all five on one board. Take screenshots, because a free project can be closed.

## Part 3. Explain the difference (the interview question)

"Why does your SQL show 67.6% in week 8, and the tool shows 66.5%?" My SQL counts **any** page. The report counts only the **home page**. Small differences like this are normal, and a good analyst can always say where they come from.
