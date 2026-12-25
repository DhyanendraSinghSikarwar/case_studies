# Catching fake deliveries and fake locations fairly
Source: ml_industry_case_studies/qcommerce/49_qcommerce_rider_gps_spoofing.md

## In 30 seconds
A small number of riders fake deliveries or locations. The plan uses simple rules first, needs two separate signs before holding money, and a person reviews. The case expects about 5.5 crore rupees a year after costs.

## The business problem
Jhatpat is a made up company. Fake confirmations cost about 9.5 crore a year, location faking about 1.5 crore and rings with customers about 2 crore. Total about 13 crore. A wrongly blocked rider loses about 18,000 rupees a month.

## The data
This is a written case study with teaching numbers. No data or model is run.
It would use location points, phone motion sensors, handover proof, account links and audits. Fraud is about 2 in 1,000 orders, so labels are very few.

## How we solved it
1. Simple rules on the phone, such as a fake location app or impossible speed.
2. Look for unusual trips compared with the same rider and nearby riders.
3. Link accounts and devices to find rings.
4. Require two separate signs before holding an incentive.
5. A reviewer sees an evidence pack, and the rider can appeal within 7 days.
6. Audit random trips to know how much is missed.

## What we found
These are targets and assumptions.
Cut fake delivery refunds by 45 percent, location faking by 60 percent and break 15 of 40 rings. Benefit about 7 crore, costs about 1.5 crore, net about 5.5 crore.

## What the business should do
Run silently for 4 weeks, then test store by store. No rider is removed by a machine alone.

## Limits
Tall buildings give poor location readings. Fraudsters adapt. Audit samples hold only about 150 fraud cases a year.

## Likely questions
Q: Why not block everyone the model flags?
A: Even at 90 percent precision, 1 in 10 would be honest.

Q: Why not train a classifier on past fraud cases?
A: They show only fraud already caught, and there are few.

Q: Why rules first?
A: They are cheap, clear and easy to defend in an appeal.

Q: Why is one big location jump not enough?
A: It often comes from poor signal in dense areas.

Q: Why a graph for rings?
A: One trip cannot show that the same people keep appearing together.

Q: Why is accuracy useless here?
A: Flagging nothing is already about 99.8 percent right.

Q: What if a rider appeals?
A: A different reviewer checks. If evidence is weak, the money is paid.

Q: Is using phone data fair?
A: Only during shifts, with notice and limited storage.

## Words explained
Spoofing: faking a location.
Geofence: an invisible area around a place.
Precision: share of flagged cases that are really fraud.
Recall: share of real fraud that is caught.
Isolation forest: a method that spots unusual cases without labels.
Graph: a map of who is linked to whom.
