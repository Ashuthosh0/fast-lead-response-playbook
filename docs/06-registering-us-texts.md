# 6. Registering for US texts

Plenty of teams build an instant text reply, switch it on, and discover that the messages never arrive. US carriers want software senders registered beforehand. If none of your texts go to US numbers, you can leave this chapter out.

General information, not legal advice. We checked fees and rules on Twilio in November 2026. Expect differences with other providers.

## Brand and campaign

The scheme is called "A2P 10DLC". It covers messages from an application to a person, sent through a normal ten-digit number. There are two parts to register:

1. The **brand** identifies your business: its legal name, address, website and tax ID, all agreeing with public records.
2. The **campaign** describes the texts: their content, who receives them and how those people consented.

Does a chatty AI assistant count? Yes, it is still an application. According to [Twilio's A2P 10DLC page](https://www.twilio.com/docs/messaging/compliance/a2p-10dlc), registration is compulsory for anybody using an application to text US users from these numbers.

## Can you avoid it?

- **Send email first.** No carrier registration at any volume, though people see it later.
- **Use a [verified toll-free number](https://www.twilio.com/docs/messaging/compliance/toll-free).** Verification is free and it suits plain service texts. Sending is blocked until you are verified.
- **Rent a short code.** Meant for very large volumes. On Twilio it is around 1,000 dollars a month.
- **Stay with 10DLC.** People see the local number they already phone. The price is the time registration takes.

With only 20 US leads each month, you may not need any of this. A colleague typing replies on the business phone could be easier.

## What Twilio charges

All in US dollars.

**Paid once**

- Registering the brand: 4.50
- Standard vetting of the brand: 41.50
- Vetting, for each campaign: 15

**Paid monthly**

- Each campaign: 1.50 to 10
- A local number: 1.15

**Paid by use**

- Every text segment: 0.0083, with carrier fees on top

We took these from Twilio's pages on [brand registration](https://www.twilio.com/docs/trust-hub/registrations/a2p-10dlc-brand) and [US SMS pricing](https://www.twilio.com/en-us/sms/pricing/us). Reviewing a campaign takes up to five business days, and a refusal makes it longer. Put three to four weeks in your schedule.

**A hypothetical month:** 400 leads get six messages apiece, averaging 1.3 segments. So 400 x 6 x 1.3 = 3,120 segments, which costs about 26 dollars with carrier fees still to add. Sending is cheap. The effort goes into registering.

## Getting approved

A reviewer reads your description, looks at your sample texts and opens your website. All three have to agree with one another.

**Description.** "Customer messaging" is too thin. Better: "People enquire about a listing on our website and tick a box asking for texts. Lakeside Homes then replies to them."

**Sample text.** "Hi, how can we help?" says too little. Better: "Lakeside Homes here. You can view the two-bed on Mill Road on Thu at 5pm or Sat at 11am. Reply STOP to opt out."

**Consent box.** It should start empty and stand apart from your terms. A box ticked in advance is a weak point.

**Links.** Send people to your own domain. Avoid public link shorteners.

**Terms and privacy pages.** Both must load, with links beside the box. Dead or absent pages count against you.

If you are turned down, Twilio explains [what each refusal means and how to fix it](https://www.twilio.com/docs/messaging/compliance/a2p-10dlc/troubleshooting-a2p-brands/troubleshooting-and-rectifying-a2p-campaigns). Amend the campaign and send it back if you can, because a deleted campaign means paying for vetting again. We cover [registration costs and frequent refusals](https://hexpilotai.com/blog/a2p-10dlc-sms-registration-ai-agents) in more depth on our blog.

### Wording for the tick box

Place all of this next to it:

- who is texting (your business name)
- the kind of text they will get
- "message frequency varies"
- "message and data rates may apply"
- "reply STOP to opt out, HELP for help"
- links to your privacy notice and terms

Curious about the reasons? The [CTIA guidelines](https://api.ctia.org/wp-content/uploads/2023/05/230523-CTIA-Messaging-Principles-and-Best-Practices-FINAL.pdf) go through them one by one.

## Catch STOP in code

Opt-out words are not for a language model to interpret. Check for them before it is called:

```python
import re

OPT_OUT_WORDS = {"stop", "stopall", "unsubscribe", "cancel", "end", "quit"}
OPT_OUT_PHRASES = ("stop texting", "do not text", "don t text", "remove me", "opt me out")

def wants_out(message: str) -> bool:
    tokens = re.findall(r"[a-z]+", message.lower())
    if len(tokens) == 1:
        return tokens[0] in OPT_OUT_WORDS
    joined = " ".join(tokens)
    return any(phrase in joined for phrase in OPT_OUT_PHRASES)
```

"Stop!", "STOP." and "please stop texting me" are all caught. A message like "can I cancel Thursday and come Friday?" goes through to the assistant, as it should. Confirm the opt-out a single time, then stay silent. When you see a new phrase, add it.

## Keep to the approved purpose

Suppose you registered for "replies to enquiries". A spring promotion is then outside your campaign. Even one offer tucked into a service message can make it marketing, and marketing requires stronger consent plus a separate campaign. Enforce the limit through fixed templates or code. A line in the prompt is not enough by itself.

Carriers make this rule. It leaves your duties on [consent under the TCPA](https://hexpilotai.com/blog/tcpa-ai-voice-calls-compliance-guide) untouched.

## During the wait

Resist the urge to "test the market" from a number that is not registered. Begin with email and with calls made by people. Collect correct consent on your form right from the start, so that each new lead can be texted once approval comes.

Does the form need attention too? See [our website lead capture service](https://hexpilotai.com/solutions/website-lead-capture-system). If your customers are American, we also describe [SMS and chatbots for US firms](https://hexpilotai.com/locations/united-states/ai-chatbots-sms).

Return to [the list of chapters](../README.md#what-is-inside).
