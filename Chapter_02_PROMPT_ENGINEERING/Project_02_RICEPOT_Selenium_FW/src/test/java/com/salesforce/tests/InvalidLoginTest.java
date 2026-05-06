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

public class InvalidLoginTest {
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
            throw new Exception("Enterprise Logger - Setup Failed: InvalidLoginTest", e);
        }
    }

    @Test
    public void testInvalidLogin() throws Exception {
        try {
            loginPage.enterUsername("invalidUser@enterprise.com");
            loginPage.enterPassword("WrongPassword123!");
            loginPage.clickLoginButton();
            
            String actualError = loginPage.getErrorMessage();
            Assert.assertTrue(actualError.contains("Please check your username and password"), "Error message mismatch.");
        } catch (Exception e) {
            throw new Exception("Enterprise Logger - Test Execution Failed: testInvalidLogin", e);
        }
    }

    @AfterTest
    public void teardown() throws Exception {
        try {
            if (driver != null) {
                driver.quit();
            }
        } catch (Exception e) {
            throw new Exception("Enterprise Logger - Teardown Failed: InvalidLoginTest", e);
        }
    }
}
