"""Work out how long enquiries waited for a reply, using a CSV from your CRM.

Try it:   python lead_wait_report.py example_leads.csv
Options:  --utc-offset 5.5   your office's distance from UTC in hours (clock changes are not handled)
          --opens 9          first working hour
          --closes 18        hour at which you shut
Check it: python lead_wait_report.py --self-test

The CSV needs these headers: enquiry_id, channel, received_at, replied_at, result.
Write times in ISO 8601 and include the offset, as in 2026-11-02T09:14:00+00:00. A closing Z works too.
A blank replied_at means no one ever answered, and the script scores it as a wait with no end.
Only the Python standard library is used.
"""
import argparse
import csv
import math
from collections import defaultdict
from datetime import datetime, timedelta, timezone

NO_REPLY = math.inf


def read_time(raw: str) -> datetime:
    moment = datetime.fromisoformat(raw.strip().replace("Z", "+00:00"))
    if moment.tzinfo is None:
        raise ValueError(f"no UTC offset on this time: {raw}")
    return moment


def nearest_rank(waits, percent):
    """Pick a percentile by nearest rank. The answer is a real lead's wait, never a blend of two."""
    in_order = sorted(waits)
    position = math.ceil(percent / 100 * len(in_order)) - 1
    return in_order[max(0, position)]


def read_enquiries(rows):
    """Split rows into usable enquiries, as (channel, received, wait in minutes), and rejected lines."""
    enquiries, rejected = [], []
    for row in rows:
        try:
            received = read_time(row["received_at"])
            answered = (row["replied_at"] or "").strip()
            minutes = (read_time(answered) - received).total_seconds() / 60 if answered else NO_REPLY
        except (ValueError, KeyError) as reason:
            rejected.append(f"{row.get('enquiry_id', '?')}: {reason}")
            continue
        if minutes < 0:
            rejected.append(f"{row['enquiry_id']}: replied before the enquiry came in")
            continue
        enquiries.append((row["channel"].strip().lower() or "unknown", received, minutes))
    return enquiries, rejected


def while_open(received, utc_offset, opens, closes):
    """True from Monday to Friday between the opening and closing hours, in office time."""
    office_time = received.astimezone(timezone(timedelta(hours=utc_offset)))
    return office_time.weekday() < 5 and opens <= office_time.hour < closes


def as_text(minutes):
    if minutes == NO_REPLY:
        return "never"
    if minutes < 120:
        return f"{minutes:.0f} min"
    return f"{minutes / 60:.1f} h"


def print_group(heading, waits):
    total = len(waits)
    ignored = waits.count(NO_REPLY)
    print(f"\n{heading}: {total}")
    print(f"  No contact at all : {ignored} ({ignored / total:.0%})")
    print(f"  Middle wait       : {as_text(nearest_rank(waits, 50))}")
    print(f"  90th percentile   : {as_text(nearest_rank(waits, 90))}")
    for cutoff in (1, 5, 60):
        share = sum(wait <= cutoff for wait in waits) / total
        print(f"  {f'By {cutoff} min':<18}: {share:.0%}")
    if total < 30:
        print("  Small sample (under 30 leads): use these figures as a hint only.")


def print_report(enquiries, utc_offset, opens, closes):
    print_group("Every lead", [wait for _, _, wait in enquiries])
    by_channel, by_shift = defaultdict(list), defaultdict(list)
    for channel, received, wait in enquiries:
        by_channel[f"Channel: {channel}"].append(wait)
        shift = "Arrived while open" if while_open(received, utc_offset, opens, closes) else "Arrived while closed"
        by_shift[shift].append(wait)
    for groups in (by_channel, by_shift):
        for heading, waits in groups.items():
            print_group(heading, waits)


def self_test():
    def sample(received, replied, enquiry_id="ok"):
        return {"enquiry_id": enquiry_id, "channel": "Web form", "received_at": received, "replied_at": replied}

    enquiries, rejected = read_enquiries([
        sample("2026-11-02T09:00:00Z", "2026-11-02T09:05:00+00:00"),
        sample("2026-11-02T09:00:00+00:00", "2026-11-02T15:00:00+05:30"),  # the same moment as 09:30 UTC
        sample("2026-11-02T09:00:00Z", ""),
        sample("2026-11-02T09:00:00Z", "2026-11-02T08:00:00Z", "backwards"),
        sample("2026-11-02 09:00", "", "no-offset"),
    ])
    waits = [wait for _, _, wait in enquiries]
    assert waits == [5, 30, NO_REPLY]
    assert len(rejected) == 2
    assert nearest_rank(waits, 50) == 30
    assert nearest_rank(waits, 90) == NO_REPLY
    early_monday = read_time("2026-11-02T04:00:00Z")
    assert while_open(early_monday, 5.5, 9, 18), "09:30 in India"
    assert not while_open(early_monday, 0, 9, 18), "04:00 in London"
    assert not while_open(read_time("2026-11-01T12:00:00Z"), 0, 9, 18), "a Sunday"
    print("Self-test finished: every check passed.")


def main():
    cli = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument("csv_file", nargs="?")
    cli.add_argument("--utc-offset", type=float, default=0)
    cli.add_argument("--opens", type=int, default=9)
    cli.add_argument("--closes", type=int, default=18)
    cli.add_argument("--self-test", action="store_true")
    options = cli.parse_args()
    if options.self_test:
        self_test()
        return
    if not options.csv_file:
        cli.error("name a CSV file, or use --self-test")
    with open(options.csv_file, encoding="utf-8-sig", newline="") as handle:
        enquiries, rejected = read_enquiries(csv.DictReader(handle))
    for line in rejected:
        print("Left out", line)
    if enquiries:
        print_report(enquiries, options.utc_offset, options.opens, options.closes)
    else:
        print("There were no rows the report could use.")


if __name__ == "__main__":
    main()
