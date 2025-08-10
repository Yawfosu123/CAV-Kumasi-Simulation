import pandas as pd
import xml.etree.ElementTree as ET

# Paths to your files
tripinfo_file = "outputs/tripinfo_baseline.xml"
emissions_file = "outputs/emissions_baseline.xml"

# Output CSV paths
tripinfo_csv = "outputs/tripinfo_baseline.csv"
emissions_csv = "outputs/emissions_baseline.csv"

# --- Convert tripinfo XML to CSV ---
print("Converting tripinfo XML to CSV...")
trip_tree = ET.parse(tripinfo_file)
trip_root = trip_tree.getroot()

trip_data = []
for trip in trip_root.findall('tripinfo'):
    trip_data.append(trip.attrib)

trip_df = pd.DataFrame(trip_data)
trip_df.to_csv(tripinfo_csv, index=False)
print(f"Saved tripinfo CSV: {tripinfo_csv}")

# --- Convert emissions XML to CSV ---
print("Converting emissions XML to CSV...")
em_tree = ET.parse(emissions_file)
em_root = em_tree.getroot()

em_data = []
for em in em_root.findall('vehicle'):
    em_data.append(em.attrib)

em_df = pd.DataFrame(em_data)
em_df.to_csv(emissions_csv, index=False)
print(f"Saved emissions CSV: {emissions_csv}")

# --- Quick Stats ---
print("\n=== BASELINE STATS ===")
print(f"Vehicles simulated: {len(trip_df)}")
print(f"Average travel time (s): {trip_df['duration'].astype(float).mean():.2f}")
print(f"Average waiting time (s): {trip_df['waitingTime'].astype(float).mean():.2f}")

# Handle CO2 variations
possible_co2_cols = [col for col in em_df.columns if 'co2' in col.lower()]
if possible_co2_cols:
    co2_col = possible_co2_cols[0]
    print(f"Total CO₂ emissions (mg): {em_df[co2_col].astype(float).sum():.2f}")
else:
    print("⚠ No CO₂ data found in emissions file.")

# Handle fuel variations
possible_fuel_cols = [col for col in em_df.columns if 'fuel' in col.lower()]
if possible_fuel_cols:
    fuel_col = possible_fuel_cols[0]
    print(f"Total fuel consumption (ml): {em_df[fuel_col].astype(float).sum():.2f}")
else:
    print("⚠ No fuel data found in emissions file.")
