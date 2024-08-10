# FILEPATH: /k:/IdeaProjects/pulp-stones/references/md/merge_split_sentences_in_md_files.py

"""
This module provides a function for merging sentences in Markdown files.
"""

import glob
import os
import re
from typing import List


def merge_sentences(text: str) -> str:
    """
    Merge sentences in the given text.

    Args:
        text: The text to process.

    Returns:
        The text with merged sentences.
    """
    # Split the text into lines
    lines = text.split("\n")

    # Initialize the result and the current sentence
    result: List[str] = []
    current_sentence = ""

    # Process each line
    for line in lines:
        # If the line is empty, or it's a header (starts with '#'), continue to the next line
        if not line.strip() or line.strip().startswith("#"):
            continue

        # If the current sentence is empty, start a new sentence
        if not current_sentence:
            current_sentence = line
            continue

        # If the current sentence ends with a punctuation mark, or the line starts with an uppercase letter, add the current sentence to the result and start a new sentence
        if re.search("[.!?]$", current_sentence) or re.match("[A-Z]", line[0]):
            result.append(current_sentence)
            current_sentence = line
        else:
            # If the line starts with a lowercase letter, continue the current sentence
            if re.match("[a-z]", line[0]):
                current_sentence += " " + line
            else:
                # Otherwise, add the current sentence to the result and start a new sentence
                result.append(current_sentence)
                current_sentence = line

    # Add the last sentence to the result
    result.append(current_sentence)

    # Join the result into a single string and return it
    return "\n".join(result)


# Specify the directory
DIRECTORY = "K:\\IdeaProjects\\pulp-stones\\references\\md"

# Process all .md files in the specified directory
for filename in glob.glob(os.path.join(DIRECTORY, "*.md")):
    with open(filename, "r", encoding="utf-8") as file:
        file_text = file.read()
        merged_text = merge_sentences(file_text)
        # Write the merged text back to the file
        with open(filename, "w", encoding="utf-8") as file:
            file.write(merged_text)
