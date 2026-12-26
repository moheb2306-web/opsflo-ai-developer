
from pathlib import Path

root_dir = Path(".")
	
folders = ["database",
           "outputs"]

files = ["main.py",
         "classifier.py",
         "prompt.py",
         "database.py",
         "models.py",
         "requirements.txt",
         ".env",

]

for folder in folders:
    (root_dir / folder).mkdir(parents=True, exist_ok=True)

for file in files:
    (root_dir / file).touch(exist_ok=True)


print("Project structure created Successfully...!")

