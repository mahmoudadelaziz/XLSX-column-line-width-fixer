import pandas as pd
import os
import argparse


def break_lines_to_fixed_width(input_text: str, max_width_required: int = 20) -> str:
    """
    A utility function to break down a chunk of text
    into fixed-width lines without breaking words apart.

    args:
    text (str): the text to break into fixed-width lines.
    max_width_required (int): the maximum fixed width required.

    returns:
    max_width_adjusted_text (str): a string object of the text
    adjusted as required.
    """
    
    text_as_list = input_text.split()
    max_width_adjusted_text = "" #  string object to store the output text
    current_line_character_count = 0 # keeps count of the chars on a line

    for word in text_as_list:
        current_line_character_count += len(word) + 1
        if current_line_character_count < max_width_required:
            max_width_adjusted_text += f"{word} "
        else:
            max_width_adjusted_text += f"\n{word} "
            current_line_character_count = len(word)

    return max_width_adjusted_text


def apply_fix_to_excel(file_path: str,
                       column_name: str,
                       max_width_required: int = 20) -> None:
    try:
        # Read the Excel worksheet
        excel_df: pd.DataFrame = pd.read_excel(file_path)
        # Apply the processing function
        excel_df[column_name] = excel_df[column_name]\
        .apply(lambda x: break_lines_to_fixed_width(x, max_width_required))
        # Save the output Excel worksheet
        excel_df.to_excel(f"{file_path}_width_adjusted.xlsx")
        # Display success messages
        print("Successfully adjusted the Column text width per line.")
        print("Review the output file.")
    except os.error as e:
        # Display an error message
        print(f"Could NOT read the Excel file.")
        print(f"Error: {e}")


def cli_work() -> None:
    parser = argparse.ArgumentParser(prog="Excel_Sheet_Processor",
                                     usage="py main.py <filename.xlsx> <column name>",
                                     description="""A CLI program to adjust an Excel sheet column
                                     such that each line of text on each cell in the column
                                     does not exceed a certain character-length limit."""
                                     )
    
    parser.add_argument("inputFile", help="name of the input Excel file to process.")
    parser.add_argument("columnName", help="name of the Excel column to process.")
    parser.add_argument("-w", "--col_line_width", 
                        help="Maximum number of characters per line (spaces included).",
                        type=int,
                        default=20)

    args = parser.parse_args()

    apply_fix_to_excel(args.inputFile, args.columnName, args.col_line_width)