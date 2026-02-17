import time
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver import Keys
import random
import csv

# 淘宝搜索关键词
def taobao_search(product_name):
    chrome_options = Options()
    chrome_options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
    driver = webdriver.Chrome(options=chrome_options)
    print(driver.title)

    search = driver.find_element(By.ID, value="q")
    search.send_keys(product_name)
    search.send_keys(Keys.ENTER)
    # driver.close()
    time.sleep(4 + random.uniform(1, 3))

#爬取数据 ['名字' ,'价格', '发货地', '店铺', '图片']
def taobao_second():
    chrome_options = Options()
    chrome_options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
    driver = webdriver.Chrome(options=chrome_options)
    print(driver.title)

    # //*[@id="search-content-leftWrap"]/div/div[1]/div
    all_product = driver.find_element(By.XPATH, value='//*[@id="search-content-leftWrap"]')
    product_list = all_product.find_elements(By.CLASS_NAME, value ='CardV2--doubleCard--_OJ1T8j')
    #//*[@id="item_id_1008688303960"]/div

    page_height = driver.execute_script("return document.body.scrollHeight;") #获取页面高度
    step = 0

    data_list_write = []

    for item in product_list:
        data_list = []
        #商品名字
        product_name_div = item.find_element(By.CLASS_NAME, value='Title--title--wJY8TeA')
        product_name = product_name_div.find_element(By.TAG_NAME, value = 'span').text
        # print(product_name)
        data_list.append(product_name)

        #商品价格:Price--unit--MhgWZ98=> rmb
        product_price_div = item.find_element(By.CLASS_NAME, value='Price--priceWrapper--sQKRJAz ')
        product_price_div2 = product_price_div.find_element(By.TAG_NAME, value='div')
        product_price = product_price_div2.find_elements(By.TAG_NAME, value = 'span')
        # print(product_price[0].text + product_price[1].text)
        data_list.append(product_price[0].text + product_price[1].text)

        #发货地Price--procity--Na1DQVe
        product_from_div = product_price_div.find_element(By.CLASS_NAME, value='Price--procity--Na1DQVe')
        product_from = product_from_div.find_element(By.TAG_NAME, value='span').text
        # print(product_from)
        data_list.append(product_from)

        #店铺 class="ShopInfo--shopTextWrapper--BZdl92K"
        product_shop = item.find_element(By.CLASS_NAME, value='ShopInfo--shopNameText--kxQC2cC').text
        # print(product_shop)
        data_list.append(product_shop)

        #鼠标滚动
        if step < page_height:
            driver.execute_script(f"window.scrollTo({step},{step + 800});")
            step += 800

        data_list_write.append(data_list)
        random_float = random.uniform(0,1)
        time.sleep(random_float)
    return data_list_write

# 判断是否有下一页按钮（能看到且可点击）
def has_next_page():
    chrome_options = Options()
    chrome_options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
    driver = webdriver.Chrome(options=chrome_options)
    
    try:
        next_button = driver.find_element(By.XPATH, '//button[contains(text(),"下一页") or contains(@aria-label,"下一页")] | //a[contains(text(),"下一页")]')
        if next_button.is_displayed() and next_button.is_enabled():
            return True
        else:
            return False
    except:
        return False


# 点击下一页
def click_next_page():
    chrome_options = Options()
    chrome_options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
    driver = webdriver.Chrome(options=chrome_options)
    
    try:
        next_button = driver.find_element(By.XPATH, '//button[contains(text(),"下一页") or contains(@aria-label,"下一页")] | //a[contains(text(),"下一页")]')
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", next_button)
        time.sleep(0.6 + random.uniform(0.3, 0.9))
        next_button.click()
        time.sleep(3 + random.uniform(1, 3))   # 等待新页面加载
        print("已点击下一页")
        return True
    except:
        print("点击下一页失败")
        return False
    

def Taobao_write_csv(will_be_written_list,file_name):
    with open(file_name+".csv", mode='w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        for row in will_be_written_list:
            writer.writerow(row)


if __name__ == "__main__":
    name = "灰枣"

    # 第一步：搜索
    taobao_search(name)

    all_data = []

    max_page = 10   # 自己设置最大页数，防止无限循环或被封
    current_page = 1

    while current_page <= max_page:
        print(f"\n========== 正在采集第 {current_page} 页 ==========")
        
        page_data = taobao_second()
        all_data.extend(page_data)

        if not has_next_page():
            print("没有下一页了，结束采集")
            break

        if not click_next_page():
            print("无法翻页，提前结束")
            break

        current_page += 1
        time.sleep(2 + random.uniform(1, 3))  # 页间休息

    Taobao_write_csv(all_data, name)