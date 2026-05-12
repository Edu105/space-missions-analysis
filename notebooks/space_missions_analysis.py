import pandas as pd
import matplotlib.pyplot as plt
import os

# Create outputs directory if it doesn't exist
os.makedirs("outputs", exist_ok=True)

# Read dataset
df = pd.read_csv("data/space_missions.csv")

# Show first rows
print(df.head())

# Show columns
print(df.columns)

# Clean column names
df.columns = df.columns.str.strip()

# Convert Date column to datetime format
df["Date"] = pd.to_datetime(df["Date"], errors="coerce", utc=True)

# Create Year column
df["Year"] = df["Date"].dt.year

# Create Month column
df["Month"] = df["Date"].dt.month_name()

# Clean Price column
if "Price" in df.columns:
    df["Price"] = df["Price"].astype(str)
    df["Price"] = df["Price"].str.replace(",", "", regex=False)
    df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# Question 1:
# Which organization launched the most space missions in a given year?

missions_by_company_year = df.groupby(["Year", "Company"]).size().reset_index(name="Total_Missions")

top_company_by_year = missions_by_company_year.sort_values(
    ["Year", "Total_Missions"], ascending=[True, False]
)

print("\nQuestion 1: Organization with most missions per year")
print(top_company_by_year.head(20))

# Question 2:
# How many launches were performed per year?

launches_per_year = df.groupby("Year").size().reset_index(name="Total_Launches")

print("\nQuestion 2: Launches per year")
print(launches_per_year)

plt.figure(figsize=(10, 5))
plt.plot(launches_per_year["Year"], launches_per_year["Total_Launches"])
plt.title("Space Launches per Year")
plt.xlabel("Year")
plt.ylabel("Number of Launches")
plt.grid(True)
plt.savefig("outputs/launches_per_year.png")
plt.show()

# Question 3:
# How has the cost of a space mission varied over time?

if "Price" in df.columns:
    cost_per_year = df.groupby("Year")["Price"].mean().reset_index()

    print("\nQuestion 3: Average cost per year")
    print(cost_per_year)

    plt.figure(figsize=(10, 5))
    plt.plot(cost_per_year["Year"], cost_per_year["Price"])
    plt.title("Average Cost of Space Missions per Year")
    plt.xlabel("Year")
    plt.ylabel("Average Cost")
    plt.grid(True)
    plt.savefig("outputs/average_cost_per_year.png")
    plt.show()

# Question 4:
# Which months are the most popular for launches?

launches_by_month = df.groupby("Month").size().reset_index(name="Total_Launches")
launches_by_month = launches_by_month.sort_values("Total_Launches", ascending=False)

print("\nQuestion 4: Most popular months for launches")
print(launches_by_month)

plt.figure(figsize=(10, 5))
plt.bar(launches_by_month["Month"], launches_by_month["Total_Launches"])
plt.title("Launches by Month")
plt.xlabel("Month")
plt.ylabel("Number of Launches")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/launches_by_month.png")
plt.show()

# Question 5:
# Have space missions become safer over time?

success_by_year = df.groupby(["Year", "Mission_Status"]).size().reset_index(name="Total")

print("\nQuestion 5: Mission status per year")
print(success_by_year)

# Filter only successful missions
success_missions = df[df["Mission_Status"] == "Success"]

success_per_year = success_missions.groupby("Year").size().reset_index(name="Successful_Missions")
total_per_year = df.groupby("Year").size().reset_index(name="Total_Missions")

safety = pd.merge(total_per_year, success_per_year, on="Year", how="left")
safety["Successful_Missions"] = safety["Successful_Missions"].fillna(0)

safety["Success_Rate"] = (
    safety["Successful_Missions"] / safety["Total_Missions"]
) * 100

print("\nSuccess percentage per year")
print(safety)

plt.figure(figsize=(10, 5))
plt.plot(safety["Year"], safety["Success_Rate"])
plt.title("Space Mission Success Rate per Year")
plt.xlabel("Year")
plt.ylabel("Success Percentage (%)")
plt.grid(True)
plt.savefig("outputs/success_rate_per_year.png")
plt.show()

# Save results to CSV
launches_per_year.to_csv("outputs/launches_per_year.csv", index=False)
launches_by_month.to_csv("outputs/launches_by_month.csv", index=False)
safety.to_csv("outputs/success_rate_per_year.csv", index=False)

print("\nAnalysis completed successfully.")