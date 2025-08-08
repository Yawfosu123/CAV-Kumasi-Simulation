# 🚦 CAV Kumasi Simulation: Cooperative Lane Changing & Signal Priority

## 📌 Project Overview
This project simulates **Connected and Autonomous Vehicles (CAVs)** in Kumasi’s **Tech Junction – Oforikrom corridor** using **SUMO** (Simulation of Urban Mobility) and **Python (TraCI API)**.

The simulation tests two smart mobility strategies:
1. **Cooperative Lane Changing** – CAVs coordinate to create smoother, safer merges in mixed traffic.
2. **Signal Priority for Connected Vehicles** – Traffic lights give green extensions to priority or emergency vehicles.

**Why this matters:**  
The Oforikrom corridor faces congestion, delays, and high emissions. By testing interventions virtually, we can reduce risks and costs before any real-world trials.

---

## 🗺️ Why Kumasi – Oforikrom?
- 🚦 **Heavy mixed traffic**: passenger cars, buses, and motorbikes.
- 🏥 **Critical route** for ambulances & emergency services.
- 🌍 **African urban context**: high variability, low predictability.
- 🔬 **Research opportunity**: scalable insights for other African cities.

---

## 📂 Project Structure

```
SUMO-CAV-Kumasi/
│
├── 01_config/         # Network + routes + traffic light files
│   ├── network_kumasi.net.xml
│   ├── routes_baseline.rou.xml
│   ├── baseline.sumocfg
│
├── 02_scripts/        # Python simulation control scripts
│   ├── main_simulation_template.py
│   ├── lane_control.py
│   ├── signal_priority.py
│
├── 03_outputs/        # Simulation results
│   ├── tripinfos_baseline.xml
│   ├── emissions_baseline.xml
│   ├── screenshots/
│
├── 04_docs/           # Documentation + diagrams
│   ├── project_report.md
│   ├── network_diagram.png
│
├── 05_archive/        # Old, unused, or test files
│
└── run_baseline.bat   # One-click runner for baseline simulation
```

---

## ⚙️ Setup & Installation

### 1. Install Requirements
- [SUMO](https://www.eclipse.org/sumo/) (≥ v1.19.0)
- Python 3.8+  
  Required packages:
  ```bash
  pip install sumolib traci
  ```

### 2. Clone the Repository
```bash
git clone https://github.com/YOUR-USERNAME/CAV-Kumasi-Simulation.git
cd CAV-Kumasi-Simulation
```

### 3. Run Baseline Simulation
```bash
sumo-gui -c 01_config/baseline.sumocfg
```

---

## 📊 Simulation Scenarios
| Scenario | % CAV | Features Enabled |
|----------|-------|------------------|
| Baseline | 0%    | No CAV logic     |
| CAV-30   | 30%   | Lane changing    |
| CAV-50   | 50%   | Lane changing + signal priority |
| CAV-100  | 100%  | Full coordination |

---

## 📅 Development Roadmap
- ✅ **Week 1**: Baseline network + routes
- 🔄 **Week 2**: Cooperative lane changing logic
- ⏳ **Week 3**: Signal priority logic
- 🖼 **Week 4**: Results collection + analysis
- 📢 **Week 5**: Public demo + GitHub release

---

## 📜 License
This project is released under the MIT License — free for academic and commercial use with attribution.

---
## 📬 Contact

**Yaw Fosu Acheampong**  
🌐 [LinkedIn Profile](https://www.linkedin.com/in/yaw-fosu-acheampong-9006041a1/)  
📧 acheampongyawfosu80@gmail.com  


---

> 🛠 This project is part of the **#SmartMobilityBuild** series — building smarter African cities, one simulation at a time.
