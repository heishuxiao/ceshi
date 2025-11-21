# simple_browser_test.py
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os


def test_login_page():
    """简单的登录页面兼容性测试"""

    # 浏览器列表
    browsers = [
        ("Chrome", webdriver.Chrome),
        ("Firefox", webdriver.Firefox),
    ]

    # 获取登录页面路径
    current_dir = os.path.dirname(os.path.abspath(__file__))
    login_page_url = f"file://{current_dir}/login.html"

    for browser_name, browser_class in browsers:
        print(f"\n正在测试 {browser_name} 浏览器...")

        try:
            # 启动浏览器
            driver = browser_class()

            # 访问登录页面
            driver.get(login_page_url)

            # 检查页面标题
            assert "用户登录" in driver.title, f"{browser_name}: 页面标题不正确"

            # 查找关键元素
            username = driver.find_element(By.ID, "username")
            password = driver.find_element(By.ID, "password")
            login_btn = driver.find_element(By.XPATH, "//button[contains(text(), '登录')]")

            # 测试登录功能
            username.send_keys("admin")
            password.send_keys("123456")
            login_btn.click()

            # 等待并处理弹窗
            time.sleep(1)
            alert = driver.switch_to.alert
            assert alert.text == "登录成功！", f"{browser_name}: 登录成功提示不正确"
            alert.accept()

            print(f"✓ {browser_name} 浏览器测试通过")

        except Exception as e:
            print(f"✗ {browser_name} 浏览器测试失败: {e}")

        finally:
            if 'driver' in locals():
                driver.quit()


if __name__ == "__main__":
    test_login_page()
    print("\n所有浏览器测试完成！")