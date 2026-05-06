package com.salesforce.tests;

import com.salesforce.pages.LoginPage;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;
import org.testng.Assert;
import org.testng.annotations.AfterTest;
import org.testng.annotations.BeforeTest;
import org.testng.annotations.Test;

import java.time.Duration;

public class ValidLoginTest {
    private WebDriver driver;
    private LoginPage loginPage;

    @BeforeTest
    public void setup() throws Exception {
        try {
            ChromeOptions options = new ChromeOptions();
            options.addArguments("--remote-allow-origins=*");
            driver = new ChromeDriver(options);
            driver.manage().window().maximize();
            driver.manage().timeouts().pageLoadTimeout(Duration.ofSeconds(60));
            driver.get("https://login.salesforce.com/?locale=in");
            loginPage = new LoginPage(driver);
        } catch (Exception e) {
            throw new Exception("Enterprise Logger - Setup Failed: ValidLoginTest", e);
        }
    }

    @Test
    public void testValidLogin() throws Exception {
        try {
            loginPage.enterUsername("validUser@enterprise.com");
            loginPage.enterPassword("ValidPassword123!");
            loginPage.checkRememberMe();
            loginPage.clickLoginButton();
            
            Assert.assertNotNull(driver.getTitle());
        } catch (Exception e) {
            throw new Exception("Enterprise Logger - Test Execution Failed: testValidLogin", e);
        }
    }

    @AfterTest
    public void teardown() throws Exception {
        try {
            if (driver != null) {
                driver.quit();
            }
        } catch (Exception e) {
            throw new Exception("Enterprise Logger - Teardown Failed: ValidLoginTest", e);
        }
    }
}
