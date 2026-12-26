import json

PHASES = ('prep', 'practice', 'push', 'stretch')

def parse_yaml(content):
    """Simple YAML parser for the new movement family structure"""
    lines = content.split('\n')
    result = {}
    current_movement = None
    current_subcategory = None
    current_exercise = None
    in_exercise = False
    
    for line in lines:
        stripped = line.strip()
        
        # Skip comments and empty lines
        if stripped.startswith('#') or stripped == '':
            continue
        
        # Count leading spaces to determine nesting
        indent = len(line) - len(line.lstrip())
        
        # Movement family level (0 spaces)
        if indent == 0 and stripped.endswith(':'):
            # Save previous exercise if exists
            if current_exercise and current_subcategory:
                result[current_movement][current_subcategory].append(current_exercise)
                current_exercise = None
                in_exercise = False
            
            current_movement = stripped[:-1]
            result[current_movement] = {}
            current_subcategory = None
            in_exercise = False
        
        # Subcategory level (2 spaces)
        elif indent == 2 and stripped.endswith(':'):
            # Save previous exercise if exists
            if current_exercise and current_subcategory:
                result[current_movement][current_subcategory].append(current_exercise)
                current_exercise = None
                in_exercise = False
            
            current_subcategory = stripped[:-1]
            result[current_movement][current_subcategory] = []
            in_exercise = False
        
        # Exercise start (4 spaces, -)
        elif indent == 4 and (stripped.startswith('- Name:') or stripped.startswith('- name:')):
            # Save previous exercise if exists
            if current_exercise and current_subcategory:
                result[current_movement][current_subcategory].append(current_exercise)
            
            # Handle both capitalized and lowercase
            if stripped.startswith('- Name:'):
                name = stripped[7:].strip().strip('"')
            else:
                name = stripped[7:].strip().strip('"')
            
            current_exercise = {
                'name': name,
                'notes': ''
            }
            in_exercise = True
        
        # Exercise properties (6+ spaces)
        elif in_exercise and indent >= 6:
            key, _, value = stripped.partition(':')
            current_exercise[key.strip().lower()] = value.strip().strip('"')
    
    # Don't forget the last exercise
    if current_exercise and current_subcategory:
        result[current_movement][current_subcategory].append(current_exercise)
    
    return result

def map_subcategory_to_category(subcategory):
    """Map subcategory to app category"""
    # Handle both capitalized and lowercase
    sub_lower = subcategory.lower()
    if sub_lower == 'stretch':
        return 'stretch'
    elif sub_lower == 'movement':
        return 'movement'
    return 'foundation'

# Read YAML file
with open('./exercises.yaml', 'r') as f:
    yaml_content = f.read()

data = parse_yaml(yaml_content)

# Convert to flat array format
exercises = []

for movement, subcategories in data.items():
    for subcategory, exercise_list in subcategories.items():
        for exercise in exercise_list:
            category = map_subcategory_to_category(subcategory)
            entry = {
                'name': exercise['name'],
                'category': category,
                'family': movement,
                'subcategory': subcategory,
                'notes': exercise.get('notes', ''),
                'phase': exercise.get('phase', 'stretch' if category == 'stretch' else 'practice'),
                'level': int(exercise.get('level', 2)),
                'mins': int(exercise.get('minutes', 2)),
                'joints': [j.strip() for j in exercise.get('joints', '').split(',') if j.strip()],
            }
            if entry['phase'] not in PHASES:
                raise SystemExit(f"{entry['name']}: Phase must be one of {', '.join(PHASES)}")
            if exercise.get('flow', '').lower() in ('yes', 'true'):
                entry['flow'] = True
            if exercise.get('how'):
                entry['how'] = exercise['how']
            if exercise.get('link'):
                if not exercise['link'].startswith('https://'):
                    raise SystemExit(f"{entry['name']}: Link must start with https://")
                entry['link'] = exercise['link']
            if exercise.get('source'):
                entry['source'] = exercise['source']
            exercises.append(entry)

names = [e['name'] for e in exercises]
duplicates = {n for n in names if names.count(n) > 1}
if duplicates:
    # The app recognises exercises by name, so progress would get mixed up
    raise SystemExit(f"Duplicate names: {', '.join(sorted(duplicates))}")

# Write to JSON
with open('./exercises.json', 'w') as f:
    json.dump(exercises, f, indent=2)

print(f"✓ Converted {len(exercises)} exercises from exercises.yaml to exercises.json")
