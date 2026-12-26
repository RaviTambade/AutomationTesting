# **Transflower Mentor Session**

# **Who is a Manual Tester? – Foundation of Software Quality**



TAP – QA Learning Series

Day 1: Testing Fundamentals


## **1. Let's begin with a classroom conversation**

**Ravi Sir:**

"Good morning, students!

Today we are going to understand an interesting role in the software industry.

Before discussing Selenium, Playwright, Python, AI-based testing or automation frameworks, we must understand one fundamental concept.

**Who is a Manual Tester?**

Let me ask you something.

Imagine your friend develops a login page. He proudly tells you:

'Ravi Sir, my login page is ready. Please check it.'

What will you do?

: Sir, I will open the application.

: I will enter username and password.

: I will click the Login button.

**Ravi Sir:**

Excellent!

But what if you enter the wrong password?

What if you leave the username empty?

What if you click the Login button twice?

What if you try to access the dashboard without logging in?

What if the application crashes?

Congratulations! You have started thinking like a tester."

## **2. What is Manual Testing?**

**Definition:**

A Manual Tester is a software quality professional who verifies application functionality by executing test scenarios manually, observing application behaviour, comparing actual results with expected results and identifying defects.

In simple words:

**A Manual Tester behaves like a real user and checks whether the software behaves as expected.**

[Choosing the right types of QA tests for your product](https://images.openai.com/static-rsc-4/wlWkmofpdUXn4v8PSsD3SKicG3__mizvUsNAU66rah6SjcZSVP6M8DRBxvamzPCAs3z5IZNQDj1NiO_t1tJ0B3EDk-cQBZfuGXR-W12Loohgo7vvSE4iFkOKp5XP-hCYggRU81-3iN0kiOFPgH28o2NIHyUVxs-BvQ8rMZ0LGgA?purpose=inline)

[testvox.com](https://testvox.com/choosing-right-types-qa-tests-for-your-product/?utm_source=chatgpt.com)

Manual testing does not mean that the tester never uses tools. Test management tools, browsers, API clients and bug tracking systems are commonly used. The distinction is that the test execution is performed by a person rather than an automation script.

## **3. Understand through a real-world example**

Let's consider the Transflower Retail Store login page.

[Set of Sign Up and Sign In forms. Registration and login forms page. Professional and User-friendly web and UI UX design elements. Modern Sign in and Register page. Username, email and password](https://images.openai.com/static-rsc-4/Hi-IZRvrC4Tl_FR9nBS0RI4-_-olgDSvp9UsW0EKCr9jFUp678WmGTkJWO-TEZC6RmP0DpKIqr9YUy0sJZMoVTKks2HAOVPYmta2yxMuLG5FTG55ppeX_n3Y-nkZDFlLyhoH5ruGyJbonm2UvnQH0sNtR7xylFPp-vxDHYnQamTys-LCOQ6y8G2shN2g3XA1?purpose=inline)

The application provides:

- Username
- Password
- Login button

Our responsibility is to verify whether the login functionality works correctly.

### **Test different scenarios**

| Test ID | Input                       | Expected result                        |
| ------- | --------------------------- | -------------------------------------- |
| TC001   | Valid username and password | Login successful                       |
| TC002   | Invalid username            | Error message                          |
| TC003   | Invalid password            | Error message                          |
| TC004   | Empty username              | Validation message                     |
| TC005   | Empty password              | Validation message                     |
| TC006   | Both fields empty           | Validation messages                    |
| TC007   | Multiple login attempts     | Appropriate behaviour                  |
| TC008   | Direct dashboard access     | Unauthorized user redirected or denied |

**Ravi Sir:**

"Notice something important.

We are not interested only in whether the Login button works.

We are interested in whether the entire login functionality satisfies the business requirements."

## **4. What does a Manual Tester actually do?**

1. **Requirement Analysis**

   Understand what the customer expects from the application.
2. **Test Scenario Identification**

   Identify different situations that need verification.
3. **Test Case Preparation**

   Write step-by-step instructions with expected results.
4. **Test Execution**

   Open the application, perform actions and observe results.
5. **Defect Reporting**

   Record defects with steps, evidence and actual results.
6. **Retesting**

   Verify whether developers have fixed reported defects.
7. **Regression Testing**

   Check whether existing functionality still works after changes.

## **5. Understand the difference between Test Scenario and Test Case**

Students often confuse these two concepts.

Consider the login functionality.

**Test Scenario:** Verify customer login functionality.

**Test Cases:**

1. Login using valid credentials.
2. Login using invalid credentials.
3. Login using empty credentials.
4. Login using an inactive account.
5. Access dashboard without authentication.

A scenario tells us *what to test*.

A test case explains *how to test it*.

### **Sample manual test case**

| Field           | Value                                       |
| --------------- | ------------------------------------------- |
| Test Case ID    | LOGIN_001                                   |
| Module          | Authentication                              |
| Scenario        | Valid customer login                        |
| Precondition    | Customer account exists                     |
| Test Steps      | Enter username, enter password, click Login |
| Expected Result | Customer dashboard should appear            |
| Actual Result   | To be recorded                              |
| Status          | Pass / Fail                                 |

## **6. How does a Manual Tester report a bug?**

Imagine the developer has implemented login functionality.

You discover that entering an incorrect password still opens the customer dashboard.

This is a serious security defect.

A tester should report it clearly.

**Sample Bug Report**

High severity

**Bug ID:** BUG_LOGIN_001

**Title:** Application allows login with incorrect password.

**Module:** Authentication

**Steps to reproduce:**

1. Open Transflower Retail Store.
2. Enter a registered username.
3. Enter an incorrect password.
4. Click Login.

**Expected Result:** Application should reject the login attempt.

**Actual Result:** Customer dashboard opens.

**Severity:** High

**Evidence:** Screenshot / browser recording / application logs.

**Ravi Sir:**

"Students, a good tester doesn't simply say, 'Sir, login is not working.'

A good tester explains:

- What happened?
- What was expected?
- How can the developer reproduce it?
- What evidence supports the defect?"

That is professional communication.

## **7. Manual Testing vs Automation Testing**

[Neural TTS: How Machines Learned to Speak](https://images.openai.com/static-rsc-4/EMX6Q7dmiaGDGu1Bfn0scIk-2tdLL_r_2MRJanSEq1bc9qy6t_ikFqCBtOj3XnM_brCbUI921GZ3udMqvr0SiD_EdKBVoDQSbXSDVcISM6u0TmIkZ6WdFkFUip4MXz2emPxC5NwcAHLfsS47HRMuXngKtudS4daa3wEWQxdPHbY?purpose=inline)

[techraisal.com](https://www.techraisal.com/blog/neural-tts-how-machines-learned-to-speak/?utm_source=chatgpt.com)

| Manual Testing                                      | Automation Testing                         |
| --------------------------------------------------- | ------------------------------------------ |
| Human executes test steps                           | Script executes test steps                 |
| Uses human observation                              | Uses programmed assertions                 |
| Excellent for exploratory testing                   | Excellent for repeatable regression        |
| Flexible for unexpected behaviour                   | Efficient for predefined scenarios         |
| Usually requires more execution time for repetition | Can execute repeated tests faster          |
| Requires testing knowledge                          | Requires testing and programming knowledge |

Remember:

Automation does not eliminate the need for manual testing.

A strong QA engineer understands both.

## **8. Skills required to become a Manual Tester**

| Skill                  | Practical importance                |
| ---------------------- | ----------------------------------- |
| Observation            | Notice unexpected behaviour         |
| Logical thinking       | Identify missing scenarios          |
| Communication          | Explain defects clearly             |
| Business understanding | Verify actual business expectations |
| Documentation          | Prepare test cases and reports      |
| Curiosity              | Explore unusual user behaviour      |
| Analytical thinking    | Understand root causes and risks    |

## **9. Practical TAP Lab – Your first testing assignment**

Student Activity

**Problem Statement: Test Transflower Retail Store Registration**

Business requirement:

A new customer should be able to register with the retail store.

Registration fields:

- Full Name
- Email
- Password
- Mobile Number
- City
- Register button

[GitHub - pawan934/Django-Ecommerce-Project · GitHub](https://images.openai.com/static-rsc-4/Ct_YCZWF9M_G6A3moogLU-mHb7yRHuSIDqFopsa4QJAPsJaHHdwmb_7F-pbDdCPbW8nKxvpmI9d_E3B-pPYellTYegZW-9tR3jLWRBQzR5n29wwonqyzsRjVLr4rqd29_VQQmhgcYBRr45-WiFikK5zimgevjL_36OtG5XPjJqA?purpose=inline)

[github.com](https://github.com/pawan934/Django-Ecommerce-Project?utm_source=chatgpt.com)

Your assignment:

1. Understand the registration requirements.
2. Identify positive and negative test scenarios.
3. Prepare at least 15 test cases.
4. Execute test cases manually.
5. Record actual results.
6. Identify defects.
7. Prepare a bug report.

**Bonus challenge:** Ask an AI assistant to generate test cases. Review its suggestions and identify missing scenarios.

## **10. Career progression for Manual Testers**

**Manual Tester**

**Automation Test Engineer**

**SDET – Software Development Engineer in Test**

**Quality Engineer / Test Architect**

Recommended learning journey:

- Testing fundamentals and SDLC/STLC.
- SQL and database testing.
- API testing using Postman.
- Python programming and OOP.
- Pytest and Playwright.
- Automation framework development.
- CI/CD and AI-assisted testing.

## **11. Mentor's final message**

**Ravi Sir:**

"Dear students,

Don't underestimate manual testing.

Before automating a test, someone must understand the requirement, identify the scenarios and decide what the correct behaviour should be.

A tester is not simply a person who clicks buttons.

A tester is an investigator.

A tester is an observer.

A tester is a problem solver.

A tester thinks about what could go wrong before customers experience it.

Remember:

**Developers build applications. Testers challenge assumptions. Quality engineers build confidence.**

First learn to test manually.

Then learn to automate intelligently.

Finally, learn to engineer quality using AI."

# **Tap your potential.**

**Transflower Learning**

Learn → Apply → Test → Automate → Engineer Quality.

## **12. Classroom knowledge check**

**1. What is the primary responsibility of a Manual Tester?**

Writing application code

Verifying application behaviour against requirements

Deploying applications



**2. What is a test scenario?**

A description of what needs to be tested

A database table

An automation framework



**3. What should a bug report contain?**

Only the bug title

Only a screenshot

Steps, expected result, actual result and evidence



**4. Why should we learn manual testing before automation?**

Because automation is unnecessary

Because we must understand what to test before automating

Because manual testing requires no skills



Submit answers

**Next session:** Who is an Automation Tester? Understanding Python, Pytest, Playwright and the journey from manual testing to browser automation.