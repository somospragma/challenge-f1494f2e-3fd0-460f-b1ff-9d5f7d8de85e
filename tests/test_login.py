class TestLogin:

    @pytest.fixture(scope='function')
    def setup(self):
        desired_caps = {
            'platformName': 'Android',
            'deviceName': 'emulator-5554',
            'appPackage': 'com.example.app',
            'appActivity': 'com.example.app.MainActivity'
        }
        self.driver = webdriver.Remote('http://localhost:4723/wd/hub', desired_caps)
        yield
        self.driver.quit()

    def test_successful_login(self, setup):
        self.driver.find_element(By.ID, 'username').send_keys('user')
        self.driver.find_element(By.ID, 'password').send_keys('pass')
        self.driver.find_element(By.ID, 'loginButton').click()
        assert 'Welcome' in self.driver.page_source