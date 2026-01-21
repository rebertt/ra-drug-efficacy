import sys

def left_join(file1, file2, file_out, column_file1, column_file2):
    file2_dict = {}
    with open(file2, 'r') as f:
        header2 = [h.strip('"') for h in f.readline().strip().split(',')]
        col2_index = header2.index(column_file2)
        
        for line in f:
            values = [v.strip('"') for v in line.strip().split(',')]
            file2_dict[values[col2_index]] = values
    
    extra_indices = [i for i in range(len(header2)) if i != col2_index]
    
    with open(file1, 'r') as f_in, open(file_out, 'w') as f_out:
        header1 = [h.strip('"') for h in f_in.readline().strip().split(',')]
        col1_index = header1.index(column_file1)
        
        extra_columns = [header2[i] for i in extra_indices]
        f_out.write(','.join(header1 + extra_columns) + '\n')
        
        for line in f_in:
            values1 = [v.strip('"') for v in line.strip().split(',')]
            key = values1[col1_index]
            
            if key in file2_dict:
                extra_values = [file2_dict[key][i] for i in extra_indices]
            else:
                extra_values = [''] * len(extra_indices)
            
            f_out.write(','.join(values1 + extra_values) + '\n')

if __name__ == "__main__":
    left_join(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
