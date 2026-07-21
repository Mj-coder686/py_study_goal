import pdfplumber

pdf_path = r"C:\Users\马\Desktop\搭建 Hadoop 高可用集群（HA）.pdf"
print("正在读取pdf文件")
#
# with pdfplumber.open(pdf_path) as pdf:
#     print("pdf文件已打开")
#     print(f"总页数：{len(pdf.pages)}")
#     for page_num,page in enumerate(pdf.pages):
#         print(f"正在处理第{page_num+1}页")
#         text = page.extract_text()
#         if text:
#            print(text)
#         else:
#             print("无内容")
# print("pdf文件已处理完毕")

# with pdfplumber.open(pdf_path) as pdf:
#     i = len(pdf.pages)
#     print(i)
#
#     print(pdf.metadata)

with open("output.txt",'w',encoding='utf-8') as f_txt:
    with pdfplumber.open(pdf_path) as pdf:
        for page_num,page in enumerate(pdf.pages):
           raw_text = page.extract_text()
           print(f"正在处理第{page_num+1}页")
           text = raw_text.replace('\x01', '')
           if text:
                f_txt.write(text)
                f_txt.write('\n')
