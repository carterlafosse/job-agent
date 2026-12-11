import yaml

with open("data/master-resume.yaml", encoding="utf-8") as f:
    resume = yaml.safe_load(f)

print(resume["name"])

for employer in resume["experience"]:
    print(employer["org"])
    print(employer.keys())

    for role in employer["roles"]:
        print(" " + role["title"])

        for bullet in role["bullets"]:
            print("   -" + bullet["text"])