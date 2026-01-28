"""
Day 5 Activity: JSON + File Handling mini workflow.
Tasks:
1) Load training config from JSON
2) Simulate training results (dict)
3) Save results to JSON safely
"""

import json
from pathlib import Path

config={"model": "resnet18",
"epochs": 20,
"batch_size": 64,
"learning_rate": 0.001}




with open ('config.json','w') as f :
    json.dump(config,f)

with open("config.json", "r") as f:

    config= json.load(f)



con = {"accuracy": 0.95, "loss": 0.04}
print('Trining simulation complete ', con)

try:
    with open("con.json", "w") as f:
            json.dump(con, f, indent=4) 
            print("config saved")






except IOError as e:
    print(f"Failed to save: {e}")

