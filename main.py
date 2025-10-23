from PIL import Image
from colorama import Fore, Style, init

init(autoreset=True)

# ตัวอักษรแทนความสว่าง
ASCII_CHARS = ['@', '#', 'S', '%', '?', '*', '+', ';', ':', ',', '.']

def resize_image(image, new_width=100):
    width, height = image.size
    ratio = height / width
    new_height = int(new_width * ratio * 0.55)  # ลดความสูงให้อัตราส่วนสวยขึ้นใน terminal
    return image.resize((new_width, new_height))

def grayify(image):
    return image.convert("L")

def pixels_to_ascii(image):
    pixels = image.getdata()
    characters = "".join([ASCII_CHARS[pixel // 25] for pixel in pixels])
    return characters

def main():
    path = "sit.png"  # <-- ชื่อไฟล์ภาพของคุณ
    try:
        image = Image.open(path)
    except:
        print("❌ ไม่พบไฟล์ภาพ")
        return

    # 💬 ให้ผู้ใช้ระบุขนาดความกว้างเอง
    try:
        new_width = int(input("🖼️ ป้อนความกว้างที่ต้องการ (เช่น 60, 80, 100): "))
        if new_width < 20:
            print("⚠️ ขนาดเล็กเกินไป! ใช้ค่าเริ่มต้น 80 แทน")
            new_width = 80
        elif new_width > 300:
            print("⚠️ ขนาดใหญ่เกินไป! ใช้ค่าเริ่มต้น 200 แทน")
            new_width = 200
    except:
        print("⚠️ ป้อนค่าผิด! ใช้ค่าเริ่มต้น 100")
        new_width = 100

    # resize และแปลงเป็น ASCII
    image = resize_image(image, new_width)
    image = grayify(image)
    ascii_str = pixels_to_ascii(image)
    img_width = image.width
    ascii_img = "\n".join(
        [ascii_str[i:(i + img_width)] for i in range(0, len(ascii_str), img_width)]
    )

    print(Fore.YELLOW + ascii_img)
    with open("ascii_output.txt", "w", encoding="utf-8") as f:
        f.write(ascii_img)

    print(f"\n✅ บันทึกผลลัพธ์ไว้ที่: ascii_output.txt (ความกว้าง {new_width})")

if __name__ == "__main__":
    main()
