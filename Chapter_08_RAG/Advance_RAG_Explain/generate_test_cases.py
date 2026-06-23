import csv
import random

def generate_vwo_test_cases(num_cases=5000):
    features = [
        "Login/Authentication", "Dashboard View", "A/B Test Creation", 
        "Heatmap Generation", "User Permissions", "Billing & Subscription", 
        "Campaign Settings", "SmartStats Reports", "Mobile App Testing", 
        "Web Engagement Tools", "Personalization Campaigns", "Goals Tracking",
        "API Integration", "Single Sign-On (SSO)", "Dark Mode UI"
    ]
    
    scenarios = [
        "Verify successful {feature} with valid data",
        "Test {feature} error handling for invalid input",
        "Validate {feature} responsiveness on mobile devices",
        "Check {feature} performance under high load",
        "Assess {feature} security and data privacy",
        "Verify {feature} UI consistency across browsers",
        "Test {feature} integration with third-party tools",
        "Validate {feature} boundary value constraints",
        "Check {feature} multi-language support",
        "Test {feature} accessibility (WCAG compliance)"
    ]
    
    priorities = ["High", "Medium", "Low", "Critical"]
    
    with open('Chapter_08_RAG/Advance_RAG_Explain/testcases_vwo.csv', 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["Issue Type", "Summary", "Description", "Priority", "Labels"])
        
        for i in range(1, num_cases + 1):
            feature = random.choice(features)
            scenario = random.choice(scenarios).format(feature=feature)
            priority = random.choice(priorities)
            
            summary = f"VWO-{i:04}: {scenario}"
            description = (
                f"Objective: {scenario}\n\n"
                f"Steps:\n"
                f"1. Navigate to app.vwo.com\n"
                f"2. Go to {feature} section\n"
                f"3. Perform action for {scenario}\n"
                f"4. Observe result for iteration {i}\n\n"
                f"Expected Result: The {feature} should perform as expected per VWO standards."
            )
            labels = f"vwo_test_{feature.lower().replace(' ', '_')}"
            
            writer.writerow(["Test", summary, description, priority, labels])

if __name__ == "__main__":
    generate_vwo_test_cases(5000)
    print("Successfully generated 5000 test cases.")
