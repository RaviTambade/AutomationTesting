# **Transflower Mentor Session**

# **V-Model – From Tester’s Desk to Developer’s Mind**



TAP – Software Engineering Fundamentals

QA + Development



**Session objective:** Understand how software development activities and testing activities are connected, and how a QA engineer can grow into a software developer.

## **1. Let's begin with a classroom conversation**

**Ravi Sir:**

"Good morning, students! Until yesterday, we were discussing Manual Testing and Automation Testing. We learned how testers execute test cases, identify defects, write automation scripts and verify application behaviour.

But today, I want to ask you a different question. Suppose I give you a requirement:

*Develop an online insurance application where customers can purchase policies and submit insurance claims.*

As a tester, what will you do?

: Sir, I will prepare test cases.

: I will test customer registration and login.

: I will verify policy purchase and claim processing.

**Ravi Sir:**

Excellent!

But who decides how the application should be designed?

Who decides which database tables are required?

Who designs the classes?

Who writes the business logic?

Who develops the APIs?

That is the developer's responsibility.

Now imagine that you understand both sides.

You understand how to test an application, and you also understand how to design and build one.

You are no longer thinking only like a tester.

You are developing an engineering mindset.

Today, let's understand the V-Model."

## **2. What is the V-Model?**

The V-Model is a Software Development Life Cycle (SDLC) model in which development activities are associated with corresponding testing activities.

It is also called the **Verification and Validation Model**.

The letter V represents two major journeys:

- Left side: Requirements analysis, design and development.
- Bottom: Coding.
- Right side: Testing and validation.

The fundamental principle:

**Every development phase should have a corresponding testing activity planned early.**

## **3. Understanding the V-Model using a house construction analogy**

Imagine that you want to construct a house.

Before construction begins, you need to understand:

- How many rooms?
- How many floors?
- Where should the kitchen be?
- Where should the electrical wiring go?
- Where should the water supply come from?

You cannot simply start putting bricks together.

You need a plan.

Software engineering works in a similar way. Let's map the house construction process to software development.

## **4. Left side of V – Development activities**

Verification and Design

This is where developers and architects transform business expectations into a technical solution.

| Phase                 | Software engineering activity        | House analogy                       |
| --------------------- | ------------------------------------ | ----------------------------------- |
| Requirements Analysis | Understand business needs            | Decide what house to build          |
| System Design         | Define overall architecture          | Decide floors and overall structure |
| High-Level Design     | Define modules and interactions      | Plan rooms and connections          |
| Low-Level Design      | Define detailed components and logic | Plan wiring, switches and fittings  |
| Coding                | Implement the solution               | Construct the house                 |

Let's understand each phase.

### **Phase 1: Requirements Analysis**

Suppose the customer says:

"I want an insurance application where customers can purchase policies and submit claims."

We need to understand:

- Who are the customers?
- Who are the insurance agents?
- What types of insurance policies exist?
- How is the premium calculated?
- How are claims submitted?
- Who approves the claims?

This is business requirement analysis.

**Deliverable:** Business Requirements Specification (BRS) or Software Requirements Specification (SRS), depending on the project process.

### **Phase 2: System Design**

Now we identify the overall system architecture.

For example:

```
           TFLInsurance
                |
    ____________|____________
   |            |            |
Customer      Policy      Employee
Management   Management  Management
   |            |            |
   |       ___________       |
   |      |     |     |      |
   |     Life Health Motor   |
   |                       |
   |                   Agent
   |
 Claim Management
```

We decide:

- Application architecture.
- Database technology.
- Application modules.
- API communication.
- Security architecture.

**Deliverable:** System architecture document.

### **Phase 3: High-Level Design (HLD)**

Now we break the application into modules.

For example:

```
TFLInsurance
     |
     |---- Customer Module
     |
     |---- Employee Module
     |
     |---- Policy Module
     |
     |---- Premium Module
     |
     |---- Claim Module
     |
     |---- Payment Module
```

We identify module responsibilities and interactions.

**Deliverable:** Module design and interface specifications.

### **Phase 4: Low-Level Design (LLD)**

Now we move closer to programming.

We define classes, methods, relationships and business logic.

For example:

```
class Customer:    def __init__(self, customer_id, name, email):        self.customer_id = customer_id        self.name = name        self.email = email    def purchase_policy(self, policy):        print("Policy purchased:", policy.name)
```

We also define:

- Class responsibilities.
- Method signatures.
- Database mappings.
- Validation logic.
- Exception handling.

**Deliverable:** Class diagrams, sequence diagrams and detailed design specifications.

### **Phase 5: Coding**

Finally, developers implement the design.

Using Python, C#, Java or another technology, they convert the design into executable software.

This is the bottom of the V.

## **5. Right side of V – Testing activities**

Quality Assurance and Validation

Now the application moves through different levels of testing.

The important observation is that each testing level corresponds to an earlier development activity.

| Testing phase       | Corresponding development phase | What do we verify?                          |
| ------------------- | ------------------------------- | ------------------------------------------- |
| Unit Testing        | Low-Level Design                | Individual classes and methods              |
| Integration Testing | High-Level Design               | Communication between modules               |
| System Testing      | System Design                   | Complete application behaviour              |
| Acceptance Testing  | Requirements Analysis           | Whether business expectations are satisfied |

### **Phase 6: Unit Testing**

Imagine we developed a premium calculation method.

```
class LifeInsurance:    def calculate_premium(self, age, coverage):        if age <= 0 or coverage <= 0:            raise ValueError("Invalid input")        return coverage * 0.02
```

We need to verify whether this method works correctly.

```
def test_calculate_premium():    insurance = LifeInsurance()    premium = insurance.calculate_premium(        30,        100000    )    assert premium == 2000
```

Here we are testing an individual unit.

**Question:** Are individual methods and classes working correctly?

That is Unit Testing.

### **Phase 7: Integration Testing**

Suppose our insurance application contains:

```
Customer Module
       |
       v
Policy Module
       |
       v
Premium Module
       |
       v
Payment Module
```

Now we must verify whether these modules communicate correctly.

For example:

- Can a registered customer purchase a policy?
- Does the policy module receive customer information?
- Does the premium module calculate the amount?
- Does the payment module receive the correct premium?

**Question:** Are different modules working correctly together?

That is Integration Testing.

### **Phase 8: System Testing**

Now we test the entire insurance application.

Consider this complete business journey:

```
Customer Registration
        |
        v
Customer Login
        |
        v
Select Insurance Policy
        |
        v
Calculate Premium
        |
        v
Make Payment
        |
        v
Activate Policy
        |
        v
Submit Insurance Claim
        |
        v
Process Claim
```

We verify the complete system from the user's perspective.

**Question:** Does the entire application behave correctly?

That is System Testing.

### **Phase 9: Acceptance Testing**

Finally, the customer or authorized business representatives verify whether the application satisfies their expectations.

For example:

- Can customers purchase insurance?
- Can agents sell policies?
- Can customers submit claims?
- Can employees process claims?
- Are business reports available?

**Question:** Does the application solve the actual business problem?

That is Acceptance Testing.

## **6. The complete V-Model diagram**

This is the diagram I want you to remember.

```
          SOFTWARE DEVELOPMENT LIFE CYCLE

       DEVELOPMENT                  TESTING

    Requirements  ---------------- Acceptance Testing
         \                              /
          \                            /
       System Design  ----------- System Testing
            \                        /
             \                      /
        High-Level Design --- Integration Testing
               \                /
                \              /
         Low-Level Design -- Unit Testing
                  \          /
                   \        /
                    CODING
```

Observe the relationships:

- Requirements → Acceptance Testing.
- System Design → System Testing.
- HLD → Integration Testing.
- LLD → Unit Testing.

This relationship is the heart of the V-Model.

## **7. Verification vs Validation**

Students frequently confuse these concepts.

Let's understand them with a simple example.

Imagine the customer requested a two-bedroom house.

The architect prepares a design.

The builder constructs the house.

Now ask two questions.

**Verification:**

Are we building the product right?

Are we following the design, standards and specifications?

**Validation:**

Are we building the right product?

Does the finished house satisfy the customer's actual expectations?

| Verification                                | Validation                                         |
| ------------------------------------------- | -------------------------------------------------- |
| Checks specifications and work products     | Checks the actual product                          |
| Are we building it right?                   | Are we building the right thing?                   |
| Reviews and inspections                     | Testing and evaluation                             |
| Can occur before executable software exists | Evaluates whether the product meets intended needs |

Remember: Verification and validation are not simply synonyms for left-side and right-side activities. Verification also applies during implementation, and validation is performed throughout development where possible.

## **8. Advantages and limitations of V-Model**

**Advantages**

1. Clear development and testing phases.
2. Testing activities are planned early.
3. Requirements are connected to acceptance tests.
4. Helps identify missing requirements and design issues.
5. Useful for structured, regulated and relatively stable projects.

**Limitations**

1. Changes can be expensive when requirements evolve.
2. Working software is generally available relatively late.
3. Less suitable for highly iterative product development without adaptation.
4. Requires good requirement documentation.
5. Feedback may arrive later than in continuous delivery approaches.

**Ravi Sir:**

"Students, don't assume that V-Model is outdated or Agile is always better.

These are different approaches to organizing software engineering.

The important thing is understanding the relationship between design, implementation and testing."

## **9. From Tester to Developer – Practical transformation**

Now comes the most interesting part of today's session.

Suppose you are currently working as a manual tester.

You understand:

- Customer requirements.
- Test scenarios.
- Expected results.
- Defect identification.
- Application workflows.

You already understand a significant part of the problem domain.

Now start learning the development side.

## **Your engineering growth journey**

1. **Tester Mindset**

   Understand requirements and write test cases.
2. **Programming Mindset**

   Learn Python, C#, Java and object-oriented programming.
3. **Design Mindset**

   Learn class diagrams, sequence diagrams, HLD and LLD.
4. **Development Mindset**

   Build APIs, business logic, database operations and UI.
5. **Engineering Mindset**

   Understand architecture, testing, deployment and production behaviour.

## **10. TAP Practical Assignment – Build TFLInsurance**

Integrated Engineering Lab

Let's use one business application to understand both sides of the V-Model.

**Business Problem:**

Build an Insurance Claim Processing Application.

**Business requirements:**

1. Register customers.
2. Register insurance employees.
3. Create insurance policies.
4. Allow agents to sell policies.
5. Calculate policy premiums.
6. Allow customers to submit claims.
7. Allow employees to process claims.
8. Approve or reject claims.

### **Student engineering activities**

| V-Model phase       | Your assignment                 |
| ------------------- | ------------------------------- |
| Requirements        | Prepare use cases               |
| System Design       | Design application architecture |
| HLD                 | Identify application modules    |
| LLD                 | Draw class diagrams             |
| Coding              | Implement Python classes        |
| Unit Testing        | Test individual methods         |
| Integration Testing | Test module interactions        |
| System Testing      | Test complete workflows         |
| Acceptance Testing  | Verify business requirements    |

### **Suggested project architecture**

```
TFLInsurance/
│
├── models/
│   ├── customer.py
│   ├── employee.py
│   ├── policy.py
│   └── claim.py
│
├── services/
│   ├── policy_service.py
│   └── claim_service.py
│
├── tests/
│   ├── test_customer.py
│   ├── test_policy.py
│   ├── test_claim.py
│   └── test_integration.py
│
└── main.py
```

Your objective is not merely to complete a Python application.

Your objective is to understand how business requirements become software design, how software design becomes code, and how code is verified against business expectations.

## **11. Classroom knowledge check**

**V-Model Assessment**

0/5 answered

**1. What does the V-Model connect?**

Marketing and sales

Development and corresponding testing activities

Only coding and deployment

**2. Which testing level corresponds to Low-Level Design?**

Unit Testing

System Testing

Acceptance Testing

**3. Which testing level checks communication between modules?**

Unit Testing

Integration Testing

Acceptance Testing

**4. What does validation ask?**

Are we building the product right?

Are we building the right product?

Is the code formatted correctly?

**5. Which document or artifact can describe class structures and methods?**

Low-Level Design

Marketing plan

Release announcement

Submit assessment

## **12. Mentor's closing message**

**Ravi Sir:**

"Dear students,

I want you to change the way you look at software testing.

When you test an application, don't just look at the screen.

Think about the requirement behind the screen.

Think about the design behind the requirement.

Think about the classes behind the design.

Think about the code behind the classes.

And finally, think about the business problem that the complete application is solving.

That is the journey from a tester's desk to a developer's mind.

You don't need to forget your testing experience to become a developer.

Your testing experience can make you a better developer.

**A good developer knows how to build software. A good QA engineer knows how to challenge it. A great software engineer understands both.**"

# **Tap your potential.**

**Transflower Learning**

Learn the requirement. Design the solution. Build the application. Verify the outcome.
