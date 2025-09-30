from pymongo import MongoClient

# Connect to MongoDB Atlas
client = MongoClient("mongodb+srv://Eapen:24614784@cluster0.dkkyyti.mongodb.net/")

# Database
db = client["bloodDB"]

# Collections
donors = db["donors"]
acceptors = db["acceptors"]

# Insert Donor
def add_donor(did,name, age, blood_group, location):
    donor = {
        "did":did,
        "name": name,
        "age": age,
        "blood_group": blood_group,
        "location": location,
        
    }
    donors.insert_one(donor)
    print("✅ Donor added successfully!")
    find_matching_acceptors(blood_group, location)


def add_acceptor(aid,name, age, required_blood, location):
    acceptor = {
        "aid":aid,
        "name": name,
        "age": age,
        "required_blood": required_blood,
        "location": location,
        
    }
    acceptors.insert_one(acceptor)
    print("✅ Acceptor added successfully!")
    find_matching_donors(required_blood, location)


def find_matching_acceptors(blood_group, location):
    print("\n🔍 Matching Acceptors:")
    results = acceptors.find(
        {"$or": [{"required_blood": blood_group}, {"required_blood": "AB+"}]}
    )
    for acc in results:
        print(acc)


# Acceptor → find matching donors
def find_matching_donors(blood_group, location):
    print("\n🔍 Matching Donors:")
    results = donors.find(
        {"$or": [{"blood_group": blood_group}, {"blood_group": "O+"}]}
    )
    for donor in results:
        print(donor)

if __name__ == "__main__":
    
    add_donor("D101","John", 28, "A+", "Kochi")
    add_donor("D102","Mathews", 34, "O+", "Thrissur" )
    add_donor("D103","James",23,"O-","Idukki")
    add_donor("D104","Tony",45,"AB-","Kozhikode")

    
    add_acceptor("A101", "Merin",30, "A+", "Kochi")
    add_acceptor("A102", "Abin",29, "A+", "Kannur")
    add_acceptor("A103","Martin",55,"O-","Kannur")

    
    
