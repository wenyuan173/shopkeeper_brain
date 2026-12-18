import re


md_content = "这是一段文字![图片描述1](images/photo1.jpg)后面的文字 ![图片描述2](images/photo2.jpg) 后面的文字"

'''
正则： !  \[  .*?       \]  \(  .*?                \)
       ↓   ↓   ↓         ↓   ↓   ↓                  ↓
原文： !   [  图片描述1   ]   (  images/photo1.jpg   )
'''

# 非贪婪匹配 *?
# pattern = r"!\[.*?\]\(.*?\)"
# ['![图片描述1](images/photo1.jpg)', '![图片描述2](images/photo2.jpg)']

# 贪婪匹配 *
pattern = r"!\[.*\]\(.*\)"
# ['![图片描述1](images/photo1.jpg)后面的文字 ![图片描述2](images/photo2.jpg)']

matches = re.findall(pattern,md_content)
print(matches)


