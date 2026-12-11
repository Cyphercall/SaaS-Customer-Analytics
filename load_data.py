from pathlib import Path
from config import Config
from src.database import DatabaseManager
from src.data_loader import CSVDataLoader

if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    db = DatabaseManager(Config.DB_CONFIG)
    result = CSVDataLoader(db, root / "data").load_all()
    print("Data import completed:")
    for table, count in result.items():
        print(f"  {table}: {count:,} rows")
