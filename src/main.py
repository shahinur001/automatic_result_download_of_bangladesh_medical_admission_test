from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
import time
from PIL import Image
from io import BytesIO
from datetime import datetime


URL = "https://result.dghs.gov.bd/mbbs/"
# rolls = [1200001]
rolls = ["1200334", "1200335", "1200336", "1200337"]
# rolls = [str(i) for i in range(1200501, 1201001)]
# rolls = []
TIMEOUT = 20
OUTPUT_TXT = "student_results.txt"


options = webdriver.ChromeOptions()
driver = webdriver.Chrome(options=options)

try:
    # print(f"Opening {URL}")
    # driver.get(URL)
    for ROLL in rolls:
        Screenshot_path = f"output/{ROLL}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"

        print(f"Opening {URL}")
        driver.get(URL)
        
        WebDriverWait(driver, TIMEOUT).until(EC.presence_of_element_located((By.NAME, "roll")))
        print("Form Loaded")

        roll_input = driver.find_element(By.NAME, "roll")
        roll_input.send_keys(ROLL)
        print(f"Entered roll: {ROLL}")

        submit_bt = driver.find_element(By.NAME, "Result")
        submit_bt.click()

        # time.sleep(5)
        print_btn = WebDriverWait(driver, TIMEOUT).until(EC.presence_of_element_located((By.CLASS_NAME, "printbtn")))
        print("Result Loaded.")

        driver.execute_script("arguments[0].scrollIntoView();", print_btn)

        # time.sleep(2)
        time.sleep(0.01)
        result_sheet = driver.find_element(By.ID, "rockartists")

        screenshot = result_sheet.screenshot_as_png
        image = Image.open(BytesIO(screenshot))
        image.save(Screenshot_path) 
        print(f"Result Screenshot save to '{Screenshot_path}")
        
        result_text = result_sheet.text
        # print("Extracted text:", result_text)
        with open(OUTPUT_TXT, 'a', encoding="utf-8") as f:
            f.write(f"\n\n-------{datetime.now().strftime('%Y%m%d_%H%M%S')}------------------\n\n")
            f.write(result_text)
            print(f"Saved result_display content to '{OUTPUT_TXT}'.")
        
finally:
    time.sleep(10)
    driver.quit()
    print("Brower closed.")