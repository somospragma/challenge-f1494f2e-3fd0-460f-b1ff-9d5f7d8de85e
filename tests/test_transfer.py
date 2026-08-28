class TestTransfer:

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

    def test_successful_transfer(self, setup):
        self.driver.find_element(By.ID, 'transferButton').click()
        self.driver.find_element(By.ID, 'amount').send_keys('100')
        self.driver.find_element(By.ID, 'confirmButton').click()
        assert 'Transfer Successful' in self.driver.page_source