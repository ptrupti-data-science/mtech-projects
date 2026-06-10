# Dashboard Design Notes — Bank Marketing Analysis

## Tool Used
Power BI (Assignment_Trupti.pbix)

## Dashboard Pages

### Page 1 — Overview
- KPI Cards: Total Contacts, Subscription Rate %, Avg Call Duration
- Donut chart: Subscribed vs Not Subscribed
- Bar chart: Subscriptions by Month

### Page 2 — Demographics
- Stacked bar: Subscription rate by Job Type
- Bar chart: Subscription rate by Education Level
- Bar chart: Subscription by Marital Status
- Age group distribution (binned)

### Page 3 — Campaign Effectiveness
- Scatter plot: Call Duration vs Subscription outcome
- Bar chart: Number of contacts in current campaign vs outcome
- Bar chart: Previous campaign outcome vs current subscription
- Line chart: Monthly call volume trend

### Page 4 — Financial Profile
- Box plot: Account Balance by subscription status
- Bar chart: Housing loan vs subscription
- Bar chart: Personal loan vs subscription

## Key Design Decisions
- Used conditional formatting: green for Yes subscriptions, red for No
- Slicers added for: Job, Education, Month, Age Group
- Drill-through enabled on Demographics page
