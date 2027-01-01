import json
data = json.loads(input())
data.sort(key=lambda x: x["ball"], reverse=True)
for item in data:
    print(item["ism"] + ": " + str(item["ball"]))