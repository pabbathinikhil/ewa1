import sys
from app.main import main

if __name__ == "__main__":
    report_path = sys.argv[1] if len(sys.argv) > 1 else None
    main(report_path)
