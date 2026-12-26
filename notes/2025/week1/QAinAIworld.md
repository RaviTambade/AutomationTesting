# **Transflower Mentor Session**

# **Quality Assurance in the Age of Artificial Intelligence**

AI + Software Quality Engineering

TAP Learning Session



**Session Theme:** Developers create software. QA engineers establish confidence that the software is ready for the real world.

## **1. Opening the classroom – A question for students**

**Ravi Sir:**

"Good morning, everyone!

Let me ask you a simple question.

Suppose tomorrow, an AI coding assistant helps you develop an entire e-commerce application in just two hours.

It generates:

- Customer registration.
- Login and authentication.
- Product catalogue.
- Shopping cart.
- Order processing.
- Payment integration.
- Database operations.

Now tell me something.

**Can we directly deploy this application into production?**

: Sir, if AI has generated the code correctly, why not?

**Ravi Sir:** Interesting! But who verified whether the generated code actually works?

: We can execute the application and check it.

**Ravi Sir:** Good! But what if a customer makes two simultaneous payments? What if the inventory becomes negative? What if an unauthorized customer accesses another customer's order?

Can AI guarantee that these scenarios are handled correctly?

: No, sir. We need testing.

**Ravi Sir:**

Exactly!

Welcome to the new world of Quality Assurance.

Remember:

**Generating software is becoming easier. Establishing confidence in software is becoming harder.**

## **2. Understanding the changing software engineering landscape**

Traditionally, software development followed this journey:

### **Traditional software development**

**Business Requirements**

**Developer writes code**

**QA writes test cases**

**Testing and Bug Fixing**

**Production Deployment**

Today, AI changes the development process.

### **AI-assisted software engineering**

**Business Requirements**

**Developer + AI Coding Assistant**

**Rapid Code Generation**

**Quality Engineering and Verification**

Functional + Security + Performance + Reliability

**Production Confidence**

The important change is that quality cannot be postponed until development is finished.

QA must participate throughout the software engineering lifecycle.

## **3. What exactly is Quality Assurance?**

Let's understand three important terms.

| Concept                | Meaning                                                        |
| ---------------------- | -------------------------------------------------------------- |
| Quality Assurance (QA) | Preventing defects through processes and engineering practices |
| Quality Control (QC)   | Identifying defects in the developed product                   |
| Software Testing       | Executing software to evaluate its behaviour                   |

Consider a simple example.

You are developing an insurance application.

A customer purchases a life insurance policy.

The business rule says:

- Customer must be registered.
- Customer must satisfy eligibility conditions.
- Policy premium must be calculated correctly.
- Policy must be issued only after successful payment.
- Claims must be processed according to policy conditions.

A QA engineer must understand these business rules before writing test scripts.

**Testing is not simply clicking buttons. Testing is verifying business expectations.**

## **4. The new responsibilities of AI-era QA engineers**

A modern QA engineer needs multiple engineering capabilities.

**1. System Architecture Understanding**

Understand how frontend, backend, APIs, databases and services communicate.

**2. Business Domain Knowledge**

Understand customer journeys, business rules, workflows and transactions.

**3. Security and Reliability**

Identify authorization failures, data leaks, invalid transactions and unexpected system behaviour.

**4. Critical Thinking**

Ask what can go wrong, what has not been considered and what happens under unusual conditions.

**5. AI and Automation Fluency**

Use AI to generate test scenarios, automation scripts, test data and defect analysis, then independently validate the results.

## **5. Practical classroom example – Transflower Retail Store**

Let's take a real-world business scenario.

**Business Requirement:**

A registered customer should be able to purchase a product from the Transflower Retail Store.

Normal user journey:

```
Customer
   |
   v
Login
   |
   v
Browse Products
   |
   v
Add Product to Cart
   |
   v
Checkout
   |
   v
Payment
   |
   v
Order Confirmation
```

Now, imagine AI has generated all the code.

As QA engineers, we should investigate different scenarios.

### **Think beyond the happy path**

| Test scenario                   | Expected behaviour                    |
| ------------------------------- | ------------------------------------- |
| Valid login                     | Customer accesses dashboard           |
| Invalid password                | Login rejected                        |
| Add available product           | Product added to cart                 |
| Add unavailable product         | Appropriate message displayed         |
| Quantity exceeds stock          | Order rejected or quantity restricted |
| Payment fails                   | Order not confirmed                   |
| Duplicate payment request       | No duplicate charge                   |
| Unauthorized order access       | Access denied                         |
| Two customers buy the last item | Inventory remains consistent          |

**Ravi Sir's question:**

"Students, which of these scenarios would AI automatically understand without being given the business requirements?"

The answer: We cannot assume that it will.

AI can help discover and generate tests, but QA engineers must establish expected behaviour and verify the evidence.

## **6. How AI can help QA engineers**

AI is not the enemy of QA. It can become a powerful engineering assistant.

| QA activity          | How AI can assist                           |
| -------------------- | ------------------------------------------- |
| Requirement analysis | Identify missing requirements               |
| Test case design     | Generate positive and negative scenarios    |
| Test data generation | Create valid and invalid datasets           |
| Automation           | Generate Playwright scripts                 |
| API testing          | Suggest API validation scenarios            |
| Defect analysis      | Summarize logs and identify possible causes |
| Regression testing   | Suggest impacted test cases                 |
| Documentation        | Generate test reports                       |

But remember:

**AI-generated test cases also require validation.**

An incorrect test script can produce a false sense of confidence.

## **7. Hands-on TAP laboratory**

Practical Assignment

**Assignment: Test an AI-generated Insurance Application**

Business scenario:

A customer purchases an insurance policy and subsequently submits a claim.

Students must verify the following workflow:

```
Customer Registration
        |
        v
Purchase Insurance Policy
        |
        v
Pay Premium
        |
        v
Policy Activation
        |
        v
Submit Insurance Claim
        |
        v
Claim Verification
        |
        v
Approve / Reject Claim
```

**Student activities:**

1. Ask an AI assistant to generate test scenarios.
2. Identify missing business scenarios.
3. Prepare positive and negative test cases.
4. Write API test cases.
5. Automate selected scenarios using Python + Pytest + Playwright.
6. Execute tests and capture evidence.
7. Report defects with steps to reproduce.
8. Analyse whether the application is ready for deployment.

### **Sample test case**

| Field        | Description                       |
| ------------ | --------------------------------- |
| Test ID      | CLAIM_001                         |
| Scenario     | Submit claim for an active policy |
| Precondition | Customer has an active policy     |
| Action       | Submit a valid insurance claim    |
| Expected     | Claim is registered successfully  |
| Actual       | To be verified                    |
| Status       | Pending execution                 |

## **8. Career direction – From Tester to Quality Engineer**

Students, understand the difference.

| Traditional tester mindset | Modern quality engineer mindset     |
| -------------------------- | ----------------------------------- |
| Executes test cases        | Understands business requirements   |
| Finds bugs                 | Prevents quality risks              |
| Tests UI screens           | Tests complete systems              |
| Automates scripts          | Designs automation frameworks       |
| Reports failures           | Investigates root causes            |
| Tests after development    | Collaborates throughout development |
| Focuses on test coverage   | Focuses on risk and confidence      |

### **Skills roadmap for TAP QA students**

1. **Foundation**

   Python, OOP, SQL, HTML, CSS, JavaScript and HTTP.
2. **Testing Fundamentals**

   SDLC, STLC, test scenarios, test cases, defect lifecycle and exploratory testing.
3. **Automation Engineering**

   Python, Pytest, Playwright, API automation and test framework architecture.
4. **Quality Engineering**

   Integration testing, database testing, security testing, performance and CI/CD.
5. **AI-enabled QA**

   AI-assisted test generation, intelligent test analysis, LLM evaluation and automation.
6. **Product Engineering**

   Test a complete business application, analyse production risks and demonstrate quality ownership.

## **9. Final classroom discussion**

**Ravi Sir:**

"Students, I want you to remember one thing.

In the past, companies needed people who could write code.

Today, companies need people who can build software quickly.

Tomorrow, companies will need engineers who can establish whether software is trustworthy.

AI can write a thousand lines of code.

But who will verify whether those thousand lines correctly implement the business requirement?

Who will investigate the failure?

Who will challenge the assumptions?

Who will protect customer data?

Who will establish confidence before deployment?

That is where Quality Engineering becomes important."

## **10. Mentor's closing message**

# **AI can generate code. Engineering judgment establishes quality.**

Software development is not just about building features. It is about building systems that people can trust.

Don't limit yourself to becoming someone who executes test scripts.

Become someone who understands business, architecture, technology, risks and users.

**Don't just learn automation. Learn how to engineer quality.**

## **Tap your potential.**

**Transflower Learning – Learn. Apply. Build. Verify. Grow.**

## **11. Check your understanding**

**Knowledge check**

0/4 answered

**1. Can AI-generated code be assumed to be production-ready?**

Yes, always

No, it needs verification

Only if it compiles

**2. What is the primary purpose of Quality Assurance?**

Only finding bugs

Preventing quality problems through engineering practices

Only writing automation scripts

**3. What should a QA engineer understand before testing an insurance claim?**

Only the UI design

Only the programming language

Business rules and claim-processing workflow

**4. What is the best role for AI in test automation?**

Replace all QA decisions

Assist test design and automation, with human validation

Approve every release automatically

Submit answers

**Next practical session:** Building an AI-assisted QA Automation Framework using Python, Pytest and Playwright for the Transflower Retail Store.