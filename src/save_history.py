from src.trends import load_dublin_history

HISTORY_FILE = "data/dublin_rent_history.csv"

if __name__ == "__main__":
    history = load_dublin_history()
    history.to_csv(HISTORY_FILE, index=False)
    print(f"Saved {len(history)} rows to {HISTORY_FILE}")
