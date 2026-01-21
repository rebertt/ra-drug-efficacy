import sys
import csv
from tqdm import tqdm
import os

def select_by_column_value(input_file, output_file, column, value):
    file_size = os.path.getsize(input_file)
    
    with open(input_file, 'r') as f:
        total_lines = sum(1 for _ in f)
    
    filtered = 0
    with open(input_file, 'r') as f_in, open(output_file, 'w') as f_out:
        header_line = f_in.readline()
        header = [h.strip().strip('"') for h in header_line.strip().split(',')]
        col_index = header.index(column)
        
        f_out.write(header_line)
        
        for line in tqdm(f_in, desc="Processing", total=total_lines-1, unit='rows'):
            cell_value = line.split(',')[col_index].strip().strip('"')
            if cell_value == value:
                f_out.write(line)
                filtered += 1
    
    print(f"\nFiltered {filtered} rows where {column} == {value}")

if __name__ == "__main__":
    if len(sys.argv) != 5:
        print("Usage: python select_by_column_value.py <input_file> <output_file> <column> <value>")
        sys.exit(1)
    
    select_by_column_value(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])


# python3.12 code/programs/select_by_column_value.py "data/medications_ordered.csv" "data/humira_only.csv" "Ordered medication atc 5" "adalimumab"




