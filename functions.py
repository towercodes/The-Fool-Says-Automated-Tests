from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime
import unicodedata

#create a properly formatted date that can be saved as a file name on local machines
def image_name():
    timestamp = str(datetime.now())
    timestamp = timestamp.replace(":", " ")
    return timestamp

#find and test if links work
def links(page, hyperlink):
    driver = webdriver.Chrome()
    driver.get(page)
    driver.maximize_window()

    wait = WebDriverWait(driver, 15)
    try:
        privacy = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "accept")))
        driver.execute_script("arguments[0].scrollIntoView(true);", privacy)
        driver.execute_script("arguments[0].click();", privacy)

        hyperlink = unicodedata.normalize("NFKC", hyperlink).replace('\xa0', ' ')
        link = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, hyperlink)))
        link.click()

        print(driver.title)
    except Exception as e:
        print(f"Error testing link '{hyperlink}': {e}")
        driver.save_screenshot(f"{image_name()} links_fail.png")
    finally:
        driver.quit()

#test if readers are able to subscribe
def subscribe(page, email):
    driver = webdriver.Chrome()
    driver.get(page)
    wait = WebDriverWait(driver, 15)
    try:
        subscribe = wait.until(EC.presence_of_element_located((By.ID, "subscribe-field")))
        subscribe.send_keys(email, Keys.RETURN)

        # Wait for a confirmation message or alert
        wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "subscription-confirmation")))
        print("Subscription test passed.")
    except Exception as e:
        print(f"Subscription test failed: {e}")
        driver.save_screenshot(f"{image_name()} subscription_fail.png")
    finally:
        driver.quit()

#test if automating form submissions works
def contact(writer, mail, web, message):
    driver = webdriver.Chrome()
    driver.get("https://thefoolsays.wordpress.com/contact/")
    wait = WebDriverWait(driver, 15)

    try:
        privacy = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "accept")))
        driver.execute_script("arguments[0].scrollIntoView(true);", privacy)
        driver.execute_script("arguments[0].click();", privacy)

        name = wait.until(EC.presence_of_element_located((By.NAME, "g10-name")))
        email = driver.find_element(By.NAME, "g10-email")
        comment = driver.find_element(By.NAME, "g10-comment")
        website = driver.find_element(By.NAME, "g10-website")

        name.send_keys(writer)
        email.send_keys(mail)
        website.send_keys(web)
        comment.send_keys(message)

        submit_button = driver.find_element(By.CLASS_NAME, "pushbutton-wide")
        submit_button.click()

#confirm if the submission has been successful
        if "Your message has been sent" in driver.page_source:
             print("Automation passed. The form was sent.")

    except Exception as e:
        print(f"Form submission test failed: {e}")
        driver.save_screenshot(f"{image_name()} form_fail.png")

    finally:
        driver.quit()
