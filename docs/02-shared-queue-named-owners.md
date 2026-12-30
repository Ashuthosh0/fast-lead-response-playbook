# 2. Shared queue, named owners

An enquiry rarely vanishes inside a system. It slips through the space between two of them. The cure is dull and effective: know all the entrances, lead them to one queue, and put a name on each item.

## Find every entrance

Pretend to be a customer and try to contact your own firm. Expect to discover two or three routes that everyone forgot.

- **The form on your website** sends an email or a webhook. Watch for emails addressed to a former colleague.
- **Portals for property or services** use email, an API or a connector. One person may turn up through several.
- **Lead forms on social media** need a connector, or somebody to download them. At weekends no one does.
- **WhatsApp and chat** live in their own inbox and may never get as far as the CRM.
- **Unanswered phone calls** sit in the call log, where few firms see them as leads.
- **Walk-ins and recommendations** exist in a colleague's head until they are forgotten.

Pay special attention to the phone. Someone who dialled and gave up was keener than someone who typed into a form. [Covering calls when you are closed](https://hexpilotai.com/solutions/ai-receptionist-inbound-voice-agent) is its own piece of work, yet those callers should land in this queue too.

## Bring them together

Pick the highest option on this list that a channel supports:

1. **A built-in connector or an API.** Nothing is quicker or tidier.
2. **A webhook** that posts to the CRM or to your workflow tool.
3. **Parsing the alert email.** Usable, until the sender redesigns it. Set an alarm for any message the parser cannot understand.
4. **Typing it in,** at a set hour, by a person you have named.

Prove each link with a genuine enquiry while you time it, then do so again every month. Connectors die silently. One alarm worth having fires when a channel has been quiet for longer than it normally is.

For Indian portals, which connectors you can use depends on your CRM. Before you commit, compare [how Zoho CRM and LeadSquared handle automation](https://hexpilotai.com/blog/zoho-crm-leadsquared-automation-india).

## What each record must hold

- **An owner.** This is never left blank.
- **The next action, with a deadline.** Also never blank, until the lead is closed.
- **Phone number** with its + and country code. Matching relies on it first.
- **Email address** in lower case, as the fallback for matching.
- **Channel and subject.** Your opening sentence depends on these.
- **When they asked,** in UTC, as recorded by the channel and not by the sync.
- **Consent:** which channels, which version of the wording, and when. This controls what you are free to send.

## One person, several enquiries

A keen buyer can contact you through three portals inside an hour. Three separate calls from your team would look chaotic.

Compare phone numbers, then email addresses. Names are not safe to match on. When you find a match, attach the fresh enquiry to the record you have and alert its owner. Leave the chase where it was, and refer to the new interest in your next message. Has the same number come in under two names? Let a colleague decide, since relatives often share a phone.

Watch for a race as well. Two copies landing in one second must not both become records. Have the database enforce a unique key. Code that looks first and inserts second will break at your busiest moment. All of this is part of the larger task of [CRM pipeline upkeep](https://hexpilotai.com/solutions/crm-pipeline-automation).

## Decide who gets it

If you cannot recite the rules, there are too many. Three usually cover it:

1. Do we know this customer? Send them to whoever looks after them now.
2. Is it tied to a branch, a district or a language? Send it to that team.
3. Anything else goes to whoever is next on shift.

The shift list has to come from a calendar that a real person keeps current. Handing leads in turn to staff who are away on holiday is the hidden routing fault that turns up most often.

### When the owner does not act

| Time since the lead was assigned | Action |
|---|---|
| 0 minutes | Alert on the owner's phone |
| 5 minutes | Nudge |
| 10 minutes | Next colleague on shift can take it |
| 20 minutes | Manager informed, with the lead still in view |

Set your own timings, as these only illustrate the idea. The point is that a lead left alone moves on without anybody pushing it. Whoever receives it becomes the owner, so it never has two people chasing at once.

## Nights and weekends

Commit to one of three approaches in writing.

| Approach | How it works |
|---|---|
| Closed | Tell people on the form: "We reply from 9am." |
| Someone on call | Fine when volumes are low. Cap the number of nights each person does in a month |
| Automated opening contact | It answers, puts a few questions and offers a slot. A colleague picks it up next morning |

Automation brings duties: consent, limits and tests. The next chapter deals with them.

## Case study (hypothetical)

Picture a lettings office with a staff of four and five channels: a pair of portals, a form, the phone and WhatsApp. Portal leads go to a shared mailbox. The WhatsApp account is on the manager's personal phone.

- **Week 1.** Webhooks carry the form and both portals into the CRM. WhatsApp gets a proper business number. Every missed call now opens a record.
- **Week 2.** Phone matching shows that roughly one lead in six had already been in touch.
- **Week 3.** Leads ignored for ten minutes begin to pass to a colleague.

No AI so far, and most of the waiting has gone. Evenings are the one slow spot left, so the office automates those and nothing else. Property developers can follow a comparable route in our article on [handling portal enquiries up to the visit](https://hexpilotai.com/blog/real-estate-lead-qualification-india-site-visits).

Next: [your opening message](03-your-opening-message.md).
