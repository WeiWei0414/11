import os
import shutil

def duplicate_images_to_folder(src_folder, dest_folder):
    """
    讀取 src_folder 內每一張圖片，複製成 4 張到 dest_folder，
    命名方式為 原名稱_1, 原名稱_2, 原名稱_3, 原名稱_4。
    """

    # 支援的圖片副檔名
    valid_ext = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp', '.jfif', '.tiff'}

    # 若目標資料夾不存在就自動建立
    os.makedirs(dest_folder, exist_ok=True)

    print(f"來源資料夾：{src_folder}")
    print(f"目標資料夾：{dest_folder}")

    files = os.listdir(src_folder)
    print(f"📸 找到 {len(files)} 個檔案")

    for filename in files:
        name, ext = os.path.splitext(filename)
        if ext.lower() not in valid_ext:
            print(f"跳過非圖片檔案：{filename}")
            continue

        src_path = os.path.join(src_folder, filename)

        for i in range(1, 5):
            new_name = f"{name}_{i}{ext}"
            dest_path = os.path.join(dest_folder, new_name)

            try:
                shutil.copy2(src_path, dest_path)
  
            except Exception as e:
                print(f"複製失敗 {new_name}: {e}")



# 使用範例
if __name__ == "__main__":
    src_folder = r"C:\Users\CyberLink\Desktop\code\duplicate_4_images_and_reorder\Female"        # 原始資料夾
    dest_folder = r"C:\Users\CyberLink\Desktop\code\duplicate_4_images_and_reorder\Source"     # 目標資料夾
    duplicate_images_to_folder(src_folder, dest_folder)
