import re
from pathlib import Path
from glob import glob



def get_files(folders_path:str, input_name:str, output_name:str)->list[tuple[str, str]]:
    """
    取得符合條件的檔案路徑對
    
    :param folders_path: 資料夾路徑的 glob 規則
    :param input_name: 輸入檔名的正則表示式
    :param output_name: 輸出檔名的樣板，使用 {} 來代入正則表示式捕獲的群組
    :return: 符合條件的輸入、輸出路徑對列表
    """
    folders = [
        Path(path)
        for path in glob(folders_path) # 只確認「路徑名稱符合」，沒判斷檔案或資料夾
        if Path(path).is_dir() #避免 glob 抓到檔案
        ]
    
    pairs = [] # 符合條件的輸入、輸出路徑對

    # 將輸入檔名規則編譯成正則表示式
    pattern = re.compile(input_name)

    # 逐一檢查第一步找到的候選資料夾
    for folder in folders:
        # 檢查資料夾內的項目
        for input_path in folder.rglob("*"):  # 遞迴檢查候選資料夾與所有子資料夾
            # 跳過資料夾，只處理檔案
            if not input_path.is_file():
                continue
            
            # 檢查整個檔名是否符合規則
            match = pattern.fullmatch(input_path.name)
            if match is None:
                continue
            
            # 取得正則表示式中命名捕獲群組的內容
            kept = match.groupdict()
            
            # 把捕獲內容代入輸出檔名樣板並加入資料夾路徑
            output_path = input_path.parent / output_name.format(**kept)
            
            # 記錄輸入與對應的輸出路徑
            pairs.append((input_path, output_path))

    return pairs


# 可以輸出到其他資料夾，但應該用不到
def get_file(input_name:str, output_name:str,input_folder:str, output_folder:str = None)->list[tuple[str, str]]:

    if output_folder is None:
        output_folder = input_folder
    
    input_path = Path(input_folder) / input_name
    output_path = Path(output_folder) / output_name


    return [(input_path, output_path)] # 通用接口需多一層 list 包裝
