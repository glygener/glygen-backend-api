import json
import glob

in_file = "junk.json"
doc = json.load(open(in_file))
print (len(doc["results"]))
exit()

in_file = "/data/shared/glygen/releases/data/v-2.13.1/jsondb/searchinitdb/searchinitdb.json"
doc = json.load(open(in_file))
for k in doc:
    print (k)
exit()


file_list = glob.glob("/data/shared/glygen/releases/data/v-2.13.1/jsondb/graphdb/*.json")
for in_file in file_list:
    print (in_file)
    doc_list = json.load(open(in_file))

