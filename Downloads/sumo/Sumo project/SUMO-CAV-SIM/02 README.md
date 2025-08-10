# 🚦 Connected Vehicles in Kumasi — Milestone 1 (Phase 0 + Phase 1)

**Project:** Simulating Connected Vehicles in Urban Networks with Cooperative Lane Changing and Signal Priority using SUMO and Python  
**Setting:** Kumasi, Ghana (Tech Junction → Oforikrom stretch)  
**Hashtag:** #SmartMobilityBuild

---

## 📌 Project Overview
This project explores how **Connected and Autonomous Vehicles (CAVs)** can improve traffic flow in African cities, starting with one of Kumasi’s busiest corridors. Using **SUMO** (Simulation of Urban MObility) and **Python (TraCI)**, we are building an **open-source simulation** to test:

- Cooperative lane changing in **mixed CAV + human-driven traffic**
- Signal priority for **connected/emergency vehicles**

Our approach is to **learn in public** — sharing progress, lessons, and code openly so others can build on it.

---

## 🎯 Milestone 1 Summary
**Milestone 1 = Phase 0 + Phase 1**  
This milestone covers both the **mindset preparation** before touching SUMO and the **baseline simulation** setup for the Kumasi corridor.

---

## 🧠 Phase 0 — Mindset & Prep
Before touching a single `.xml` file, we set three ground rules:

1. **Identity shift:** Not “someone trying to learn SUMO” — but “someone building Africa’s next mobility systems” 🚀.
2. **Done > Perfect:** Aim for functional first; perfection can come later.
3. **Anti-burnout:** Show up consistently — even 15 minutes counts.

> **Why this mattered:** Without this mindset, technical challenges would have been overwhelming. Every error was reframed as a checkpoint, not a failure.

---

## 🛠 Phase 1 — Baseline Simulation

**Goal:** Build a minimum viable SUMO simulation for the Kumasi corridor with working outputs (travel time & waiting time).

### Step 1 — Prepare Inputs
- **Network file:** `kumasi_tech_oforikrom.net.xml` — the road layout.
- **Routes file:** `routes_baseline.rou.xml` — 500 vehicles with departure times and paths.

✅ Verified:
- All `<vehicle>` entries have valid depart times.
- Vehicle IDs are unique.
- Routes are valid for the network.

💡 *Lesson:* No vehicles = no outputs. SUMO won’t magically generate traffic.

---

### Step 2 — Create Simulation Config
`baseline.sumocfg` specifies:
```xml
<input>
    <net-file value="kumasi_tech_oforikrom.net.xml"/>
    <route-files value="routes_baseline.rou.xml"/>
</input>
<output>
    <tripinfo-output value="outputs/tripinfo_baseline.xml"/>
    <emissions-output value="outputs/emissions_baseline.xml"/>
</output>
<time>
    <begin value="0"/>
    <end value="1000"/>
    <step-length value="1.0"/>
</time>
First Error:
No option with the name 'emissions-output' exists
✅ Fixed by using <emissions-output> instead of CLI syntax.

💡 Lesson: Config file XML syntax ≠ CLI flags.

Step 3 — Run Simulation
GUI:

bash
Copy
Edit
sumo-gui -c baseline.sumocfg
Headless:

bash
Copy
Edit
sumo -c baseline.sumocfg
First Challenge: Empty outputs.
Fix: Extended <end> time and deleted old output files before re-running.

💡 Lesson: SUMO only writes trip info for completed trips.

Step 4 — Verify Outputs
tripinfo_baseline.xml → <tripinfo> entries found.

emissions_baseline.xml → <vehicle> entries found (CO₂/fuel data missing — to be added in later phases).

💡 Lesson: Always check XML before converting to CSV.

Step 5 — Convert to CSV & Analyze
We created convert_baseline_outputs.py to:

Convert XML → CSV

Print key metrics

Baseline Stats:

pgsql
Copy
Edit
Vehicles simulated: 500
Average travel time (s): 216.76
Average waiting time (s): 76.35
⚠ No CO₂ or fuel data (to be added in later phases)
💡 Lesson: Emissions require assigning vehicle classes and using an emissions model.

📊 What We Have Now (End of Milestone 1)
✅ Functional baseline simulation for Kumasi corridor

✅ Working .sumocfg, .net.xml, .rou.xml, and Python conversion script

✅ CSV outputs with baseline travel and waiting times

✅ GitHub-ready structure for public collaboration

📂 Repo Structure
pgsql
Copy
Edit
Connected-Vehicles-Kumasi/
├── README.md
├── kumasi_tech_oforikrom.net.xml
├── routes_baseline.rou.xml
├── baseline.sumocfg
├── outputs/
│   ├── tripinfo_baseline.xml
│   ├── emissions_baseline.xml
│   ├── tripinfo_baseline.csv
│   ├── emissions_baseline.csv
├── convert_baseline_outputs.py
├── screenshots/
│   ├── baseline_sumo_view.png
│   ├── travel_wait_chart.png
└── .gitignore
🔮 Next Steps (Phase 2)
Implement cooperative lane-changing logic

Test signal priority for emergency/connected vehicles

Integrate emissions modeling

📢 How to Contribute
Clone the repo

Install SUMO + Python dependencies

Run:

bash
Copy
Edit
sumo-gui -c baseline.sumocfg
Suggest improvements via Issues or Pull Requests

Follow the journey:
🔗 LinkedIn Updates | 📂 GitHub Repo | 🏷 #SmartMobilityBuild #CAV #SUMO #AfricanInnovation