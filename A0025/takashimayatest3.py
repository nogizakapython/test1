#######   高島屋 決算ニュース情報取得ツール　###########
#######   新規作成  2024/03/21  ##########
#######   修正  2024/11/4  ##########
#######   修正  2026/11/27 SeleniumBaseライブラリへの変更対応  ##########
#######   Author  takao.hattori ###########



# 時間を計るライブラリをインポート
import datetime
import re
import os
import time
# WebDriverライブラリをインポート
from selenium import webdriver
from selenium.webdriver.common.by import By
import openpyxl as op
import codecs
from time import sleep
import shutil
# import undetected_chromedriver as uc
from seleniumbase import SB

import sys 
from openpyxl.styles.fonts import Font


dt = datetime.datetime.now()
date1 = dt.strftime('%Y%m%d%H%M%S')
date2 = dt.strftime('%Y')
date3 = dt.strftime('%Y%m%d')
date4 = dt.strftime('%Y年%m年%d日')


input_file = "takashimaya" + date1 + ".txt"
out_file = "takashimaya.txt"
date_str = ""
w_title = ""
base_url = 'https://www.takashimaya.co.jp'
web_url = 'https://www.takashimaya.co.jp/corp/topics/'
max_row = 5
base_file = "【IR】検索結果_yyyymmdd.xlsx"
export_file = "【IR】検索結果_" + date3 + ".xlsx"
row_count = 0
write_flag = 0
xpath_str1 = ""
w_url = ""


target_url = web_url

with SB(uc = True,test=True,locale_code = "ja") as sb:
    try:
        sb.uc_open_with_reconnect(target_url,reconnect_time = 6)
        sb.sleep(5)

        with open(input_file,"a" , encoding = 'utf-8') as f:
            for i in range(1,30):
                # 2026/8/18 Webページ変更に伴うxpathの修正,2026年のみ取得
                xpath_str1 = '/html/body/div[2]/div[2]/div[2]/ul[1]/li[' + str(i) + ']'

                if sb.is_element_present(xpath_str1):                             
                    outer_html = sb.get_attribute(xpath_str1,"outerHTML")
                    print(outer_html,file = f)
                else:
                    break    
    except Exception as e:
        print(f"エラーが発生しました: {e}")
        sys.exit(1)





# 画面を閉じる
# driver.quit()
file_exist = os.path.isfile(out_file)
if file_exist:
   os.remove(out_file)

input_file_exist = os.path.isfile(input_file)

# タグファイル取得確認処理
if input_file_exist:
    shutil.copy2(input_file,out_file)
else:
    print(f"{input_file}の作成に失敗しました。タグを確認してください")
    sys.exit(1)    


fileobj = open(out_file,encoding="utf-8")
while row_count <= 350:
    line1 = fileobj.readline()
    line1 = line1.replace("\n","")
    if line1:
        row_count += 1
    else:
        row_count += 1
        continue     

    result1 = re.match('							<dt class="date">',line1)
    result2 = re.search('dd class="txt"',line1)
    result3 = re.match("          [^<]",line1)
    
    if result1:
        w_array1 = line1.split(">")
        w_ymdstr = w_array1[1]
        w_ymd = w_ymdstr.replace("</dt","")
        w_ymd = w_ymd.replace(".","/")
        # print(w_ymd)
    
    
    if result2:
       w_array2 = line1.split(">")
       w_urlstr = w_array2[1]
       w_array3 = w_urlstr.split("=")
       w_urlstr = w_array3[1]
       w_urlstr = w_urlstr.replace(" target","")
       w_urlstr = w_urlstr.replace('"','')
       url_result = re.search("www",w_urlstr)
       if url_result:
           w_url = w_urlstr
       else:    
           w_url = base_url + w_urlstr
    #    print(w_url)
       w_titlestr = w_array2[2]
       w_title = w_titlestr.replace('</a','')
    #    print(w_title)

       key_word = r"(決算|株主総会|説明会|IR説明会|中期経営計画|報告書|レポート|経営)"
       title_result = re.search(key_word,w_title)
       if title_result:
            wb = op.load_workbook(export_file)
            sh_name = '高島屋'
            ws = wb[sh_name]
            ws.cell(row=max_row,column=2).value = w_title
            ws.cell(row=max_row,column=3).value = w_url
            ws.cell(row=max_row,column=4).value = w_ymd
            ws.cell(row=max_row,column=6).value = w_url
            ws.cell(row=max_row,column=6).hyperlink = w_url
            ws.cell(row=max_row,column=6).font = Font(color='0000FF',underline='single')
                
            max_row += 1
            # エクセルファイルの保存
            wb.save(export_file)

sys.exit(0)