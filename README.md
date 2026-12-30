# Fast Lead Response Playbook: Speed to Lead for Small Teams

Somebody fills in your form at 9pm. What happens next, and how soon? This playbook helps you find out, then improve it without pestering anyone or messaging people who never agreed to it. You will time your current replies, gather enquiries in one place, write an opening message, choose a few qualifying questions, plan the chasing and register for US texting. Owners who fear they lose enquiries by being slow will get the most from it, along with the person asked to put it right. A small script is included that reads a CRM export and tells you the truth about waiting times.

[HexPilot AI](https://hexpilotai.com) looks after this playbook. Our day job includes [setting up lead capture, replies and qualification](https://hexpilotai.com/solutions/lead-capture-qualification).

## What is inside

Read the chapters in order, or jump to the problem you have today.

1. [Find your true response time](docs/01-find-your-true-response-time.md): the wait people really face, taken from your own records.
2. [Shared queue, named owners](docs/02-shared-queue-named-owners.md): getting enquiries from every channel to somebody who will act.
3. [Your opening message](docs/03-your-opening-message.md): words for the first minute, and whether you have permission to send them.
4. [Qualify with few questions](docs/04-qualify-with-few-questions.md): asking only what alters your next move.
5. [Chasing, and the weekly meeting](docs/05-chasing-and-weekly-meeting.md): handling silence, and checking that the whole thing works.
6. [Registering for US texts](docs/06-registering-us-texts.md): paperwork that comes before any software sends an SMS.

**Files to take away**

- [Question planner](templates/question-planner.md): link each question to the action its answer sets off.
- [Weekly lead meeting](templates/weekly-lead-meeting.md): a plan for 30 minutes, with blanks for your figures.
- [Follow-up steps](templates/follow-up-steps.csv): a six-stage chase that knows when to quit.
- [Lead wait report](examples/lead_wait_report.py): works out the median, the 90th percentile and the leads nobody reached, split by channel and by time of arrival.
- [Example leads](examples/example_leads.csv): made-up records laid out the way the script expects.

## First steps

People call it "speed to lead": the gap between somebody asking and somebody useful answering. Hold off on new software until you have done three things.

1. Pull last month's leads out of your CRM and feed them to [the wait report](examples/lead_wait_report.py). Allow ten minutes.
2. Study the slowest tenth, plus everyone who was never contacted. An average conceals both groups.
3. Settle who owns what. Slowness often comes from the rota, and no software cures that.

Do you get only a handful of leads each week, all in working hours, all handled by one person? Then skip automation. Switch on phone alerts and agree to answer inside ten minutes. Automating is worth the trouble once enquiries come at night, in clumps or through many channels.

## The path of an enquiry

```mermaid
flowchart LR
  A[Enquiry by form, portal, chat or phone] --> B[Shared queue]
  B --> C{Already on file?}
  C -->|Yes| D[Update that record]
  C -->|No| E[Open a record and time it]
  D --> F{Which channels are allowed?}
  E --> F
  F -->|Texts or calls| G[Make contact inside a minute]
  F -->|Only email| H[Send an email and alert a colleague]
  G --> I{Did they answer?}
  I -->|Yes| J[Ask three or four things and book]
  I -->|No| K[Work through the chase, then close]
  J --> L[Colleague steps in with the notes]
```

## Where teams go wrong

**They polish the greeting and nothing else.** The lead gets an instant hello followed by nothing. Decide who does step two before step one goes live.

**They report an average.** A single forgotten enquiry either skews the figure or gets dropped from it. Use the median, the 90th percentile and the count never contacted.

**They send one script to everybody.** Someone browsing a portal is then spoken to like a friend's recommendation. Say what was asked, and where.

**They open with ten questions.** People give up. Three or four will do.

**They let two systems say hello.** The lead receives a pair of "first" messages. Put a single system in charge of first contact.

## Six principles

- **Start timing at the moment of sending.** The moment your CRM noticed is irrelevant.
- **Acknowledgements do not count.** "Thanks, we got it" moves nothing forward. The first reply that does is the one to time.
- **Keep the forgotten leads in your figures.** Drop them and a poor month will look healthy.
- **Give each lead a single owner, day and night.** When an inbox belongs to everyone, nobody looks after it.
- **Carry consent on the record.** Anyone opening it should see what that person accepted.
- **Know when to stop.** No chase should run for ever.

## Is faster really better?

The usual source is an article from [Harvard Business Review in 2011](https://hbr.org/2011/03/the-short-life-of-online-sales-leads). It examined the way 2,241 companies in the US handled leads from the web. Trying to reach a lead inside an hour went with nearly seven times the likelihood of qualifying it, compared with firms that waited an hour longer.

There are reasons for caution. The study is old and spans many industries. Firms that answer quickly may also be better managed in general. So it is fair support for being faster, and no proof that *your* business gains by replying in 60 seconds instead of five minutes. Your own export comes first in this playbook for that reason. We checked the statistic in November 2026 against our referenced piece about [response times for property leads](https://hexpilotai.com/blog/real-estate-speed-to-lead-ai-calls-zillow-leads).

## Read next

| Topic | Link |
|---|---|
| A brief case for replying in a minute | [60-second lead response](https://hexpilotai.com/blog/speed-to-lead-60-second-response-ai) |
| Indian property: portals through to visits | [Qualifying buyers before the site visit](https://hexpilotai.com/blog/real-estate-lead-qualification-india-site-visits) |
| Legal practices | [Intake and consultations for law firms](https://hexpilotai.com/blog/law-firm-ai-intake-qualify-book-consults) |
| SMS registration in the US | [10DLC costs, and why campaigns get refused](https://hexpilotai.com/blog/a2p-10dlc-sms-registration-ai-agents) |
| Coaching institutes | [Automating admissions enquiries](https://hexpilotai.com/blog/coaching-institute-admissions-automation) |
| Forms and website chat | [Capturing more from your site](https://hexpilotai.com/blog/website-lead-capture-forms-chat-follow-up) |
| Later stages of a sale | [Finding deals that have gone quiet](https://hexpilotai.com/blog/crm-pipeline-automation-stale-deals-forecast) |
| Terms such as webhook, 10DLC and lead qualification | [HexPilot AI glossary](https://hexpilotai.com/glossary) |
| Messaging principles applied by US carriers | [CTIA document (PDF)](https://api.ctia.org/wp-content/uploads/2023/05/230523-CTIA-Messaging-Principles-and-Best-Practices-FINAL.pdf) |

We also have sector pages for [property](https://hexpilotai.com/industries/real-estate), [legal](https://hexpilotai.com/industries/law-firms), [HVAC](https://hexpilotai.com/industries/hvac), [coaching and education](https://hexpilotai.com/industries/education-coaching) and [fitness](https://hexpilotai.com/industries/gyms-fitness).

## Who we are

HexPilot AI builds automation from India for teams around the world. You can finish chapters one and two with a spreadsheet and a staff rota, so try those before you hire anybody. Still stuck afterwards? [Describe your lead sources to us](https://hexpilotai.com/contact).

## Spotted an error?

Please open an issue and link to your source. Carrier rules and fees go out of date fastest, so those reports help most. We last checked rules and prices during November and December 2026.

## Licence

Code is under MIT. Everything written, including the templates, is CC BY 4.0. Full terms: [LICENSE.md](LICENSE.md).
