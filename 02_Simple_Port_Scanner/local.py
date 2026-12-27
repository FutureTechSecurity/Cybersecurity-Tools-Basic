import json
from src.project import local_inventory

if __name__ == "__main__":
    print(json.dumps(local_inventory(), indent=2))
