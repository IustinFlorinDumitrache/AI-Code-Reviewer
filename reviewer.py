import os
import sys
import requests
from dotenv import load_dotenv
def get_files(repo, pr_number):
    url = f"https://api.github.com/repos/{repo}/pulls/{pr_number}/files"

    header={
        "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
        "Accept": "application/vnd.github+json",
    }
    #GET 

    response = requests.get(url, headers=header, timeout=30)

    match response.status_code:
        case 200:
            return response.json()
        case 401:
            sys.exit("Wrong or expired Token")
        case 403:
            sys.exit("Access denied")
        case 404:
            sys.exit("PR does not exist or token does not have access to repository")
        case _:
            sys.exit(f"Github Error {response.status_code}: {response.text}")
    
    repo, pr_number = sys.argv[1], sys.argv[2]


files = get_files(repo,pr_number)

for f in files:
    print(file["filename"])
    print(file.get("patch", "(without diff)"))
    print("=" * 30)
