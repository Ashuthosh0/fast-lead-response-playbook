# 1. Find your true response time

Teams tend to describe their best day when you ask how quickly they reply. Your CRM remembers the other days too.

## Start with a CRM export

Choose an ordinary month and export five columns:

```
enquiry_id,channel,received_at,replied_at,result
E-001,web form,2026-11-02T09:14:00+00:00,2026-11-02T09:21:00+00:00,booking made
E-002,portal,2026-11-02T21:40:00+00:00,,
```

Where no reply was ever sent, keep the row and leave `replied_at` blank.

**Can you trust the timestamps?** Many CRMs fill in `received_at` when they sync, which may be long after the person wrote. Submit a test enquiry through every channel and note the difference. Suppose a portal holds leads for 40 minutes. The buyer waits through all of it, though your CRM shows nothing.

## Agree what a reply is

Settle this first, or people will argue with the results later.

**These do not count:**

- the CRM giving the lead to someone
- an automatic email saying the form arrived

**This counts as a response:** a message with an answer to their question, or with a time they can take.

**Log these two under separate names:**

- You rang and nobody picked up. That is an *attempt*.
- A person or agent had a conversation with them. That is *contact*.

The split matters because fast dialling can go hand in hand with talking to no one.

## Produce the figures

```bash
python examples/lead_wait_report.py examples/example_leads.csv --utc-offset 0 --opens 9 --closes 18
```

Nothing needs installing beyond Python. We supply 24 fictional leads, and they give this result:

```
Every lead: 24
  No contact at all : 4 (17%)
  Middle wait       : 38 min
  90th percentile   : never
  By 1 min          : 4%
  By 5 min          : 21%
  By 60 min         : 58%
```

Below that you get the same breakdown for each channel, then for enquiries inside and outside your opening hours.

Why does it say "never"? The script treats a forgotten lead as a wait without end. That drags the median and the 90th percentile upwards, which is only right. If the 90th percentile reads "never", one lead in ten, or more, was ignored.

## What the pattern tells you

- **Evenings are slow but days are fine.** Probably no one is on duty. Arrange cover, or automate the opening contact.
- **A single channel lags.** Its leads may be going to some other inbox. Feed it into the main queue.
- **Delays bunch around lunch and 5pm.** The rota has a hole. Move breaks so that they do not coincide.
- **The median looks healthy, the 90th percentile does not.** Leads slip between colleagues. Name an owner for each and set an alarm at ten minutes.
- **Lots of people were never contacted.** It is going unseen. Send a named manager the list every day.

Of these five remedies, three cost nothing, so begin there. Where the root problem is software that will not share data, look at [connecting your tools with automated workflows](https://hexpilotai.com/solutions/workflow-automation).

## Choose a realistic target

| Period | During opening hours | At other times |
|---|---|---|
| Month one | 30 minutes or less for nine in ten | By 9:30 the following morning |
| Month three | 5 minutes or less for nine in ten | Automatic reply inside a minute, then a colleague by 9:30 |
| After that | 1 minute or less for nine in ten | Identical, around the clock |

Treat this as a plan. It is not an industry benchmark. Phrase every goal as "nine in ten" and leave the word "average" out.

## Test whether speed pays in your business

General studies exist, but they are dated. The file you just exported is more relevant. Sort the leads by waiting time and see what share booked:

| Time to reply | Number of leads | Bookings | Booking rate |
|---|---|---|---|
| Less than 5 min | | | |
| 5 to 60 min | | | |
| 1 to 24 hours | | | |
| More than 24 hours, or no reply | | | |

Do not read too much into the gap. Colleagues naturally phone the promising leads first, so some of the difference reflects who those people were. A fairer test uses only leads that arrived out of hours, because arrival time explains most of how long they waited.

## Turn the gap into money

```
bookings gained per month = late leads x (rate when fast - rate when late)
```

**A hypothetical case:** each month, 120 leads are left for more than an hour. The late group books at 11%, while people answered inside five minutes book at 18%. That makes 120 x 0.07 = 8.4 more bookings as a ceiling. Because of the bias described above, cut it in half and plan on roughly four. Put a value on each booking and set the total against what the fix costs. You will find a second made-up calculation in our article on [replying within a minute](https://hexpilotai.com/blog/speed-to-lead-60-second-response-ai).

## Keep measuring

Run the same report monthly and do not alter the settings between runs. If you would prefer a daily view, a [KPI dashboard with settled definitions](https://hexpilotai.com/blog/live-kpi-dashboard-replace-monthly-reports) can show two figures: the median wait, and how many people were never contacted.

Next: [shared queue, named owners](02-shared-queue-named-owners.md).
