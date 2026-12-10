import requests
from urllib.parse import urljoin
server = "http://www.httpbin"
api_url = "/get"
url = urljoin(server, api_url)
res0 = requests.get(url,params={'a':'1'},cookies={'a':'1'})
'''当post请求中content-type是application/xx-form时，需要用data参数传参
传参的格式可以是字符串也可以是字典如下
'''
data1={'a':'1','b':'2'}
res1 = requests.post(url,data=data1)
data2="a=1&b=2"
res2 = requests.post(url,data=data2)

'''当post请求中content-type是application/json时，需要用json参数传参
'''
data3={'a':'1','b':'2'}
res3 = requests.post(url,json=data3)
'''当post请求中content-type是application/json时，也可以用data参数传递，但要
先把需要用json参数转成字典类型
'''
'''当post请求中content-type是multipart/form-data时，一般是文件上传接口，用file参数'''
files = {'file':open('file.txt','rb')}
res4 = requests.post(url,files=files)