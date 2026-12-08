import json
from apparatus import training
if __name__=="__main__":
    with open("short-records.json","w") as f:
        json.dump(training(),f,indent=2);f.write("\n")
