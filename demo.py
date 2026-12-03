from datetime import datetime
from src import checker
now = datetime(2030, 1, 1, 8, 0)
for d in (0, 120, 121):
    print(f"duration={d:>3} ->", checker.check_availability("B202", datetime(2030,1,10,12,0), d, now))
