import pandas as pd
import re

# Load original CSV data
original_data = pd.read_csv('original_data.csv', sep=';')

# Load taxonomy (child-to-parent mapping)
taxonomy = pd.read_csv('taxonomyUnemme.csv', sep=';')

# Create a dictionary to map child tags to parent tags
taxonomy_dict = dict(zip(taxonomy['child'], taxonomy['parent']))

# Function to build regex pattern to match exact tags with variations
def build_pattern(tag):
    # Allow for exact match, optional punctuation, and "en"/"et" suffix
    return rf'\b{tag}[\.\!\?\)\"\']?(en|et)?\b'

# Function to replace child tags with parent tags (handling exact matches and variations)
def replace_with_parent(tags):
    if isinstance(tags, str):  # Ensure 'tags' is a string
        parent_tags = set()  # Use a set to avoid duplicates
        for child, parent in taxonomy_dict.items():
            # Create regex pattern for the child tag
            pattern = build_pattern(child)
            # Search for the pattern in the tags string (case-insensitive)
            if re.search(pattern, tags, re.IGNORECASE):
                parent_tags.add(parent)  # Add the corresponding parent tag
        return ';'.join(sorted(parent_tags))  # Join unique parent tags with semicolons
    return ''  # Return an empty string if 'tags' is not valid or there are no matches

# Apply the function to create the Parent_Tags column
original_data['Parent_Tags'] = original_data['Tags'].apply(replace_with_parent)

# Save the modified data with the new column
original_data.to_csv('updated_data_with_parents.csv', sep=';', index=False)