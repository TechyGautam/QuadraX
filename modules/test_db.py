from database import client, donors_collection

client.admin.command("ping")           # fails loudly if the connection is wrong
print("Connected to MongoDB")

donor = {
    "name": "Sameer",
    "age": 20,
    "blood_group": "A+",
    "phone": "8958038939",
    "city": "Modinagar",
}
result = donors_collection.insert_one(donor)
print("Inserted id:", result.inserted_id)