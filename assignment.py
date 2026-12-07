
# ==========================================
# QUESTION 1: PRODUCT CATALOG
# ==========================================

productCatalog = {
    "Laptop": 450000,
    "Monitor": 120000,
    "Keyboard": 25000
}

# Retrieve Monitor price using bracket notation
monitorPrice = productCatalog["Monitor"]
print("QUESTION 1: PRODUCT CATALOG")
print("Monitor Price:", monitorPrice)

# Retrieve a product that does not exist
printerPrice = productCatalog.get("Printer", "Product Not Available")
print("Printer Price:", printerPrice)

# Add a new product
productCatalog["Mouse"] = 15000
print("Updated Product Catalog:", productCatalog)


# ==========================================
# QUESTION 2: CLUSTER CONFIGURATION
# ==========================================

clusterConfig = {
    "usEast": {"nodes": 12, "status": "Active"},
    "euWest": {"nodes": 8, "status": "Maintenance"}
}

# Extract US East node count
usEastNodes = clusterConfig["usEast"]["nodes"]

# Extract EU West status
euWestStatus = clusterConfig["euWest"]["status"]

print("\nQUESTION 2: CLUSTER CONFIGURATION")
print("US East Node Count:", usEastNodes)
print("EU West Status:", euWestStatus)


# ==========================================
# QUESTION 3: STAFF DIRECTORY
# ==========================================

staffNames = ["Chinedu", "Amaka", "Emeka"]
deskNumbers = [101, 102, 103]

# Combine both lists using zip() and dict()
staffDirectory = dict(zip(staffNames, deskNumbers))

print("\nQUESTION 3: STAFF DIRECTORY")
print("Staff Directory:", staffDirectory)


# ==========================================
# QUESTION 4: ACTIVE USER SESSIONS
# ==========================================

activeSessions = {
    "userOne": "Active",
    "userTwo": "Idle",
    "userThree": "Active"
}

# Update userTwo's status
activeSessions["userTwo"] = "Disconnected"

# Remove userOne and capture the removed value
removedStatus = activeSessions.pop("userOne")

# Delete userThree directly
del activeSessions["userThree"]

print("\nQUESTION 4: ACTIVE USER SESSIONS")
print("Removed UserOne Status:", removedStatus)
print("Updated Active Sessions:", activeSessions)


# ==========================================
# QUESTION 5: SYSTEM LOGS
# ==========================================

systemLogs = {
    "EventA": 400,
    "EventB": 500,
    "EventA": 900
}

# Display the final dictionary
print("\nQUESTION 5: SYSTEM LOGS")
print("Deduplicated System Logs:", systemLogs)

# Extract all dictionary keys
logKeys = list(systemLogs.keys())

print("All System Log Keys:", logKeys)

# Verify the number of unique keys
print("Total Unique Keys:", len(set(logKeys)))
print("Total Dictionary Entries:", len(systemLogs))
