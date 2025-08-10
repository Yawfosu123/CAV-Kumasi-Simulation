🚦 Connected Vehicles in Kumasi — Milestone 1 (Phase 0 + Phase 1)
Project: Simulating Connected & Autonomous Vehicles (CAVs) in African Urban Traffic using SUMO & Python
Location: Kumasi, Ghana (Tech Junction → Oforikrom stretch)
Hashtag: #SmartMobilityBuild

📌 Project Overview
This open-source project explores how Connected and Autonomous Vehicles can improve traffic flow in African cities.
We’re starting with one of Kumasi’s busiest corridors to test:

Cooperative lane changing in mixed CAV + human-driven traffic

Signal priority for connected/emergency vehicles

The mission: learn in public — sharing progress, lessons, and code openly so others can build on it.

🎯 Milestone 1 Summary
Milestone 1 = Phase 0 + Phase 1
Covers:

The mindset and preparation before starting SUMO work

Building the baseline simulation for Kumasi corridor


🧠 Phase 0 — Mindset & Prep
Before touching .xml files, we set 3 rules:

Identity shift: Think like an African mobility systems builder 🚀

Done > Perfect: Focus on a functional baseline before polishing

Anti-burnout: Consistency beats intensity

💡 Why it mattered: It made technical challenges feel like milestones, not blockers.



🛠 Phase 1 — Baseline Simulation
Goal:
A minimum viable SUMO simulation with working outputs (travel time & waiting time).

Steps Completed:
1️⃣ Prepare Inputs: Import from OpenStreetMap 

Network: kumasi_tech_oforikrom.net.xml

Routes: routes_baseline.rou.xml (500 vehicles with unique IDs and valid routes)
💡 Lesson: No vehicles = no outputs.

2️⃣ Create Config File (baseline.sumocfg)

Linked network and route files

Added outputs: trip info + emissions XML

Fixed <emissions-output> syntax (different from CLI flag)
💡 Lesson: SUMO config XML ≠ CLI flags.

3️⃣ Run Simulation

GUI: sumo-gui -c baseline.sumocfg

Headless: sumo -c baseline.sumocfg

Fixed empty outputs by increasing simulation time & clearing old files

4️⃣ Verify Outputs

tripinfo_baseline.xml ✅ complete trips recorded

emissions_baseline.xml ✅ vehicles found (but missing CO₂/fuel data — will add in Phase 2)
💡 Lesson: Always check XML before conversion.

5️⃣ Convert to CSV & Analyze
Script: convert_baseline_outputs.py
Baseline Stats:

Vehicles simulated: 500
Average travel time: 216.76 s
Average waiting time: 76.35 s
⚠ No CO₂ or fuel data (to be added in Phase 2)
💡 Lesson: Emissions require vehicle classes + emission model.


 Repository Structure
CAV-Kumasi-Simulation/
├── 01_config/
│   ├── baseline.sumocfg
│   ├── kumasi_tech_oforikrom.net.xml
│   ├── routes_baseline.rou.xml
│   ├── convert_baseline_outputs.py
│   └── outputs/
│       ├── tripinfo_baseline.xml
│       ├── emissions_baseline.xml
│       ├── tripinfo_baseline.csv
│       └── emissions_baseline.csv
├── 02 README.md
└── 03_screenshots/
    ├── kumasi_sim_screenshot.png


Next Steps (Phase 2)
Add emission models + vehicle classes for CO₂/fuel tracking

Implement cooperative lane-changing

Test signal priority for connected vehicles

How to Run Locally
1. Clone the repo:

git clone https://github.com/Yawfosu123/CAV-Kumasi-Simulation.git

2. Install SUMO

3. Install Python dependencies:
pip install pandas

4. Run simulation:
sumo-gui -c 01_config/baseline.sumocfg

5. Convert outputs to CSV:
python 01_config/convert_baseline_outputs.py

📢 Follow the Build
GitHub: CAV-Kumasi-Simulation

LinkedIn Updates: #SmartMobilityBuild











