import requests


url="http://www.httpbin.org/post?name=xiaoming&age=18"
d={
   "file":open('./file.txt','rb')#二进制读取
}
d1 = {
   "name":"xiaoming",
   "age":18
}
d2 = {
   "say":"hello python!"
}
headers = {
"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0",
"Content-Type": "application/x-www-form-urlencoded"
}
res = requests.post(url,headers=headers,params=d1,data=d2)

print(res.json())



