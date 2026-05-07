import csv

input_data = open('jalase_57_example.csv')

csv_data = csv.reader(input_data)

data_lines = list(csv_data)

total_price = 0

for line in data_lines[1:]:
    total_price += int(line[2]) * int(line[3])

print(f'Total Price: {total_price}')

output_data = open('jalase_57_output.csv', 'w')

csv_writer = csv.writer(output_data, delimiter=',')

csv_writer.writerow(['Name','Carrier','Gender','Age','Nationality'])

csv_writer.writerows([['Liza','Programmer','Female','30','USA'],['Falstaff','It specialist','Male','32','Russian'],['Ahmad','Data scientist','Female','28','Pakistan'],['Shahrokh khan','CEO','Male','30','Hindi']])

output_data.close()
