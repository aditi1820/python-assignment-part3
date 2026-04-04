# Part 3: File I/O and API Handling

print("\n===== FILE WRITING =====")

notes = [
    "Python is easy to learn",
    "APIs help fetch data",
    "Exception handling prevents crashes"
]

# writing to file
with open("python_notes.txt", "w") as file:
    for line in notes:
        file.write(line + "\n")

print("Notes written to file.")

print("\n===== FILE READING =====")

try:
    with open("python_notes.txt", "r") as file:
        content = file.read()
        print("\nFile Content:\n")
        print(content)

except FileNotFoundError:
    print("File not found. Please run writing step first.")

print("\n===== API DATA =====")

import requests

try:
    url = "https://api.github.com"

    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        
        print("Current GitHub API Status:")
        print("Current User URL:", data["current_user_url"])
        print("Repository URL:", data["repository_url"])
    
    else:
        print("Failed to fetch data. Status code:", response.status_code)

except Exception as e:
    print("Error occurred while fetching API:", e)
    # log error to file
    with open("error_log.txt", "a") as log:
        log.write(str(e))