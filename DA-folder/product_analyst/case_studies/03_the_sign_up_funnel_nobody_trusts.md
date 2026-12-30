# Case study 3. The sign-up funnel nobody trusts

- **You will learn:** finding tracking faults, cleaning events, and writing a tracking plan. This is the part of Mixpanel and Amplitude work that beginners never see.
- **Time:** 2 hours.
- **You need:** SQL or Python, and `practice_data/case_3_signup_events.csv`.
- **Note:** the app and all numbers are made up for teaching. The faults are planted.

## The situation

PaisaPocket is a wallet app. Signing up has five steps: open the app, enter the phone number, enter the code (OTP), submit the PAN, account created.

The product manager built a funnel in the analytics tool and got this:

| Event | Events counted |
|---|---|
| App Opened | 3,040 |
| Phone Entered | 2,531 |
| Otp Verified | 1,673 |
| Pan Submitted | 1,385 |
| Account Created | 1,458 |

"More accounts than PAN submissions? And why do we lose a third of people at the OTP? Can you fix this funnel?"

## Stop and try

Look at the raw file, not at the totals. Find as many faults as you can. There are five. Give yourself 45 minutes.

## The approach

Ask the same questions of every event log:

1. **Names:** is one action written in two ways?
2. **Repeats:** is one action sent twice?
3. **Who:** does the id stay the same from the first step to the last?
4. **When:** do all platforms use the same clock?
5. **Whose:** are the team's own test phones in there?

## The worked answer

The queries are in `solutions/case_3_signup_events.sql`.

| # | Fault | How it shows | Rows | Fix |
|---|---|---|---|---|
| 1 | **Two names.** iOS sends `otp_verified`, Android sends `Otp Verified` | A name in the list that nobody planned | 541 | Map both to one name |
| 2 | **Two clocks.** iOS writes Indian time, Android writes UTC | iOS events start and end about 5.5 hours later | all iOS | Take 5:30 off the iOS time |
| 3 | **The id changes.** `user_id` is empty until the PAN step | Count by user id, and steps 1 to 3 have nobody | 7,665 | Count by `device_id`, which is there from the start |
| 4 | **Repeats.** "Account Created" is sent again when the page reloads | More accounts than PANs. Same device, same time, other event id | 195 | Count people and not events, and drop copies |
| 5 | **Test phone.** 40 test runs by the team, all on one device | One device id with 200 events | 200 | Filter it out |

The funnel after the fixes:

| Step | People | From the step before |
|---|---|---|
| App Opened | 3,000 | |
| Phone Entered | 2,491 | 83.0% |
| Otp Verified | 2,174 | 87.3% |
| **Pan Submitted** | **1,345** | **61.9%** |
| Account Created | 1,223 | 90.9% |

**The story turns around.** The first funnel said: "The OTP step is broken, call the SMS provider." The clean one says: OTP is fine, and the real loss is at the **PAN step**, where 4 in 10 people stop. The team was about to fix the wrong screen.

**What I would tell the product manager**

"The OTP step only looked bad because iOS uses another event name. The step to fix is the PAN. People may not have the card with them, or may not trust us yet. I suggest asking five people who stopped there, and testing 'finish later' with a reminder."

**And so that it does not happen again: a tracking plan**

| Event | Fires when | Properties | Sent from |
|---|---|---|---|
| `App Opened` | App comes to the front after 30 minutes or more | app_version, source | App |
| `Phone Entered` | The number has the right form and "Next" is pressed | none. Never the number itself | App |
| `Otp Verified` | Server accepts the code | attempts, seconds_to_enter | Server |
| `Otp Failed` | Server refuses the code | reason, attempts | Server |
| `Pan Submitted` | "Submit" is pressed | method (typed, photo) | App |
| `Account Created` | Server saves the account. Once per account | account_type | Server |

Rules for all of them:

- One spelling, agreed in this table before anyone writes code.
- Time in **UTC**, always.
- `device_id` on every event. At the first login, the tool is told that this device and this `user_id` are the same person. Mixpanel and Amplitude both call this identity work "identify".
- `insert_id` on every event, so that a repeat is dropped.
- Test phones carry `is_test = true`.
- No phone number, PAN or name in any property. The analytics tool is not the place for them.

## Do it in a real tool

After project 2 you have a Mixpanel or Amplitude project. Make a second, empty project and load the clean events (change `send_events.py` from project 2: it needs the event, the learner id, the time and an id). Build the funnel with a 1 hour window and break it down by `platform`. Then load the dirty file into a third project and see how convincing a wrong funnel looks.

## Say it in an interview

"I never trust a funnel before I have looked at the events. In one case the log had five faults: two spellings, two time zones, an id that appears only after login, repeats and test phones. The first funnel blamed the OTP step. After cleaning, the PAN step was the real problem, with 62% passing. Then I wrote a tracking plan, so that new events are agreed before they are built."

## Practice questions

1. Why should "Account Created" come from the server and not from the app?
2. A user signs up on the phone and later logs in on a laptop. How many people does the tool count before and after "identify"?
3. Which chart would show the time zone fault at once?
4. A developer wants to rename `Pan Submitted` to `Kyc Submitted`. What do you say?
5. Sign-ups in the tool: 1,223. Accounts in the database: 1,251. Is that all right?

## Answers

1. The app can close, lose the network or reload. The server knows for sure, and it sends once.
2. Two before, one after, as long as the laptop login sends the same `user_id`.
3. Events per hour of the day, one line per platform. The iOS line would be shifted by 5.5 hours.
4. Do not rename. Old and new data would break in two. Send the new event if the meaning is new, mark the old one as stopped with a date, and tell everyone who has a report on it.
5. The gap is 2.2%. Small gaps are normal, but this event comes from the server, so I would expect less than 1%. I would look at the 28 missing accounts: do they share a version, a day or a platform?
