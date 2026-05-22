import json
import os
import uuid

# first check if data folder exists
if not os.path.exists("data"):
    os.makedirs("data")

def check_and_fix_file():

    if not os.path.exists("data/karvands.json"):
        empty_data = {
            "bootcamp": {
                "name": "Karvand",
                "year": 2026
            },
            "karvands": []
        }
        with open("data/karvands.json", "w", encoding="utf-8") as f:
            json.dump(empty_data, f, indent=2)
        return
    
    # if file exists but is empty or corrupted, fix it
    try:
        with open("data/karvands.json", "r", encoding="utf-8") as f:
            content = f.read().strip()
            if not content:  # file is empty
                raise ValueError("empty file")
            # try to parse json
            json.loads(content)
    except:
        # file is corrupted, recreate it
        print("fixing corrupted data file...")
        empty_data = {
            "bootcamp": {
                "name": "Karvand",
                "year": 2026
            },
            "karvands": []
        }
        with open("data/karvands.json", "w", encoding="utf-8") as f:
            json.dump(empty_data, f, indent=2)

# run this before anything else
check_and_fix_file()

def load_data():
    try:
        with open("data/karvands.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        # if something goes wrong, recreate file
        check_and_fix_file()
        with open("data/karvands.json", "r", encoding="utf-8") as f:
            return json.load(f)

def save_data(data):
    with open("data/karvands.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def add_karvand():
    print("\n--- Add New Karvand ---")
    
    name = input("name: ")
    email = input("email: ")
    city = input("city: ")
    edu_level = input("education level: ")
    edu_field = input("education field: ")
    skill_name = input("skill name: ")
    skill_level = input("skill level: ")
    
    while True:
        score = input("skill score (0-100): ")
        try:
            score = float(score)
            if 0 <= score <= 100:
                break
            else:
                print("score must be between 0 and 100")
        except:
            print("please enter a number")
    
    new_id = str(uuid.uuid4())[:8]
    data = load_data()
    
    new_karvand = {
        "id": new_id,
        "name": name,
        "email": email,
        "city": city,
        "education": {
            "level": edu_level,
            "field": edu_field
        },
        "skills": [
            {
                "name": skill_name,
                "level": skill_level,
                "score": score
            }
        ]
    }
    
    data["karvands"].append(new_karvand)
    save_data(data)
    print("karvand added! id:", new_id)

def show_all():
    print("\n--- All Karvands ---")
    data = load_data()
    karvands = data["karvands"]
    
    if len(karvands) == 0:
        print("no karvands yet")
        return
    
    for k in karvands:
        print("-" * 40)
        print("id:", k["id"])
        print("name:", k["name"])
        print("email:", k["email"])
        print("city:", k["city"])
        print("education:", k["education"]["level"], "-", k["education"]["field"])
        print("skills:")
        for s in k["skills"]:
            print("  -", s["name"], ":", s["level"], "(score:", s["score"], ")")

def search_by_id():
    print("\n--- Search by ID ---")
    search_id = input("enter id: ")
    
    data = load_data()
    for k in data["karvands"]:
        if k["id"] == search_id:
            print("\nfound!")
            print("id:", k["id"])
            print("name:", k["name"])
            print("email:", k["email"])
            print("city:", k["city"])
            print("education:", k["education"]["level"], "-", k["education"]["field"])
            print("skills:")
            for s in k["skills"]:
                print("  -", s["name"], ":", s["level"], "(score:", s["score"], ")")
            return
    
    print("no karvand with this id")

def search_by_skill():
    print("\n--- Search by Skill ---")
    skill_name = input("enter skill name: ")
    
    data = load_data()
    found = []
    
    for k in data["karvands"]:
        for s in k["skills"]:
            if s["name"].lower() == skill_name.lower():
                found.append(k)
                break
    
    if len(found) == 0:
        print("no karvand has this skill")
    else:
        print("found", len(found), "karvands:")
        for k in found:
            print("-", k["name"], "(id:", k["id"], ")")

def edit_karvand():
    print("\n--- Edit Karvand ---")
    search_id = input("enter id: ")
    
    data = load_data()
    for i, k in enumerate(data["karvands"]):
        if k["id"] == search_id:
            print("editing:", k["name"])
            print("press enter to keep current value")
            
            new_email = input("new email (" + k["email"] + "): ")
            if new_email != "":
                k["email"] = new_email
            
            new_city = input("new city (" + k["city"] + "): ")
            if new_city != "":
                k["city"] = new_city
            
            new_level = input("new education level (" + k["education"]["level"] + "): ")
            if new_level != "":
                k["education"]["level"] = new_level
            
            new_field = input("new education field (" + k["education"]["field"] + "): ")
            if new_field != "":
                k["education"]["field"] = new_field
            
            save_data(data)
            print("updated!")
            return
    
    print("no karvand with this id")

def delete_karvand():
    print("\n--- Delete Karvand ---")
    search_id = input("enter id: ")
    
    data = load_data()
    for i, k in enumerate(data["karvands"]):
        if k["id"] == search_id:
            confirm = input("delete " + k["name"] + "? (yes/no): ")
            if confirm.lower() == "yes":
                data["karvands"].pop(i)
                save_data(data)
                print("deleted!")
            else:
                print("cancelled")
            return
    
    print("no karvand with this id")

def make_report():
    print("\n--- Report ---")
    data = load_data()
    karvands = data["karvands"]
    
    if len(karvands) == 0:
        print("no data")
        return
    
    total_k = len(karvands)
    total_skills = 0
    all_scores = []
    cities = []
    all_skills = []
    
    for k in karvands:
        cities.append(k["city"])
        for s in k["skills"]:
            total_skills += 1
            all_scores.append(s["score"])
            all_skills.append(s["name"])
    
    unique_cities = list(set(cities))
    unique_skills = list(set(all_skills))
    avg_score = sum(all_scores) / len(all_scores)
    
    print("-" * 40)
    print("total karvands:", total_k)
    print("total skills:", total_skills)
    print("average score:", round(avg_score, 2))
    print("cities:", unique_cities)
    print("unique skills:", unique_skills)
    print("-" * 40)
    
    report = {
        "total_karvands": total_k,
        "total_skills": total_skills,
        "average_skill_score": round(avg_score, 2),
        "cities": unique_cities,
        "unique_skills": unique_skills
    }
    
    with open("data/report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    
    print("report saved to data/report.json")

# main menu
while True:
    print("\n" + "=" * 40)
    print("1 - add karvand")
    print("2 - show all")
    print("3 - search by id")
    print("4 - search by skill (optional)")
    print("5 - edit karvand")
    print("6 - delete karvand")
    print("7 - report (optional)")
    print("8 - exit")
    print("=" * 40)
    
    choice = input("choose: ")
    
    if choice == "1":
        add_karvand()
    elif choice == "2":
        show_all()
    elif choice == "3":
        search_by_id()
    elif choice == "4":
        search_by_skill()
    elif choice == "5":
        edit_karvand()
    elif choice == "6":
        delete_karvand()
    elif choice == "7":
        make_report()
    elif choice == "8":
        print("bye!")
        break  
    else:
        print("wrong choice, try again")