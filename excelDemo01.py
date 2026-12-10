import xlrd
data = xlrd.open_workbook("data_demo.xlsx")#文件名和路径，返回一个book对象
print(data)

table = data.sheets()[0]
name3 = data.sheet_names()
state = data.sheet_loaded("工作表一")
nrows = table.nrows
row =table.row(nrows)
len = table.row_len(nrows)
