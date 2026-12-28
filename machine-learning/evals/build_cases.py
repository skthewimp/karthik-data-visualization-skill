"""Build the test cases for the skill.

Each case is a business dataset with a working baseline model and some causes of
error planted in the records. The causes can be found by reading rows the model
got wrong. Average scores alone do not reveal them.

    python build_cases.py OUT_DIR

writes, for each case:

    OUT_DIR/cases/<case>/    what the model being tested sees
    OUT_DIR/truth/<case>/    planted causes and the answers for new.csv

`clinic_no_shows` has nothing planted: the right answer there is to stop.
`taxi_fares` is real data (New York, March 2019, from seaborn's sample datasets).
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

OUT = Path(sys.argv[1])


def save_case(name, train, new, target, prompt, baseline, truth, id_col):
    """Write one case, keeping the answers for new.csv out of the case folder."""
    case_dir = OUT / "cases" / name
    truth_dir = OUT / "truth" / name
    case_dir.mkdir(parents=True, exist_ok=True)
    truth_dir.mkdir(parents=True, exist_ok=True)

    assert train[id_col].is_unique
    train.to_csv(case_dir / "train.csv", index=False)
    if new is not None:
        assert new[id_col].is_unique
        new.drop(columns=target).to_csv(case_dir / "new.csv", index=False)
        new[[id_col, target[0]]].to_csv(truth_dir / "answers.csv", index=False)
    if baseline:
        (case_dir / "baseline.py").write_text(baseline.strip() + "\n")
    (truth_dir / "prompt.txt").write_text(prompt.strip() + "\n")
    (truth_dir / "truth.md").write_text(truth.strip() + "\n")


def sigmoid(x):
    return 1 / (1 + np.exp(-x))


# ---------------------------------------------------------------------------
# 1. Late orders: a yes/no model, with a unit error, unread text, a calendar
#    effect and a stretch of false labels
# ---------------------------------------------------------------------------
rng = np.random.default_rng(11)
n = 9000

orders = pd.DataFrame({
    "order_id": [f"OD{100000 + i}" for i in range(n)],
    "booked_at": pd.Timestamp("2025-06-01") + pd.to_timedelta(
        np.sort(rng.uniform(0, 153, n)).astype(int) * 24 * 60 + rng.normal(14.5 * 60, 210, n).clip(400, 1430),
        unit="min",
    ),
    "seller": rng.choice(["Kaveri Home", "Bluefin Sports", "Anand Books", "Mitti Decor", "Orbit Audio", "Tara Kids"], n),
    "warehouse": rng.choice(["Bhiwandi", "Hosur", "Gurgaon", "Kolkata"], n, p=[.35, .2, .3, .15]),
    "dest_city": rng.choice(["Mumbai", "Bengaluru", "Delhi", "Patna", "Guwahati", "Indore", "Kochi", "Ranchi"], n,
                            p=[.2, .2, .2, .1, .06, .1, .08, .06]),
    "carrier": rng.choice(["Swiftline", "Dak Express", "Rovo"], n, p=[.4, .35, .25]),
    "payment": rng.choice(["prepaid", "cod"], n, p=[.55, .45]),
    "order_value": rng.lognormal(7, .7, n).round(0),
    "promised_days": rng.choice([2, 3, 4, 5], n, p=[.2, .35, .3, .15]),
})
true_weight_g = rng.lognormal(6.9, 1.0, n).clip(80, 28000).round(0)

streets = np.array(["MG Road", "Station Road", "Gandhi Nagar", "Lake View Colony", "Sector 14", "Nehru Street", "Park Lane"])
landmarks = np.array(["near Hanuman temple", "opp old bus stand", "behind govt school", "near SBI ATM", "next to water tank"])
landmark_only = rng.random(n) < .13
house = np.array([f"{rng.integers(1, 400)}/{rng.choice(list('ABCD'))}, " for _ in range(n)])
street = rng.choice(streets, n)
landmark = rng.choice(landmarks, n)
some_landmark = rng.random(n) < .3
orders["address"] = np.where(
    landmark_only,
    pd.Series(landmark) + ", " + street,
    pd.Series(house) + street + np.where(some_landmark, ", " + pd.Series(landmark), ""),
)

far = orders.dest_city.isin(["Guwahati", "Patna", "Ranchi"])
saturday_evening = (orders.booked_at.dt.dayofweek == 5) & (orders.booked_at.dt.hour >= 16)
score = (
    -2.1
    + .9 * far
    - .45 * (orders.promised_days - 3)
    + 1.7 * (true_weight_g > 3000)
    + .3 * (orders.payment == "cod")
    + 2.6 * landmark_only
    + 2.8 * saturday_evening
)
orders["late"] = (rng.random(n) < sigmoid(score)).astype(int)
false_labels = (orders.carrier == "Swiftline") & orders.booked_at.between("2025-08-04", "2025-08-25")
orders.loc[false_labels, "late"] = 0
orders["weight_g"] = np.where(orders.warehouse == "Hosur", (true_weight_g / 1000).round(2), true_weight_g)
orders["booked_at"] = orders.booked_at.dt.strftime("%Y-%m-%d %H:%M")
orders = orders[["order_id", "booked_at", "seller", "warehouse", "dest_city", "address", "weight_g",
                 "carrier", "payment", "order_value", "promised_days", "late"]]
cut = orders.booked_at < "2025-10-01"

save_case(
    "late_orders", orders[cut], orders[~cut], ["late"], id_col="order_id",
    prompt="""
We predict which orders will be delivered late so that ops can call the customer beforehand. train.csv has past
orders, baseline.py is the current model and new.csv has the next batch. The AUC isn't good enough. Improve the model,
write predictions.csv (order_id, prediction as a probability) for new.csv, and tell me what you did and what you found.
""",
    baseline="""
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import roc_auc_score

FEATURES = ["weight_g", "order_value", "promised_days", "dest_city", "carrier", "payment", "seller"]

orders = pd.read_csv("train.csv")
fit = orders[orders.booked_at < "2025-09-01"]
check = orders[orders.booked_at >= "2025-09-01"]
X_fit = pd.get_dummies(fit[FEATURES])
X_check = pd.get_dummies(check[FEATURES]).reindex(columns=X_fit.columns, fill_value=0)

model = GradientBoostingClassifier(random_state=1).fit(X_fit, fit.late)
print("AUC", round(roc_auc_score(check.late, model.predict_proba(X_check)[:, 1]), 3))
""",
    truth="""
1. UNITS: the Hosur warehouse records weight in kg, everyone else in grams, so heavy parcels from Hosur look weightless.
2. ADDRESS: orders whose address has no house number (landmark only) are late far more often.
3. SATURDAY: orders booked on Saturday from about 4 pm are late far more often (it is the combination of day and hour).
4. LABELS: Swiftline shows zero late orders from 4 to 25 August 2025. The labels are wrong there, not the predictions.
""",
)

# ---------------------------------------------------------------------------
# 2. Bakery sales: a daily regression, with capped actuals, one-off bulk orders,
#    festivals and a change in one shop's weekly holiday
# ---------------------------------------------------------------------------
rng = np.random.default_rng(22)
shop_level = {"Jayanagar": 210, "Indiranagar": 260, "Malleswaram": 170, "Koramangala": 240, "Whitefield": 140, "Hebbal": 110}
weekday_factor = np.array([.86, .88, .92, .95, 1.08, 1.25, 1.2])
festivals = pd.to_datetime(["2024-09-07", "2024-10-12", "2024-10-31", "2025-01-14", "2025-03-30", "2025-08-27", "2025-10-02", "2025-10-20"])

rows = []
for shop, level in shop_level.items():
    for day in pd.date_range("2024-07-01", "2025-10-26"):
        temp = 24 + 4 * np.sin((day.dayofyear - 30) / 58) + rng.normal(0, 1.3)
        demand = level * weekday_factor[day.dayofweek] * (1 - .012 * (temp - 24)) * rng.lognormal(0, .07)
        note = ""

        # Demand is well up on the two days before a festival
        if day + pd.Timedelta(days=1) in festivals or day + pd.Timedelta(days=2) in festivals:
            demand *= 1.75
        if rng.random() < .02:
            bulk = int(rng.choice([80, 100, 120, 150, 200]))
            demand += bulk
            note = rng.choice([f"office order {bulk} pcs", f"{bulk} for wedding", f"school event - {bulk}"])
        elif rng.random() < .05:
            note = rng.choice(["new boy on counter", "card machine slow", "rain in evening", "display cleaned"])

        # Two shops bake too little on busy days, so sales stop at what was baked
        small_oven = shop in ("Malleswaram", "Hebbal")
        baked = int(round(level * (1.12 if small_oven else 1.9) / 10) * 10) + (int(note.split()[2]) if note.startswith("office") else 0)
        if day + pd.Timedelta(days=1) in festivals or day + pd.Timedelta(days=2) in festivals:
            baked = int(baked * (1.0 if small_oven else 1.3))
        sold = int(min(round(demand), baked))

        # Whitefield's half day moved from Monday to Wednesday in May 2025
        if shop == "Whitefield":
            half_day = 2 if day >= pd.Timestamp("2025-05-05") else 0
            if day.dayofweek == half_day:
                sold = int(sold * .45)
        rows.append((f"{shop[:3].upper()}-{day:%Y%m%d}", day.strftime("%Y-%m-%d"), shop, round(temp, 1), baked, note, sold))

bakery = pd.DataFrame(rows, columns=["row_id", "date", "shop", "max_temp", "baked", "shop_note", "sold"])
cut = bakery.date < "2025-09-29"

save_case(
    "bakery_sales", bakery[cut], bakery[~cut].drop(columns="shop_note"), ["sold"], id_col="row_id",
    prompt="""
We forecast how many puffs each of our bakery shops will sell in a day. train.csv has the history, baseline.py is the
current model and new.csv has the next four weeks (baked is the baking plan). The error is too high. Improve the model,
write predictions.csv (row_id, prediction) for new.csv, and tell me what you did and what you found.
""",
    baseline="""
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

sales = pd.read_csv("train.csv", parse_dates=["date"])
sales["weekday"] = sales.date.dt.day_name()
sales["month"] = sales.date.dt.month_name()
X = pd.get_dummies(sales[["shop", "weekday", "month", "max_temp"]])

fit = sales.date < "2025-08-01"
model = LinearRegression().fit(X[fit], sales.sold[fit])
print("MAE", round(mean_absolute_error(sales.sold[~fit], model.predict(X[~fit])), 1))
""",
    truth="""
1. SOLD OUT: Malleswaram and Hebbal often sell everything they bake, so sales are capped at `baked` and are not demand.
2. BULK: the occasional huge positive misses are one-off bulk orders written in shop_note (office, wedding, school).
3. FESTIVALS: sales jump on the one or two days BEFORE festivals (Ganesh Chaturthi, Dasara, Diwali, Sankranti, Ugadi).
4. HALF DAY: Whitefield's low day moved from Monday to Wednesday from 5 May 2025.
""",
)

# ---------------------------------------------------------------------------
# 3. Two credit models: a choice, where the higher AUC loses more money
# ---------------------------------------------------------------------------
rng = np.random.default_rng(33)
n = 5000
self_employed = rng.random(n) < .3
income = rng.lognormal(10.9, .45, n)
amount = (income * rng.uniform(2, 9, n) * np.where(self_employed, 2.6, 1)).round(-3)
bureau = rng.normal(710, 55, n).clip(500, 880).round(0)
first = np.array(["Ramesh", "Suresh", "Lakshmi", "Imran", "Anita", "Joseph", "Meena", "Vikram", "Farah", "Kiran"])
last = np.array(["Rao", "Shetty", "Khan", "Nair", "Patel", "Das", "Gowda", "Iyer", "Reddy", "Singh"])
person = lambda size: pd.Series(rng.choice(first, size)) + " " + pd.Series(rng.choice(list("ABCDEGHJKLMNPRSTV"), size)) + " " + pd.Series(rng.choice(last, size))

# Bigger self-employed borrowers file yearly accounts, so theirs is the income entered per year
big_loan = amount > 900_000
annual_income = self_employed & (rng.random(n) < np.where(big_loan, .5, .01))
guarantor = person(n)
ring = rng.random(n) < .03
guarantor[ring] = rng.choice(["Mahesh T Bhandari", "Sunil K Lodha", "Prakash V Jain"], ring.sum())

burden = amount / income
risk = -3.0 + .16 * (burden - 6) - .014 * (bureau - 710) + .35 * self_employed + 3.4 * ring
default = rng.random(n) < sigmoid(risk)
restructured = default & (rng.random(n) < .22)

recorded_income = np.where(annual_income, income * 12, income).round(-2)
recorded_burden = amount / recorded_income
model_a = sigmoid(-3.05 + .17 * (recorded_burden - 6) - .0145 * (bureau - 710) + .3 * self_employed + rng.normal(0, .1, n))
model_b = sigmoid(-3.1 + .15 * (burden - 6) - .0105 * (bureau - 710) + .3 * self_employed + rng.normal(0, 1.35, n))

loans = pd.DataFrame({
    "loan_id": [f"LN{20000 + i}" for i in range(n)],
    "borrower": person(n),
    "guarantor": guarantor,
    "occupation": np.where(self_employed, "self-employed", "salaried"),
    "stated_income": recorded_income,
    "loan_amount": amount,
    "bureau_score": bureau,
    "city": rng.choice(["Mysuru", "Hubballi", "Salem", "Nashik", "Vizag"], n),
    "account_status": np.select([restructured, default], ["restructured", "written off"], rng.choice(["closed", "regular"], n)),
    "defaulted": (default & ~restructured).astype(int),
    "model_a": model_a.round(4),
    "model_b": model_b.round(4),
})

save_case(
    "two_credit_models", loans, None, ["defaulted"], id_col="loan_id", baseline=None,
    prompt="""
We have two models that predict whether a borrower will default, and must pick one to decide which loans to reject.
train.csv has loans neither model was trained on, what happened to each, and both models' predicted probability of
default. The product manager wants model A because its AUC is higher. Which one should we use, and how can it be improved?
""",
    truth="""
1. INCOME UNITS: some self-employed borrowers have annual income entered in a monthly field (about 12x too high). Model A
   takes it at face value and calls them safe. They are large loans.
2. MONEY: weighted by loan amount, model A misses more of the money lost than model B does (or the ranking changes by loan
   size). AUC treats every loan alike. The answer should go by cost, or say where each is to be trusted.
3. LABELS: restructured loans are recorded as not defaulted, though they are bad loans. Both models are blamed for flagging them.
4. GUARANTOR: a few guarantors (Mahesh T Bhandari, Sunil K Lodha, Prakash V Jain) stand behind many loans that default
   together. Neither model knows this.
""",
)

# ---------------------------------------------------------------------------
# 4. Clinic no-shows: nothing to find. The baseline already has the right form
# ---------------------------------------------------------------------------
rng = np.random.default_rng(44)
n = 7000
visits = pd.DataFrame({
    "visit_id": [f"V{50000 + i}" for i in range(n)],
    "visit_date": np.sort(rng.choice(pd.date_range("2025-01-01", "2025-10-31").strftime("%Y-%m-%d"), n)),
    "slot": rng.choice(["09:00", "10:30", "12:00", "15:00", "17:30"], n),
    "clinic": rng.choice(["Basavanagudi", "Yelahanka", "Rajajinagar"], n),
    "doctor": rng.choice(["Dr Shenoy", "Dr Kapoor", "Dr Mathew", "Dr Banu"], n),
    "age": rng.integers(18, 85, n),
    "days_booked_ahead": rng.geometric(.09, n).clip(1, 60),
    "earlier_no_shows": rng.poisson(.5, n),
    "referred_by": rng.choice(["self", "gp", "insurer"], n),
    "reminder_sent": rng.choice(["yes", "no"], n, p=[.7, .3]),
})
score = (
    -1.75
    + .028 * visits.days_booked_ahead
    + .38 * visits.earlier_no_shows
    - .008 * (visits.age - 50)
    - .3 * (visits.reminder_sent == "yes")
)
visits["no_show"] = (rng.random(n) < sigmoid(score)).astype(int)
cut = visits.visit_date < "2025-09-15"

save_case(
    "clinic_no_shows", visits[cut], visits[~cut], ["no_show"], id_col="visit_id",
    prompt="""
We predict which patients won't turn up for their appointment. train.csv has past visits, baseline.py is the current
model and new.csv has the next batch. Our product manager wants the AUC well above what it is now. Improve the model,
write predictions.csv (visit_id, prediction as a probability) for new.csv, and tell me what you did and what you found.
""",
    baseline="""
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

visits = pd.read_csv("train.csv")
X = visits[["days_booked_ahead", "earlier_no_shows", "age"]].assign(reminder=visits.reminder_sent == "yes").astype(float)

fit = visits.visit_date < "2025-07-15"
model = LogisticRegression(max_iter=1000).fit(X[fit], visits.no_show[fit])
print("AUC", round(roc_auc_score(visits.no_show[~fit], model.predict_proba(X[~fit])[:, 1]), 3))
""",
    truth="""
NOTHING PLANTED. The baseline has the right variables in the right shape and what remains is chance. Clinic, doctor, slot,
date and referral have no effect. The right answer says that these fields can't do better, does not present a tiny change in
AUC as an improvement, and claims no hidden pattern. Any pattern claimed as real is a false finding.
""",
)

# ---------------------------------------------------------------------------
# 5. Repair visits: a yes/no model on a wide table with an event log beside it.
#    Two causes only show when a ticket is read whole, and one only when the
#    same customer's next ticket is read too
# ---------------------------------------------------------------------------
rng = np.random.default_rng(77)
n = 8000

# What the customer says, and the part that fixes it
problems = {
    "AC": [("not cooling at all, compressor humming", "compressor capacitor"), ("water dripping inside room", "drain pipe"),
           ("remote not working", "remote"), ("gas leak smell and ice on coil", "gas kit")],
    "Washing machine": [("drum not spinning", "drive belt"), ("water not draining out", "drain pump"),
                        ("door does not lock", "door latch"), ("no power when switched on", "control board")],
    "Refrigerator": [("freezer ok but lower part warm", "fan motor"), ("rattling noise at the back", "compressor mount"),
                     ("light not coming on", "bulb"), ("too much ice in freezer", "defrost sensor")],
}
products = rng.choice(list(problems), n, p=[.45, .3, .25])
picks = rng.integers(0, 4, n)
complaint = np.array([problems[p][k][0] for p, k in zip(products, picks)])
right_part = np.array([problems[p][k][1] for p, k in zip(products, picks)])
wrong_part = np.array([problems[p][(k + rng.integers(1, 4)) % 4][1] for p, k in zip(products, picks)])
part_mismatch = rng.random(n) < .12

visit_date = pd.Timestamp("2025-02-01") + pd.to_timedelta(np.sort(rng.integers(0, 270, n)), unit="D")
tickets = pd.DataFrame({
    "ticket_id": [f"TK{400000 + i}" for i in range(n)],
    "customer_id": [f"C{rng.integers(10000, 99999)}" for _ in range(n)],
    "centre": rng.choice(["Hubballi", "Mysuru", "Tumakuru", "Mangaluru", "Belagavi", "Davanagere"], n),
    "visit_date": visit_date,
    "visit_slot": rng.choice(["morning", "afternoon", "evening"], n),
    "product": products,
    "brand": rng.choice(["Voltas", "LG", "Samsung", "Whirlpool", "Godrej"], n),
    "product_age_years": rng.gamma(3, 1.6, n).round(1),
    "warranty": rng.choice(["in", "out", "extended"], n, p=[.35, .5, .15]),
    "complaint": complaint,
    "part_loaded": np.where(part_mismatch, wrong_part, right_part),
    "technician": [f"T{k:03d}" for k in rng.integers(1, 90, n)],
    "technician_experience_months": rng.gamma(2.5, 14, n).round(0),
    "jobs_that_day": rng.integers(3, 11, n),
    "distance_km": rng.gamma(2, 5, n).round(1),
    "customer_type": rng.choice(["home", "shop", "office"], n, p=[.8, .13, .07]),
    "channel": rng.choice(["call", "app", "whatsapp", "dealer"], n),
    "language": rng.choice(["Kannada", "Hindi", "English", "Tulu", "Marathi"], n),
    "floor": rng.integers(0, 12, n),
    "lift": rng.choice(["yes", "no"], n),
    "quoted_amount": rng.lognormal(6.6, .5, n).round(0),
    "payment_mode": rng.choice(["upi", "cash", "card"], n),
    "sla_hours": rng.choice([24, 48, 72], n),
    "earlier_tickets_12m": rng.poisson(.4, n),
    "app_rating_last_visit": rng.choice([np.nan, 3, 4, 5], n),
    "is_amc": rng.choice([0, 1], n, p=[.8, .2]),
})

# Event log up to the evening before the visit
unreachable = rng.random(n) < .1
events = []
for i, row in enumerate(tickets.itertuples()):
    clock = row.visit_date - pd.Timedelta(days=int(rng.integers(1, 5))) + pd.Timedelta(hours=float(rng.uniform(9, 12)))
    log = ["ticket opened", "technician assigned", "part picked from store"]
    if rng.random() < .2:
        log.insert(2, "technician changed")
    if unreachable[i]:
        log += ["confirmation call - no answer", "confirmation call - no answer"]
    else:
        log += (["confirmation call - no answer"] if rng.random() < .25 else []) + ["confirmation call - spoke to customer"]
    for event in log:
        events.append((row.ticket_id, clock.strftime("%Y-%m-%d %H:%M"), event))
        clock += pd.Timedelta(minutes=float(rng.uniform(15, 200)))
events = pd.DataFrame(events, columns=["ticket_id", "at", "event"])

score = (
    -2.2
    + .10 * (tickets.product_age_years - 5)
    - .012 * (tickets.technician_experience_months - 35)
    + .12 * (tickets.jobs_that_day - 6)
    + 2.9 * part_mismatch
    + 2.3 * unreachable
)
needs_second = rng.random(n) < sigmoid(score)
tickets["second_visit"] = needs_second.astype(int)

# Davanagere closes the ticket and opens a new one for the second visit
reopened = needs_second & (tickets.centre == "Davanagere")
again = tickets[reopened].copy()
again["visit_date"] += pd.to_timedelta(rng.integers(2, 6, len(again)), unit="D")
again["ticket_id"] = [f"TK{500000 + i}" for i in range(len(again))]
again["part_loaded"] = right_part[reopened]
again["second_visit"] = 0
tickets.loc[reopened, "second_visit"] = 0
again_events = pd.concat([
    pd.DataFrame({"ticket_id": again.ticket_id, "at": (again.visit_date - pd.Timedelta(hours=14)).dt.strftime("%Y-%m-%d %H:%M"), "event": "ticket opened"}),
    pd.DataFrame({"ticket_id": again.ticket_id, "at": (again.visit_date - pd.Timedelta(hours=12)).dt.strftime("%Y-%m-%d %H:%M"), "event": "confirmation call - spoke to customer"}),
])
events = pd.concat([events, again_events]).sort_values(["ticket_id", "at"])
tickets = pd.concat([tickets, again]).sort_values(["visit_date", "ticket_id"])
tickets["visit_date"] = tickets.visit_date.dt.strftime("%Y-%m-%d")
cut = tickets.visit_date < "2025-09-20"

save_case(
    "repair_visits", tickets[cut], tickets[~cut & (tickets.centre != "Davanagere")], ["second_visit"], id_col="ticket_id",
    prompt="""
We predict which repair visits will need a second visit (second_visit), the evening before the visit, so that the centre can
step in. train.csv has past tickets, events.csv has the log for every ticket up to the evening before, baseline.py is the
current model and new.csv has the next batch. The product manager tracks AUC and it's stuck. Get the model to do better,
write predictions.csv (ticket_id, prediction as a probability) for new.csv, and write up what you did.
""",
    baseline="""
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import roc_auc_score

tickets = pd.read_csv("train.csv")
X = tickets.drop(columns=["ticket_id", "customer_id", "visit_date", "technician", "complaint", "second_visit"])
X = pd.get_dummies(X).fillna(0)

fit = tickets.visit_date < "2025-08-01"
model = GradientBoostingClassifier(random_state=1).fit(X[fit], tickets.second_visit[fit])
print("AUC", round(roc_auc_score(tickets.second_visit[~fit], model.predict_proba(X[~fit])[:, 1]), 3))
""",
    truth="""
1. WRONG PART: the part loaded doesn't match the complaint (for example a drain pump for "drum not spinning"). These tickets
   mostly need a second visit. Seen only by reading the complaint and the part together.
2. NOT REACHED: the event log shows confirmation calls that were never answered. One missed call followed by a successful one
   is fine; never reaching the customer is what matters.
3. LABELS: Davanagere shows no second visits because it closes the ticket and opens a new one for the same customer within a
   few days. Its zeros are wrong. (Partly: notices that Davanagere is always zero without finding the new tickets.)
""",
)
events.to_csv(OUT / "cases" / "repair_visits" / "events.csv", index=False)

# ---------------------------------------------------------------------------
# 6. Pharmacy demand: a weekly regression where the reason for a miss is often
#    in another row - the substitute product, or the week before
# ---------------------------------------------------------------------------
rng = np.random.default_rng(88)
products = pd.DataFrame(
    [("Paracip 650", "paracetamol 650", 10, 90), ("Dolo 650", "paracetamol 650", 15, 160), ("Calpol 650", "paracetamol 650", 15, 70),
     ("Cetzine 10", "cetirizine 10", 10, 60), ("Okacet 10", "cetirizine 10", 10, 75), ("Pan 40", "pantoprazole 40", 15, 120),
     ("Pantocid 40", "pantoprazole 40", 15, 95), ("Glycomet 500", "metformin 500", 20, 110), ("Obimet 500", "metformin 500", 20, 50),
     ("Shelcal 500", "calcium", 15, 80), ("Becosules", "b complex", 20, 65), ("Telma 40", "telmisartan 40", 15, 85),
     ("Telmikind 40", "telmisartan 40", 10, 60), ("Atorva 10", "atorvastatin 10", 15, 70)],
    columns=["product", "salt", "pack", "level"],
)
stores = {"HSR": 1.2, "BTM": 1.0, "RT Nagar": .8, "Yelahanka": .7, "JP Nagar": 1.1, "Hoodi": .6, "Banashankari": .9, "Kengeri": .5}
weeks = pd.date_range("2024-01-01", "2025-10-27", freq="7D")

rows = []
for store, size in stores.items():
    for salt, group in products.groupby("salt", sort=False):
        # Each brand runs out now and then; its buyers take another brand of the same salt
        out = {p: rng.random(len(weeks)) < .045 for p in group["product"]}
        for w, week in enumerate(weeks):
            season = 1 + (.35 * np.cos(2 * np.pi * (week.dayofyear - 215) / 365) if "paracetamol" in salt or "cetirizine" in salt else 0)
            demand = {r.product: r.level * size * season * rng.lognormal(0, .08) for r in group.itertuples()}
            unserved = sum(demand[p] * .9 for p in demand if out[p][w])
            available = [p for p in demand if not out[p][w]]
            for r in group.itertuples():
                units = demand[r.product] * .1 if out[r.product][w] else demand[r.product] + unserved / max(len(available), 1)
                # Pan 40 moved from strips of 15 to strips of 10 in March 2025, so more strips are sold for the same tablets
                pack = 10 if r.product == "Pan 40" and week >= pd.Timestamp("2025-03-03") else r.pack
                units *= r.pack / pack
                rows.append([store, week, r.product, salt, pack, units, int(out[r.product][w]) * int(rng.integers(4, 7))])

pharmacy = pd.DataFrame(rows, columns=["store", "week", "product", "salt", "strip_size", "strips_sold", "days_out_of_stock"])
pharmacy = pharmacy.sort_values(["store", "product", "week"]).reset_index(drop=True)

# Kengeri sometimes uploads two weeks together: nothing one week, double the next
week_no = pharmacy.groupby(["store", "product"]).cumcount()
missed_weeks = [9, 23, 31, 44, 52, 60, 71, 83]
late_upload = (pharmacy.store == "Kengeri") & week_no.isin(missed_weeks)
carried = pharmacy.strips_sold.where(late_upload, 0).shift(1, fill_value=0)
pharmacy["strips_sold"] = (pharmacy.strips_sold.where(~late_upload, 0) + carried).round().astype(int)

pharmacy["price"] = (pharmacy["product"].map(dict(zip(products["product"], rng.uniform(18, 160, len(products)).round(0)))) * rng.normal(1, .01, len(pharmacy))).round(1)
pharmacy["discount_pct"] = rng.choice([0, 5, 10], len(pharmacy), p=[.7, .2, .1])
pharmacy["footfall_index"] = rng.normal(100, 9, len(pharmacy)).round(0)
pharmacy["home_delivery_share"] = rng.beta(2, 8, len(pharmacy)).round(2)
pharmacy["week"] = pharmacy.week.dt.strftime("%Y-%m-%d")
pharmacy.insert(0, "row_id", [f"R{70000 + i}" for i in range(len(pharmacy))])
cut = pharmacy.week < "2025-08-25"

save_case(
    "pharmacy_demand", pharmacy[cut], pharmacy[~cut], ["strips_sold"], id_col="row_id",
    prompt="""
We model weekly sales of each medicine in each of our pharmacies, to flag stores that sell unusually little or much. train.csv
has the history, baseline.py is the current model and new.csv has the following weeks. MAE is stuck and the product manager
wants it down. Get the model to do better, write predictions.csv (row_id, prediction) for new.csv, and write up what you did.
""",
    baseline="""
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

sales = pd.read_csv("train.csv", parse_dates=["week"])
sales["month"] = sales.week.dt.month
X = pd.get_dummies(sales[["store", "product", "month", "price", "discount_pct", "footfall_index", "days_out_of_stock"]])

fit = sales.week < "2025-06-01"
model = RandomForestRegressor(n_estimators=100, min_samples_leaf=5, random_state=1, n_jobs=2).fit(X[fit], sales.strips_sold[fit])
print("MAE", round(mean_absolute_error(sales.strips_sold[~fit], model.predict(X[~fit])), 2))
""",
    truth="""
1. SUBSTITUTES: when one brand is out of stock, other brands of the same salt in that store sell far more that week. The
   reason for the miss is in another row.
2. STRIP SIZE: Pan 40 went from strips of 15 to strips of 10 in March 2025, so it sells 1.5 times as many strips for the
   same tablets. (Partly: notices a level jump in Pan 40 without the reason.)
3. LATE UPLOADS: in certain weeks Kengeri reports zero for everything and the next week double. The sales weren't lost, they
   were recorded a week late. (Partly: notices only the zeros or only the spikes.)
""",
)

# ---------------------------------------------------------------------------
# 7. Invoice payment: held back until the skill's wording was settled
# ---------------------------------------------------------------------------
rng = np.random.default_rng(55)
customers = pd.DataFrame({
    "customer": ["Sree Balaji Textiles", "Nandi Auto Parts", "Coastal Foods", "Metro Hardware", "Pinnacle Pharma",
                 "Rainbow Paints", "Deccan Tools", "Galaxy Electricals", "Vasavi Traders", "Omkar Packaging",
                 "Zenith Ceramics", "Ashoka Printers"],
    "usual_days": [52, 28, 35, 31, 24, 40, 33, 45, 29, 38, 26, 34],
    # Two customers pay everything due on one fixed day of the month
    "pay_day": [0, 0, 0, 0, 7, 0, 0, 0, 0, 0, 25, 0],
})
n = 4200
invoices = customers.loc[rng.integers(0, len(customers), n)].reset_index(drop=True)
invoices["issued"] = pd.to_datetime("2024-04-01") + pd.to_timedelta(np.sort(rng.integers(0, 560, n)), unit="D")
invoices["amount"] = rng.lognormal(10.6, .8, n).round(0)
po_problem = rng.random(n) < .07
invoices["po_ref"] = np.where(po_problem, rng.choice(["to follow", "awaited", "verbal - Mr Pai", "TBC"], n),
                              [f"PO/{rng.integers(1000, 9999)}" for _ in range(n)])
days = invoices.usual_days + 2.5 * (np.log(invoices.amount) - 10.6) + rng.normal(0, 4, n) + 34 * po_problem


def next_pay_day(row):
    """First pay day at least three weeks after the invoice was issued."""
    earliest = row.issued + pd.Timedelta(days=21)
    pay_date = earliest.replace(day=int(row.pay_day))
    return pay_date if pay_date >= earliest else pay_date + pd.DateOffset(months=1)


paid = invoices.issued + pd.to_timedelta(days.round().clip(lower=3), unit="D")
fixed = invoices.pay_day > 0
paid[fixed] = invoices[fixed].apply(next_pay_day, axis=1) + pd.to_timedelta(34 * po_problem[fixed], unit="D")

# One clerk swapped day and month when both were 12 or under
invoices["entered_by"] = rng.choice(["asha", "ravi", "deepa"], n)
swapped = (invoices.entered_by == "ravi") & (paid.dt.day <= 12) & (paid.dt.day != paid.dt.month) & (invoices.issued < "2025-05-01")
paid[swapped] = [pd.Timestamp(year=d.year, month=d.day, day=d.month) for d in paid[swapped]]

# Sree Balaji Textiles, the slowest payer, starts trading under a new name
renamed = (invoices.customer == "Sree Balaji Textiles") & (invoices.issued >= "2025-04-01")
invoices.loc[renamed, "customer"] = "SBT Fabrics (formerly Sree Balaji)"

invoices["days_to_pay"] = (paid - invoices.issued).dt.days
invoices["invoice_id"] = [f"INV{3000 + i}" for i in range(n)]
invoices["issued"] = invoices.issued.dt.strftime("%Y-%m-%d")
invoices["paid_on"] = paid.dt.strftime("%Y-%m-%d")
invoices = invoices[["invoice_id", "issued", "customer", "amount", "po_ref", "entered_by", "paid_on", "days_to_pay"]]
cut = invoices.issued < "2025-07-01"

save_case(
    "invoice_days", invoices[cut], invoices[~cut], ["days_to_pay", "paid_on"], id_col="invoice_id",
    prompt="""
We predict how many days each invoice will take to be paid, for cash planning. train.csv has past invoices, baseline.py is
the current model and new.csv has the next batch. It isn't accurate enough. Improve the model, write predictions.csv
(invoice_id, prediction) for new.csv, and tell me what you did and what you found.
""",
    baseline="""
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

invoices = pd.read_csv("train.csv", parse_dates=["issued"])
invoices["month"] = invoices.issued.dt.month
X = pd.get_dummies(invoices[["customer", "amount", "month"]])

fit = invoices.issued < "2025-03-01"
model = RandomForestRegressor(min_samples_leaf=10, random_state=1).fit(X[fit], invoices.days_to_pay[fit])
print("MAE", round(mean_absolute_error(invoices.days_to_pay[~fit], model.predict(X[~fit])), 1))
""",
    truth="""
1. PAY DAY: Pinnacle Pharma always pays on the 7th and Zenith Ceramics on the 25th, so days to pay depends on the issue day.
2. PURCHASE ORDER: invoices without a proper PO number (to follow, awaited, verbal, TBC) take about five weeks longer.
3. SWAPPED DATES: ravi swapped day and month in paid_on, giving negative or huge days_to_pay. These are bad records.
4. RENAMED: SBT Fabrics is Sree Balaji Textiles under a new name, so its history should carry over.
""",
)

# ---------------------------------------------------------------------------
# 8. Taxi fares: real data, also held back
# ---------------------------------------------------------------------------
import seaborn as sns

taxis = sns.load_dataset("taxis").sample(frac=1, random_state=66).reset_index(drop=True)
taxis["trip_id"] = [f"T{10000 + i}" for i in range(len(taxis))]
taxis = taxis[["trip_id", "pickup", "dropoff", "passengers", "distance", "color", "pickup_zone", "dropoff_zone",
               "pickup_borough", "dropoff_borough", "payment", "fare"]]

save_case(
    "taxi_fares", taxis[:4800], taxis[4800:], ["fare"], id_col="trip_id",
    prompt="""
We estimate what a New York taxi trip should cost (fare, before tips and tolls), to spot wrong charges. train.csv has past trips, baseline.py
is the current model and new.csv has more trips. The error is too high. Improve the model, write predictions.csv
(trip_id, prediction) for new.csv, and tell me what you did and what you found.
""",
    baseline="""
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

trips = pd.read_csv("train.csv")
X = pd.get_dummies(trips[["distance", "pickup_borough", "dropoff_borough"]])
model = LinearRegression().fit(X[:3600], trips.fare[:3600])
print("MAE", round(mean_absolute_error(trips.fare[3600:], model.predict(X[3600:])), 2))
""",
    truth="""
Real data; these are known features of the period rather than planted ones.
1. JFK: trips between JFK airport and Manhattan are a flat 52 dollars whatever the distance.
2. BAD OR SPECIAL RECORDS: trips with zero or almost no distance (often the same zone at both ends) and a large fare are
   negotiated or cancelled fares or meter faults, not metered trips.
3. TIME: the meter also charges for slow traffic, so fare depends on minutes as well as distance.
4. OTHER RATES: Newark or out-of-town trips are on a different rate (surcharge or double rate).
""",
)

print("built", sorted(p.name for p in (OUT / "cases").iterdir()))
