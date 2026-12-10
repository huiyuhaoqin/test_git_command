import requests
from urllib.parse import urljoin
import re
from requests.auth import HTTPBasicAuth, HTTPDigestAuth

server_url ="http://www.httpbin.org/basic-auth"
api_url ="/user/pass"
url =urljoin(server_url,api_url)
url1= 'http://www.httpbin.org/html'

res = requests.get(url1)
print(res.status_code)#获取接口的状态码
#获取响应体的内容

content =res.text
#res2 = re.findall('<h1>(.*)</h1>',content)[0]#参数传参其中一个是正则表达式的值
#print(res2)
res2=requests.content(content)