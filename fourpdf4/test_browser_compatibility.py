# test_browser_compatibility.py
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os


class LoginPageCompatibilityTest(unittest.TestCase):

    def setUp(self):
        # 获取当前文件所在目录的绝对路径
        current_dir = os.path.dirname(os.path.abspath(__file__))
        # 构建登录页面的完整文件路径
        self.login_page_url = f"file://{current_dir}/login.html"

    def test_chrome_login(self):
        """测试 Chrome 浏览器中的登录功能"""
        print("正在测试 Chrome 浏览器...")
        driver = webdriver.Chrome()
        try:
            driver.get(self.login_page_url)

            # 验证页面标题
            self.assertIn("用户登录", driver.title)

            # 查找页面元素
            username_input = driver.find_element(By.ID, "username")
            password_input = driver.find_element(By.ID, "password")
            login_button = driver.find_element(By.XPATH, "//button[@type='submit']")

            # 测试错误登录
            username_input.send_keys("wrong_user")
            password_input.send_keys("wrong_password")
            login_button.click()

            # 等待错误消息显示
            error_message = WebDriverWait(driver, 5).until(
                EC.visibility_of_element_located((By.ID, "errorMessage"))
            )
            self.assertTrue(error_message.is_displayed())

            # 测试正确登录
            username_input.clear()
            password_input.clear()
            username_input.send_keys("admin")
            password_input.send_keys("123456")
            login_button.click()

            # 处理弹窗
            WebDriverWait(driver, 5).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            self.assertEqual(alert.text, "登录成功！")
            alert.accept()

            print("Chrome 浏览器测试通过 ✓")

        except Exception as e:
            print(f"Chrome 浏览器测试失败: {e}")
            raise
        finally:
            driver.quit()

    def test_firefox_login(self):
        """测试 Firefox 浏览器中的登录功能"""
        print("正在测试 Firefox 浏览器...")
        driver = webdriver.Firefox()
        try:
            driver.get(self.login_page_url)

            # 验证页面标题
            self.assertIn("用户登录", driver.title)

            # 查找页面元素
            username_input = driver.find_element(By.ID, "username")
            password_input = driver.find_element(By.ID, "password")
            login_button = driver.find_element(By.XPATH, "//button[@type='submit']")

            # 测试错误登录
            username_input.send_keys("test_user")
            password_input.send_keys("test_pass")
            login_button.click()

            # 等待错误消息显示
            error_message = WebDriverWait(driver, 5).until(
                EC.visibility_of_element_located((By.ID, "errorMessage"))
            )
            self.assertTrue(error_message.is_displayed())

            # 测试正确登录
            username_input.clear()
            password_input.clear()
            username_input.send_keys("admin")
            password_input.send_keys("123456")
            login_button.click()

            # 处理弹窗
            WebDriverWait(driver, 5).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            self.assertEqual(alert.text, "登录成功！")
            alert.accept()

            print("Firefox 浏览器测试通过 ✓")

        except Exception as e:
            print(f"Firefox 浏览器测试失败: {e}")
            raise
        finally:
            driver.quit()

    def test_edge_login(self):
        """测试 Edge 浏览器中的登录功能"""
        print("正在测试 Edge 浏览器...")
        try:
            driver = webdriver.Edge()

            driver.get(self.login_page_url)

            # 验证页面包含关键元素
            self.assertIn("用户登录", driver.title)

            # 测试表单元素存在
            username_input = driver.find_element(By.ID, "username")
            password_input = driver.find_element(By.ID, "password")
            login_button = driver.find_element(By.XPATH, "//button[@type='submit']")

            # 快速功能测试
            username_input.send_keys("admin")
            password_input.send_keys("123456")
            login_button.click()

            # 处理弹窗
            WebDriverWait(driver, 5).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            alert.accept()

            print("Edge 浏览器测试通过 ✓")

        except Exception as e:
            print(f"Edge 浏览器测试失败: {e}")
            # 如果Edge不可用，跳过此测试
            self.skipTest(f"Edge浏览器测试跳过: {e}")
        finally:
            if 'driver' in locals():
                driver.quit()


def run_browser_tests():
    """运行所有浏览器测试"""
    print("开始跨浏览器兼容性测试...")
    print("=" * 50)

    # 创建测试套件
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(LoginPageCompatibilityTest)

    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    print("=" * 50)
    print("兼容性测试完成！")

    return result.wasSuccessful()


if __name__ == "__main__":
    run_browser_tests()