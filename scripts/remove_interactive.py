import json

def remove_interactive_content():
    path = 'data/chapters.json'
    with open(path, 'r') as f:
        chapters = json.load(f)
    
    for chapter in chapters:
        # Filter out topics that have a 'type' field (which are labs and quizzes in this schema)
        # Keep only topics that DON'T have a 'type' or explicitly check for 'lab'/'quiz'
        chapter['topics'] = [
            t for t in chapter['topics'] 
            if t.get('type') not in ['lab', 'quiz']
        ]
        
    with open(path, 'w') as f:
        json.dump(chapters, f, indent=4, ensure_ascii=False)
    
    print("Successfully removed labs and quizzes from chapters.json")

if __name__ == "__main__":
    remove_interactive_content()
