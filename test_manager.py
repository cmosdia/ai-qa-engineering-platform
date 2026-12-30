
# ==========================================
# AI ENGINEER - DAY 1
# Project: Test Case Management System
# ==========================================

# STEP 1: Create test case data
test_cases = [
    # TODO: Add at least 5 test cases
    {
        "id": "TC001",
        "name": "Verify valid login",
        "priority": "High",
        "status": "Passed"
    },
    {
        "id": "TC002",
        "name": "Verify invalid password",
        "priority": "High",
        "status": "Failed"
    },
    {
        "id": "TC003",
        "name": "Verify forgot password",
        "priority": "Medium",
        "status": "Passed"
    },
    {
        "id": "TC004",
        "name": "Verify API authentication",
        "priority": "High",
        "status": "Blocked"
    },
    {
        "id": "TC005",
        "name": "Verify Login response time",
        "priority": "Low",
        "status": "Passed"
    }

]


# STEP 2: Display all test cases
def display_test_cases():
    for test_case in test_cases:
        print(f"ID: {test_case['id']}, Name: {test_case['name']}, Priority: {test_case['priority']}, Status: {test_case['status']}")


# STEP 3: Count total test cases
def count_test_cases():
    # TODO: Return total number of test cases
    return len(test_cases)
    pass


# STEP 4: Count test cases by status
def count_by_status():
    # TODO: Count Passed, Failed, Blocked
    return {
        "Passed": len([test_case for test_case in test_cases if test_case["status"] == "Passed"]),
        "Failed": len([test_case for test_case in test_cases if test_case["status"] == "Failed"]),
        "Blocked": len([test_case for test_case in test_cases if test_case["status"] == "Blocked"])
    }


# STEP 5: Filter test cases by priority
def filter_by_priority(priority):
    # TODO: Find test cases matching priority
    return [test_case for test_case in test_cases if test_case["priority"] == priority]


# STEP 6: Execute program
if __name__ == "__main__":
    print("AI QA Test Management System")
    print("Test Cases:")
    display_test_cases()
    print("Total Test Cases:", count_test_cases())
    print("Test Cases by Status:", count_by_status())
    print("Test Cases by Priority:", filter_by_priority("High"))
    # TODO: Call your functions
