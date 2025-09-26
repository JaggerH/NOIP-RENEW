from DrissionPage import ChromiumPage
from RecaptchaSolver import RecaptchaSolver
import requests, time, os
from dotenv import load_dotenv

load_dotenv()

driver = ChromiumPage()
recaptchaSolver = RecaptchaSolver(driver)
WAIT_TIME = 3

WEBHOOK_URL = os.getenv('WEBHOOK_URL')
EMAIL = os.getenv('EMAIL')
PASSWORD = os.getenv('PASSWORD')

def login():
    driver.get("https://www.noip.com/login")
    print('---  Logging in with username and password from .env  ---')

    driver("#username", timeout=WAIT_TIME).input(EMAIL.strip())
    driver("#password", timeout=WAIT_TIME).input(PASSWORD.strip())
    driver("#clogs-captcha-button", timeout=WAIT_TIME).click()

def two_factor_auth():
    try:
        otp_response = requests.get(WEBHOOK_URL.strip(), timeout=10)
        if otp_response.status_code == 200:
            otp_code = otp_response.text.strip()
            print(f"获取到OTP代码: {otp_code}")

            driver("#firstInput", timeout=WAIT_TIME).input(otp_code)
    except requests.RequestException as e:
        print(f"请求OTP代码时出错: {e}")

def confirm_host():
    """
    有两次点击过程
    - 第一次点击在dynamic-dns中
    - 第二次点击在域名详情页中
    """
    driver.get("https://my.noip.com/dynamic-dns")
    driver("xpath://a[contains(text(), 'Confirm')]").click()
    time.sleep(2)
    driver("xpath://a[contains(text(), 'Confirm')]").click()

def main():
    try:
        login()

        if driver.url == "https://www.noip.com/2fa/verify":
            two_factor_auth()

        confirm_host()

        try:
            recaptchaSolver.solveCaptcha()
        except Exception as e:
            print(f"验证码解决失败: {e}")
            print("尝试直接点击确认按钮...")

        driver("xpath://button[contains(text(), 'Confirm')]").click()
        print("域名续期完成!")

    except Exception as e:
        print(f"程序执行出错: {e}")
    finally:
        driver.quit()

if __name__ == "__main__":
    main()