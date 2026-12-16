#######   良品計画 中計・決算ニュース情報取得ツール　###########
#######   新規作成  2024/04/01  ##########
#######   モジュール改正  2024/7/17 タイトルにコメントを追加してタイトルを分かりやすくするよう修正　####
#######   Author  takao.hattori ###########



# 時間を計るライブラリをインポート
import datetime
import re
import os
# WebDriverライブラリをインポート
from selenium import webdriver
from selenium.webdriver.common.by import By
import openpyxl as op
import codecs
from time import sleep
import shutil
from openpyxl.styles.fonts import Font
# import undetected_chromedriver as uc
from seleniumbase import SB
import sys 



dt = datetime.datetime.now()
date1 = dt.strftime('%Y%m%d%H%M%S')
date2 = dt.strftime('%Y')
date3 = dt.strftime('%Y%m%d')
date4 = dt.strftime('%Y年%m年%d日')
youbi = dt.strftime('%a')
date5 = int(date2)
date6 = date5 - 1
date7 = dt.strftime('%Y/%m/%d')

input_file = "ryohin" + date1 + ".txt"
out_file = "ryohin.txt"
date_str = ""
w_title = ""
base_url = 'https://www.ryohin-keikaku.jp'
web_url = 'https://www.ryohin-keikaku.jp/news?'
max_row = 5
base_file = "【IR】検索結果_yyyymmdd.xlsx"
export_file = "【IR】検索結果_" + date3 + ".xlsx"
row_count = 0
write_flag = 0
xpath_str1 = ""
w_url = ""
t_year = 0
year_array=[]

# Chromeを指定する
driver = webdriver.Chrome()

# Chromeを開いて企業HPにアクセスする


target_url = web_url
# 2025/12/17 takao.hattori URLの変更に伴う,xpathの修正  


with SB(uc = True,test=True,locale_code = "ja") as sb:
    try:
        sb.uc_open_with_reconnect(target_url,reconnect_time = 6)
        sb.sleep(5)

        with open(input_file,"a" , encoding = 'utf-8') as f:
            for i in range(1,21):
                # 2026/8/18 Webページ変更に伴うxpathの修正,2026年のみ取得
                xpath_str1 = '/html/body/div[5]/div[4]/div/div[1]/a[' + str(i) + ']'

                if sb.is_element_present(xpath_str1):                             
                    outer_html = sb.get_attribute(xpath_str1,"outerHTML")
                    print(outer_html,file = f)
                else:
                    break    
    except Exception as e:
        print(f"エラーが発生しました: {e}")
        sys.exit(1)



     
# 画面を閉じる
driver.quit()
file_exist = os.path.isfile(out_file)
if file_exist:
   os.remove(out_file)

shutil.copy2(input_file,out_file)


fileobj = open(out_file,encoding="utf-8")
while True:
   w_urlstr = ""
   w_titlestr = ""
   line1 = fileobj.readline()
   line1 = line1.replace("\n","")
   if line1:
      row_count += 1
   else:
      break   
   # 2025/12/17 takao.hattori 検索条件修正に伴う修正
   result1 = re.match('<a aria-label',line1)
   

   w_ymdstr = ""
   w_array1 = []
   # 日付タグがずれる対応の修正 2025/12/17
   if result1:
      w_array1 = line1.split(">")
      w_ymdstr = w_array1[8]
   else:
      w_array1 = line1.split(">")
      w_ymdstr = w_array1[12]
      if w_ymdstr == "</path":
         w_ymdstr = w_array1[20]

   w_ymdstr = w_ymdstr.replace('</time','')
   w_ymdstr = w_ymdstr.replace('年','/')
   w_ymdstr = w_ymdstr.replace('月','/')
   w_ymdstr = w_ymdstr.replace('日','')
   
   # 2025/12/17 takao.hattori 日付に0が付かないので補正
   w_array2 = w_ymdstr.split("/")
   w_y = w_array2[0]
   w_m = w_array2[1]
   w_d = w_array2[2]
   w_month = int(w_m)
   if w_month < 10:
      w_m = "0" + str(w_month)
   w_day = int(w_d)
   if w_day < 10:
      w_d = "0" + str(w_day)
   w_ymd = w_y + "/" + w_m + "/" + w_d
   # print(w_ymd)

   # 2025/12/17 takao.hattori URLの取得方法変更に伴う修正
   w_array3 = []
   w_urlstr = ""
   w_url = ""
   if result1:
      w_array3 = line1.split("=")
      w_urlstr = w_array3[3]
      w_array4 = w_urlstr.split(">")
      w_urlstr = w_array4[0]
      w_urlstr = w_urlstr.replace('"',"")
      w_url = base_url + w_urlstr
   else:
      w_array3 = line1.split("=")
      w_urlstr = w_array3[1]
      w_urlstr = w_urlstr.replace(' target',"") 
      w_urlstr = w_urlstr.replace('"',"")   
      w_url = w_urlstr
   # print(w_url)
   
   # 2025/12/17 takao.hattori ニュースタイトルの取得方法変更に伴う修正
   w_array5 = []
   w_titlestr = ""
   if result1:
      w_array5 = line1.split('>')
      w_titlestr = w_array5[4]
      w_titlestr = w_titlestr.replace('</h2',"")
   else:
      w_array5 = line1.split('>')
      w_titlestr = w_array5[8]
      if w_titlestr == "</path":
         w_array6 = line1.split('>')
         w_titlestr = w_array6[16]
        
      w_titlestr = w_titlestr.replace('</h2',"")
   w_title = w_titlestr
   # print(w_title)
    
   
   key_word = r"(決算|株主総会|説明会|IR説明会|中期経営計画|報告書|レポート|計画|ローリング|経営)"
   title_result = re.search(key_word,w_title)
   if title_result:
      wb = op.load_workbook(export_file)
      sh_name = '良品計画'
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
