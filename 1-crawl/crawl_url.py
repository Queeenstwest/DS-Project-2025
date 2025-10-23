# Crawl Laptop URLs
#
# Mục tiêu:
# - Thu thập danh sách các URL chi tiết laptop từ trang LaptopMedia.
# - Lưu danh sách URL vào file laptopmedia_urls.txt.
#
# Các bước thực hiện:
# 1. Cấu hình Selenium WebDriver:
#    - Sử dụng trình duyệt Edge ở chế độ headless.
#    - Cấu hình user-agent và các tùy chọn trình duyệt.
#
# 2. Crawl dữ liệu:
#    - Truy cập từng trang danh sách laptop dựa trên số trang (page_num).
#    - Phân tích HTML bằng BeautifulSoup để tìm các URL chi tiết laptop.
#    - Lặp qua nhiều trang, dừng lại khi không còn URL mới.
#
# 3. Lưu kết quả:
#    - Loại bỏ các URL trùng lặp trong danh sách.
#    - Lưu danh sách URL vào file laptopmedia_urls.txt.
#
# Lưu ý:
# - Thời gian chờ giữa các request được thêm để tránh bị chặn.
# - Nếu không tìm thấy URL trên một số trang liên tiếp, chương trình sẽ dừng lại.

from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
import time

# --- Cấu hình EdgeOptions ---
options = Options()
options.add_argument("--headless")  # chạy không mở cửa sổ browser
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920,1080")
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/114.0.0.0 Safari/537.36"
)

# Nếu bạn không thêm msedgedriver vào PATH, hãy chỉ định đường dẫn ở đây:
# service = EdgeService(executable_path="C:/path/to/msedgedriver.exe")
service = EdgeService()

driver = webdriver.Edge(service=service, options=options)


def crawl_page_links(page_num):
    """
    Trả về list các URL chi tiết laptop ở trang page_num.
    """
    base_url = "https://laptopmedia.com/specs/?"
    if page_num == 1:
        url = base_url + "size=n_30_n&filters%5B0%5D%5Bfield%5D=availability&filters%5B0%5D%5Bvalues%5D%5B0%5D%5Bto%5D=n_2_n&filters%5B0%5D%5Bvalues%5D%5B0%5D%5Bfrom%5D=n_1_n&filters%5B0%5D%5Bvalues%5D%5B0%5D%5Bname%5D=Show%20only%20available%20laptops&filters%5B0%5D%5Btype%5D=any&filters%5B1%5D%5Bfield%5D=suitable_for&filters%5B1%5D%5Bvalues%5D%5B0%5D=Laptops%20for%20Gaming&filters%5B1%5D%5Btype%5D=any&sort%5B0%5D%5Bfield%5D=availability&sort%5B0%5D%5Bdirection%5D=desc&sort%5B1%5D%5Bfield%5D=popularity_last30days&sort%5B1%5D%5Bdirection%5D=desc"
    else:
        # Sử dụng pattern với tham số current=n_X_n để xác định trang
        url = base_url + f"current=n_{page_num}_n&size=n_30_n&filters%5B0%5D%5Bfield%5D=availability&filters%5B0%5D%5Bvalues%5D%5B0%5D%5Bto%5D=n_2_n&filters%5B0%5D%5Bvalues%5D%5B0%5D%5Bfrom%5D=n_1_n&filters%5B0%5D%5Bvalues%5D%5B0%5D%5Bname%5D=Show%20only%20available%20laptops&filters%5B0%5D%5Btype%5D=any&filters%5B1%5D%5Bfield%5D=suitable_for&filters%5B1%5D%5Bvalues%5D%5B0%5D=Laptops%20for%20Gaming&filters%5B1%5D%5Btype%5D=any&sort%5B0%5D%5Bfield%5D=availability&sort%5B0%5D%5Bdirection%5D=desc&sort%5B1%5D%5Bfield%5D=popularity_last30days&sort%5B1%5D%5Bdirection%5D=desc"

    print(f"Accessing URL: {url}")
    driver.get(url)
    # chờ page load + JS render (tăng nếu cần)
    time.sleep(2.5)  # Tăng thời gian chờ để đảm bảo trang load hoàn toàn

    # Lấy source đã render
    soup = BeautifulSoup(driver.page_source, "html.parser")
    links = []
    for a in soup.select("li.flex.items-center.gap-2.list-none.border-b.py-1.mb-2 a"):
        href = a.get("href")
        if href and href.startswith("https://laptopmedia.com/"):
            links.append(href)
    return links


def main():
    all_links = []
    start_page = 1  # Bắt đầu từ trang 1
    end_page = 100  # Crawl đến trang 100

    for page in range(start_page, end_page + 1):
        print(f"Crawling page {page} ...", end=" ")
        try:
            page_links = crawl_page_links(page)
            if not page_links:
                print(
                    f"[Warning] No links found on page {page}, might be the last page.")
                if page > 5:  # Nếu đã crawl được ít nhất 5 trang mà không tìm thấy link nào, có thể đã hết
                    break
            else:
                print(f"found {len(page_links)} links")
                all_links.extend(page_links)
        except Exception as e:
            print(f"[Error] {e}")
            continue

        # Thêm delay giữa các request để tránh bị chặn
        delay = 2 + (page % 5)  # Random delay từ 2-7 giây
        print(f"Waiting {delay} seconds before next request...")
        time.sleep(delay)

    # Khử trùng trong khi giữ thứ tự
    unique_links = list(dict.fromkeys(all_links))
    print(f"\nTotal unique links: {len(unique_links)}")

    # Ghi ra file
    with open("../0-data/laptopmedia_urls.txt", "w", encoding="utf-8") as f:
        for u in unique_links:
            f.write(u + "\n")
    print("Saved to laptopmedia_urls.txt")

    driver.quit()


if __name__ == "__main__":
    main()
