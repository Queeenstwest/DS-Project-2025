# Crawl Laptop Specifications
#
# Mục tiêu:
# - Thu thập thông tin chi tiết về laptop từ danh sách URL đã crawl được.
# - Lưu dữ liệu vào file laptop_specs.csv với các trường: URL, Name, Price, CPU, GPU, Display, Storage, RAM, Weight.
#
# Các bước thực hiện:
# 1. Cấu hình Selenium WebDriver:
#    - Sử dụng trình duyệt Edge ở chế độ headless.
#    - Cấu hình user-agent và các tùy chọn trình duyệt.
#
# 2. Crawl dữ liệu:
#    - Đọc danh sách URL từ file laptopmedia_urls.txt.
#    - Truy cập từng URL và phân tích HTML bằng BeautifulSoup để thu thập thông tin:
#      - Tên laptop (Name).
#      - Giá (Price).
#      - Các thông số kỹ thuật: CPU, GPU, Display, Storage, RAM, Weight.
#
# 3. Lưu kết quả:
#    - Ghi dữ liệu vào file laptop_specs.csv.
#    - Xử lý lỗi nếu không thể crawl được một URL.
#
# Lưu ý:
# - Thời gian chờ giữa các request được thêm để đảm bảo trang web tải hoàn toàn.
# - Nếu xảy ra lỗi trong quá trình crawl, chương trình sẽ bỏ qua URL đó và tiếp tục.

import csv
import time
from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.edge.options import Options
from bs4 import BeautifulSoup

# --- Setup Edge WebDriver ---
options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920,1080")
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/114.0.0.0 Safari/537.36"
)
# specify EdgeDriver path if not in PATH
service = EdgeService()
driver = webdriver.Edge(service=service, options=options)

# --- Fields to extract ---
fields = ["URL", "Name", "Price", "CPU", "GPU",
          "Display", "Storage", "RAM", "Weight"]

# --- Function to parse specs using new HTML structure ---


def parse_laptop(url):
    driver.get(url)
    time.sleep(3)  # wait for page+JS
    soup = BeautifulSoup(driver.page_source, 'html.parser')
    data = {key: "" for key in fields}
    data['URL'] = url

    # Name
    name_tag = soup.select_one('h1.text-3xl.font-extrabold') or soup.find('h1')
    data['Name'] = name_tag.get_text(strip=True) if name_tag else ''

    # Price
    price_tag = soup.select_one('ul.catalog-buttons-1 a span')
    data['Price'] = price_tag.get_text(strip=True) if price_tag else ''

    # Specs
    spec_map = {
        'CPU': 'cpu-specs',
        'GPU': 'gpu-specs',
        'Display': 'display-specs',
        'Storage': 'storage-specs',
        'RAM': 'ram-specs',
        'Weight': 'weight-specs'
    }
    for field, cls in spec_map.items():
        li = soup.select_one(f'li.{cls}')
        if li:
            data[field] = li.get_text(' ', strip=True)

    return data


def main():
    start_index = 0  # Bắt đầu từ record đầu tiên (index 0)

    with open('../0-data/laptopmedia_urls.txt', 'r', encoding='utf-8') as f:
        urls = [u.strip() for u in f if u.strip()]

    # Mở file ở chế độ write, không phải append
    with open('../0-data/laptop_specs.csv', 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fields)
        writer.writeheader()  # Luôn ghi header vì bắt đầu từ đầu
        for idx, url in enumerate(urls[start_index:], start=start_index + 1):
            print(f"[Sample {idx}/{len(urls)}] Crawling {url}")
            try:
                row = parse_laptop(url)
                writer.writerow(row)
            except Exception as e:
                print(f"Error at {url}: {e}")

    print('Done. Data saved to laptop_specs.csv')
    driver.quit()


if __name__ == '__main__':
    main()
