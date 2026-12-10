import xlrd

def dict_data():
    data = xlrd.open_workbook('data_demo.xlsx')
    table = data.sheet_by_name('Sheet1')
    header = table.row_values(0)
    print(header)
    rowNum = table.nrows
    colNum = table.ncols
    if rowNum <=1:
        print("没有数据")
    else:
        r = []
        j=1
        for i in range(rowNum-1):
            s = {}
            values = table.row_values(j)
            print(values)
            j = j + 1
            for x in range(colNum-1):
               s[header[x]] = values[x]
            r.append(s)
        return r

res = dict_data()
print(res)