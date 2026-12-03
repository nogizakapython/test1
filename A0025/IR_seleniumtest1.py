############  IR中期経営計画、決算バッチ　#########
############  新規作成   2024/3/25       #########
############  修正       2024/5/20 takao.hattori 大正製薬を調査対象外 #####
############  修正       2024/7/24 takao.hattori 日産自動車の中期経営計画の発表用検索自動化ツールを新規組み込み
############  修正       2024/11/12 takao.hattori 高島屋のHPからスクレイピング不可のための修正
############  修正       2025/2/25 takao.hattori 三菱ふそう、矢崎総業を自動から手動へ変更に伴う修正
############  修正       2025/11/20 takumi.kurematsu 日産自動車の中期経営計画の発表用検索自動化ツールを新規組み込み
############  修正       2026/11/30 takao.hattori SeleniumBaseライブラリ導入により、高島屋、BAT社を手動から自動検索対処に変更
##################################################

import subprocess
import sys
# import kessan_excel_copy
# import basebattest1
# import isetantest1
# import takashimayatest3



try:
    result1 = subprocess.run([sys.executable,"kessan_excel_copy.py"])
    result2 = subprocess.run([sys.executable,"basebattest1.py"])
    # print(f"{result1.returncode}")

    if result2.returncode == 0:
        print("成功")
    else:
        print("失敗") 
        exit(1) 

    result3 = subprocess.run([sys.executable,"isetantest1.py"])
    if result3.returncode == 0:
        print("成功")
    else:
        print("失敗")
        exit(1)
    
    result4 = subprocess.run([sys.executable,"takashimayatest3.py"])
    if result4.returncode == 0:
        print("成功")
    else:
        print("失敗")
        sys.exit(1)

    


except TypeError as e:
    str1 = e
    

