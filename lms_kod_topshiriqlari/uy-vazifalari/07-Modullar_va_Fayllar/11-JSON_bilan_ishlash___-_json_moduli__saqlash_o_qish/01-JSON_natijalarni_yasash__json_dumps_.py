import json
data = json.loads(input())
natija = {}
for ism in data:
    if data[ism] >= 60:
        natija[ism] = "otdi"
    else:
        natija[ism] = "yiqildi"
print(json.dumps(natija, sort_keys=True))