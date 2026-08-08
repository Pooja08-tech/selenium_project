from selenium import webdriver

#there are two type of testing headless and head
#headless=means browser run in background not in fronthand, here the one example
#head=means what we are running right now



chrome_option=webdriver.ChromeOptions()#chromoptions is one static class in webdriver libreary
chrome_option.add_argument("--ignore-certificate-errors")#this use for ignore certificate erroe and direct to main website
#example
chrome_option.add_argument("headless")

driver=webdriver.Chrome(options=chrome_option)
driver.implicitly_wait(5)

driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.execute_script("window.scrollBy(0,document.body.scrollHeight);")#this is javascript inside python for scroll down page
#driver.get_screenshot_as_file("scrolldown.png")
driver.get_screenshot_as_png()
driver.save_screenshot("screenshot.png")#this are two ways to take screenshot and save as png



