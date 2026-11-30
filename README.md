# SE 413/513: Software Testing

**Fall 2026**  
**College of Computing**  
**Grand Valley State University**

Welcome to the GitHub repository for **SE 413/513: Software Testing** at Grand Valley State University. This repository contains selected course materials, reading resources, examples, exercises, assignments, and other supporting resources used throughout the semester.

> **Note:** This repository is intended to support the course. Official announcements, assignments, grades, deadlines, and other course-related information will be communicated through Blackboard.

---

## Introduction

Software now runs much of daily life, from banking and health care to transportation and communication. It is also changing faster than ever: teams ship updates continuously, systems depend on many external services, and more code is written with help from AI tools. In this setting, a defect that slips through can reach millions of users within hours. Testing is how developers gain justified confidence that software does what it should, and keeps doing it as the code changes.

This course treats testing as an engineering discipline rather than an afterthought. Students learn to design tests systematically, automate them, measure how thorough they are, and run them at every level, from a single function to a complete system checked against its users' acceptance criteria. Throughout the semester, a single Python project in [`demo-testing-suite/`](demo-testing-suite/) grows week by week alongside the readings, so each new technique is applied to working code. The course ends with continuous testing pipelines and emerging techniques, including AI-assisted testing.

```mermaid
flowchart LR
    U["<b>Unit testing</b><br/>one function or class"] --> I["<b>Integration testing</b><br/>modules, APIs, databases"]
    I --> S["<b>System testing</b><br/>the whole running system"]
    S --> A["<b>Acceptance testing</b><br/>does it meet users' needs?"]
    CI(["<b>Continuous testing</b><br/>every level runs automatically on every change"])
    CI -.-> U
    CI -.-> I
    CI -.-> S
    CI -.-> A
```

---

## Instructor

**Dr. Kamrul Hasan**  
College of Computing  
Grand Valley State University  
Email: hasanka@gvsu.edu

**Office Hours:** Online / MAK D-2-216, by appointment

---

## Course Description

This course introduces students to fundamental software testing principles and their practical application using Python-based testing tools. Students will learn to design, implement, automate, execute, and evaluate tests across multiple levels of the software development lifecycle.

The course integrates contemporary practices in automated testing, continuous integration, API and web testing, and selected advanced testing techniques while covering fundamental software testing concepts.

Major topics include:

- Software testing foundations and terminology
- Unit testing and Python-based testing tools
- Test case design
- Test-driven development (TDD) and test doubles
- Control-flow testing
- Data-flow testing
- Coverage concepts and coverage-based testing
- Functional testing
- Integration testing
- System testing
- Acceptance testing
- Technical reviews
- Continuous testing
- Advanced and emerging testing techniques
- AI-assisted testing

---

## Course Learning Outcomes

By the end of this course, students should be able to:

- Explain fundamental software testing terminology, principles, processes, and the role of testing throughout the software development lifecycle.
- Distinguish among unit, integration, system, and acceptance testing.
- Design and implement systematic test cases using black-box, white-box, control-flow, data-flow, and coverage-based testing techniques.
- Develop automated unit tests in Python using `pytest`.
- Execute and evaluate unit, functional, integration, system, and acceptance tests.
- Develop appropriate test plans and testing scenarios.
- Interpret test results and measure and interpret code coverage.
- Apply software testing tools and practices within a software-development project.
- Use version control and continuous integration to support automated testing.
- Recognize the strengths and limitations of contemporary testing techniques and tools.
- Conduct technical reviews and communicate testing outcomes effectively.

---

## Tentative Course Schedule

The course moves through six phases (weeks as taught in Fall 2026):

```mermaid
flowchart LR
    P1["<b>Foundations & unit testing</b><br/>Weeks 1–3<br/>pytest, test case design"]
    P2["<b>TDD & test doubles</b><br/>Weeks 4–5<br/>mocks, control-flow graphs"]
    P3["<b>Coverage & data flow</b><br/>Weeks 6–7<br/>def-use, coverage tools"]
    P4["<b>Functional testing</b><br/>Weeks 8–9<br/>decision tables, pairwise,<br/>property-based"]
    P5["<b>Integration, system &<br/>acceptance testing</b><br/>Weeks 10–11"]
    P6["<b>Continuous & AI-assisted<br/>testing, project</b><br/>Weeks 13–16"]
    P1 --> P2 --> P3 --> P4 --> P5 --> P6
```

> **Note:** The schedule is tentative and subject to change.

| Week | Week of | Topic |
|---|---|---|
| 1 | Aug. 31 | Testing Foundations |
| 2 | Sept. 7 | Unit Testing |
| 3 | Sept. 14 | Test Case Design |
| 4 | Sept. 21 | TDD and Test Doubles |
| 5 | Sept. 28 | Control-Flow Testing |
| 6 | Oct. 5 | Data-Flow Testing and Coverage Concepts |
| 7 | Oct. 12 | Coverage-Based Testing |
| 8–9 | Oct. 19 – Oct. 26 | Functional Testing (spans two weeks; Week 9 has fall break) |
| 10 | Nov. 2 | Integration Testing |
| 11 | Nov. 9 | System Testing and Acceptance Testing |
| 12 | Nov. 16 | *To be announced* (Acceptance Testing moved to Week 11) |
| 13 | Nov. 23 | Continuous Testing |
| 14 | Nov. 30 | Advanced Testing, Emerging Techniques, and AI-Assisted Testing |
| 15 | Dec. 7 | Project Presentation |
| 16 | Dec. 14 | Exam & Final Evaluation Week |

> **Schedule change (Oct. 2026):** Functional Testing ran over into Week 9, which also had fall break (about half the usual classes), so it now covers Weeks 8–9. Each later topic moves back one week, and the separate Project / Testing Workshop week has been absorbed.

---

## Repository Organization

The repository may include the following types of materials:

```text
.
├── README.md
├── reading_materials/
├── notebooks/
├── examples/
├── exercises/
├── assignments/
├── projects/
└── resources/
```

The organization and contents of the repository may evolve throughout the semester as new materials are added.

---

## Weekly Updates

The [`demo-testing-suite/`](demo-testing-suite/) folder is a single Python project that grows each week alongside the readings. Each week's changes are summarized in a student-facing PDF under [`demo-testing-suite/docs/`](demo-testing-suite/docs/).

### Week 14 (Nov. 30): Advanced Testing, Emerging Techniques, and AI-Assisted Testing

- **Reading:** [`w14_advanced_ai_testing.pdf`](reading_materials/w14_advanced_ai_testing.pdf) (student edition; the code it summarizes is in the demo folder below)
- **What changed:** [`CHANGE_SUMMARY_week14.pdf`](demo-testing-suite/docs/CHANGE_SUMMARY_week14.pdf)
- **Demo guide:** [`DEMO_GUIDE_week14_advanced_ai_testing.md`](demo-testing-suite/docs/DEMO_GUIDE_week14_advanced_ai_testing.md)
- **Reading's examples, runnable:** [`demo-testing-suite/demos/continuous_advanced_testing/`](demo-testing-suite/demos/continuous_advanced_testing/): a consumer-driven contract between the shop and its payment provider, checked from both sides, with two drift scenarios every other test misses; and two AI-generated test suites (from the code, and from the specifications), kept as generated, with a script that measures what each one catches (run from inside that folder)

### Week 13 (Nov. 23): Continuous Testing

- **Reading:** [`w13_continuous_testing.pdf`](reading_materials/w13_continuous_testing.pdf) (student edition; the code it summarizes is in the demo folder below)
- **What changed:** [`CHANGE_SUMMARY_week13.pdf`](demo-testing-suite/docs/CHANGE_SUMMARY_week13.pdf)
- **Demo guide:** [`DEMO_GUIDE_week13_continuous_testing.md`](demo-testing-suite/docs/DEMO_GUIDE_week13_continuous_testing.md)
- **Reading's examples, runnable:** [`demo-testing-suite/demos/continuous_advanced_testing/`](demo-testing-suite/demos/continuous_advanced_testing/): Week 11's shop with a pipeline (`pipeline.py`) that runs static analysis, unit, integration (with a coverage gate), contract, system, and acceptance tests in order, cheapest first; two deliberately flaky tests and a rerun tool (run from inside that folder)
- **Continuous integration:** [`.github/workflows/shop-pipeline.yml`](.github/workflows/shop-pipeline.yml) runs the same pipeline in GitHub Actions on every push and pull request that touches the demo (see the *Actions* tab)
- **New tooling:** none (`pylint`, `pytest-cov`, and `pytest-xdist` were added in Weeks 5–7)

### Week 11 (Nov. 9): System Testing and Acceptance Testing

- **Readings:** [`w11.1_system_testing.pdf`](reading_materials/w11.1_system_testing.pdf), [`w11.2_acceptance_testing.pdf`](reading_materials/w11.2_acceptance_testing.pdf) (student editions; the code they summarize is in the demo folder below)
- **Slides:** [`11.1_System_Testing_part1.pptx.pdf`](lectures/F26/11.1_System_Testing_part1.pptx.pdf), [`11.2_System_Testing_part2.pptx.pdf`](lectures/F26/11.2_System_Testing_part2.pptx.pdf) (system testing), [`12.1-Acceptance_Testing.pdf`](lectures/F26/12.1-Acceptance_Testing.pdf) (acceptance testing; numbered for Week 12, covered in Week 11 after the schedule change)
- **What changed:** [`CHANGE_SUMMARY_week11.pdf`](demo-testing-suite/docs/CHANGE_SUMMARY_week11.pdf)
- **Demo guide:** [`DEMO_GUIDE_week11_system_acceptance_testing.md`](demo-testing-suite/docs/DEMO_GUIDE_week11_system_acceptance_testing.md)
- **Readings' examples, runnable:** [`demo-testing-suite/demos/system_acceptance_testing/`](demo-testing-suite/demos/system_acceptance_testing/): Week 10's shop as a system that runs on its own; its system requirements, system test plan, and user stories; system tests that start it as a separate process (scenarios, hostile input, concurrency, performance, recovery); and acceptance scenarios in Gherkin (run from inside that folder)
- **New tooling:** `pytest-bdd` (run `pip install -r demo-testing-suite/requirements.txt`)

### Week 10 (Nov. 2): Integration Testing

- **Reading:** [`w10_integration_testing.pdf`](reading_materials/w10_integration_testing.pdf) (student edition; the code it summarizes is in the demo folder below)
- **Slides:** [`10.1_Integration_Testing_I.pdf`](lectures/F26/10.1_Integration_Testing_I.pdf) (strategies, reviews, APIs), [`10.2_Integration_Testing_II.pdf`](lectures/F26/10.2_Integration_Testing_II.pdf) (databases, services, doubles, automation)
- **What changed:** [`CHANGE_SUMMARY_week10.pdf`](demo-testing-suite/docs/CHANGE_SUMMARY_week10.pdf)
- **Demo guide:** [`DEMO_GUIDE_week10_integration_testing.md`](demo-testing-suite/docs/DEMO_GUIDE_week10_integration_testing.md)
- **Reading's examples, runnable:** [`demo-testing-suite/demos/integration_testing/`](demo-testing-suite/demos/integration_testing/): a small shop with an HTTP API, a SQLite database, and a fake third-party payment provider; its API specifications and design review; and integration tests for each integration point (run from inside that folder)
- **Main suite:** new [`tests/integration/`](demo-testing-suite/tests/integration/) folder and `integration` marker (`pytest -m integration`)
- **New tooling:** `flask`, `requests`, and `responses` (run `pip install -r demo-testing-suite/requirements.txt`)

### Weeks 8–9 (Oct. 19 – Oct. 26): Functional Testing

- **Reading:** [`w08_functional_testing.pdf`](reading_materials/w08_functional_testing.pdf)
- **Slides:** [`8.1_Functional_Testing.pdf`](lectures/F26/8.1_Functional_Testing.pdf)
- **What changed:** [`CHANGE_SUMMARY_week08.pdf`](demo-testing-suite/docs/CHANGE_SUMMARY_week08.pdf)
- **Demo guide:** [`DEMO_GUIDE_week08_functional_testing.md`](demo-testing-suite/docs/DEMO_GUIDE_week08_functional_testing.md)
- **Reading's examples, runnable:** [`demo-testing-suite/demos/functional_testing/`](demo-testing-suite/demos/functional_testing/): decision table, state transitions, pairwise, and property-based tests for the checkout specification (run from inside that folder)
- **New tooling:** `hypothesis` (property-based testing) and `allpairspy` (pairwise combinations) (run `pip install -r demo-testing-suite/requirements.txt`)

### Week 7 (Oct. 12): Coverage-Based Testing

- **Reading:** [`w07_coverage_based_testing.pdf`](reading_materials/w07_coverage_based_testing.pdf)
- **Slides:** [`7.1_Coverage_Based_Testing.pdf`](lectures/F26/7.1_Coverage_Based_Testing.pdf), [`7.2_Coverage_py_vs_pytest-cov.pdf`](lectures/F26/7.2_Coverage_py_vs_pytest-cov.pdf)
- **What changed:** [`CHANGE_SUMMARY_week07.pdf`](demo-testing-suite/docs/CHANGE_SUMMARY_week07.pdf)
- **Demo guide:** [`DEMO_GUIDE_week07_coverage_based_testing.md`](demo-testing-suite/docs/DEMO_GUIDE_week07_coverage_based_testing.md)
- **Reading's reports, reproduced:** [`demo-testing-suite/demos/coverage_reports/`](demo-testing-suite/demos/coverage_reports/) (run from inside that folder)
- **`coverage.py` vs. `pytest-cov`:** [`demo-testing-suite/demos/coverage_vs_pytest_cov/`](demo-testing-suite/demos/coverage_vs_pytest_cov/): how the two tools share one engine, data file, and config, and when to use which (run from inside that folder)
- **New tooling:** `pytest-xdist`, for parallel test workers; `coverage` (already installed with `pytest-cov`) is now pinned to `>=7.5` (run `pip install -r demo-testing-suite/requirements.txt`)

### Week 6 (Oct. 5): Data-Flow Testing and Coverage Concepts

- **Reading:** [`w06_data_flow_testing.pdf`](reading_materials/w06_data_flow_testing.pdf)
- **Slides:** [`6.1_Data_Flow_Testing.pdf`](lectures/F26/6.1_Data_Flow_Testing.pdf)
- **What changed:** [`CHANGE_SUMMARY_week06.pdf`](demo-testing-suite/docs/CHANGE_SUMMARY_week06.pdf)
- **Demo guide:** [`DEMO_GUIDE_week06_data_flow.md`](demo-testing-suite/docs/DEMO_GUIDE_week06_data_flow.md)
- **New tooling:** `pylint`, for static def-use analysis (run `pip install -r demo-testing-suite/requirements.txt`)

### Week 5 (Sept. 28): Mock vs. MagicMock; Control-Flow Graphs and Coverage

- **Readings:** [`w05_mocking.pdf`](reading_materials/w05_mocking.pdf), [`w05_coverage_testing.pdf`](reading_materials/w05_coverage_testing.pdf)
- **What changed:** [`CHANGE_SUMMARY_week05.pdf`](demo-testing-suite/docs/CHANGE_SUMMARY_week05.pdf)
- **Demo guide:** [`DEMO_GUIDE_week05_mocking_coverage.md`](demo-testing-suite/docs/DEMO_GUIDE_week05_mocking_coverage.md)
- **New tooling:** `pytest-cov` (run `pip install -r demo-testing-suite/requirements.txt`)

| Week | Change summary | Demo guide |
|---|---|---|
| 14 | [PDF](demo-testing-suite/docs/CHANGE_SUMMARY_week14.pdf) | [Advanced & AI-assisted testing](demo-testing-suite/docs/DEMO_GUIDE_week14_advanced_ai_testing.md) |
| 13 | [PDF](demo-testing-suite/docs/CHANGE_SUMMARY_week13.pdf) | [Continuous testing](demo-testing-suite/docs/DEMO_GUIDE_week13_continuous_testing.md) |
| 11 | [PDF](demo-testing-suite/docs/CHANGE_SUMMARY_week11.pdf) | [System & acceptance testing](demo-testing-suite/docs/DEMO_GUIDE_week11_system_acceptance_testing.md) |
| 10 | [PDF](demo-testing-suite/docs/CHANGE_SUMMARY_week10.pdf) | [Integration testing](demo-testing-suite/docs/DEMO_GUIDE_week10_integration_testing.md) |
| 8–9 | [PDF](demo-testing-suite/docs/CHANGE_SUMMARY_week08.pdf) | [Functional testing](demo-testing-suite/docs/DEMO_GUIDE_week08_functional_testing.md) |
| 7 | [PDF](demo-testing-suite/docs/CHANGE_SUMMARY_week07.pdf) | [Coverage-based testing](demo-testing-suite/docs/DEMO_GUIDE_week07_coverage_based_testing.md) |
| 6 | [PDF](demo-testing-suite/docs/CHANGE_SUMMARY_week06.pdf) | [Data-flow testing](demo-testing-suite/docs/DEMO_GUIDE_week06_data_flow.md) |
| 5 | [PDF](demo-testing-suite/docs/CHANGE_SUMMARY_week05.pdf) | [Mocking & coverage](demo-testing-suite/docs/DEMO_GUIDE_week05_mocking_coverage.md) |
| 4 | [PDF](demo-testing-suite/docs/CHANGE_SUMMARY_week04.pdf) | [TDD & test doubles](demo-testing-suite/docs/DEMO_GUIDE_week04_tdd_test_doubles.md) |
| 3 | [PDF](demo-testing-suite/docs/CHANGE_SUMMARY_week03.pdf) | [EP, BVA & negative testing](demo-testing-suite/docs/DEMO_GUIDE_week03_ep_bva_negative_testing.md) |
| 2 | — | [pytest fixtures](demo-testing-suite/docs/DEMO_GUIDE_week02_pytest_fixtures.md) |

---

## Tools and Technologies

Students will work with Python-based software testing tools and practices. Depending on the activity, the course may use tools and technologies such as:

- Python
- `pytest`
- Version control with Git and GitHub
- Code coverage tools
- Continuous integration tools
- API and web testing tools
- Additional testing frameworks and utilities as introduced during the course

Specific installation and setup instructions will be provided with relevant course activities.

---

## Semester Project

Students will work in small teams on a realistic Python software system and conduct an end-to-end software testing project.

Depending on the selected system and project requirements, testing activities may include:

- Unit testing
- Functional testing
- Integration testing
- System testing
- Acceptance testing
- Automated regression testing
- Coverage analysis

Teams will design and execute appropriate tests, document test results and defects, and communicate their findings and recommendations.

Each team will submit project documentation and deliver a final presentation. Team members are expected to clearly describe their individual and collective contributions.

- **Project guidelines:** [`SE_Project-Guidelines.pdf`](docs/SE_Project-Guidelines.pdf); slides: [`se413_project_guidelines.pdf`](lectures/F26/se413_project_guidelines.pdf)
- **Project groups:** [`SE_Project_Grouping_Organized.docx.pdf`](docs/SE_Project_Grouping_Organized.docx.pdf)
- **Assignment 1 overview slides:** [`se413_assignment1.pdf`](lectures/F26/se413_assignment1.pdf) (the assignment itself: [`Assignment1_unit-testing.pdf`](eval/Assignment1_unit-testing.pdf))

---

## Recommended References

The following resources are recommended for the course:

1. Paul Ammann and Jeff Offutt, *Introduction to Software Testing*, 2nd Edition, Cambridge University Press, 2016.

2. Mauricio Aniche, *Effective Software Testing: A Developer's Guide*, Manning, 2022.

3. ISTQB Certified Tester Foundation Level (CTFL) v4.0.1 Syllabus.

Additional readings and references may be shared throughout the semester.

---

## Getting Started

To obtain a local copy of this repository:

```bash
git clone https://github.com/mdkamrulhasan/<repository-name>.git
```

Then navigate to the repository directory:

```bash
cd <repository-name>
```

Specific instructions for running notebooks, examples, exercises, or assignments will be provided in the relevant directories.

---

## Course Communication

Please use **Blackboard** as the primary source for official course announcements, assignments, due dates, grades, and other important information.

This GitHub repository is intended to provide supporting instructional materials and resources.

---

## Academic Honesty and Responsible Use

Students are expected to follow the academic honesty standards of Grand Valley State University and the School of Computing.

When using code, examples, libraries, or other resources from external sources:

- Cite the original source.
- Include an active link when appropriate.
- Do not present another person's work as your own.
- Do not submit external code as your own work when prohibited by the assignment instructions.
- Ensure that you understand and can explain your submitted work.

### Use of Generative AI

Generative AI tools may be used only as permitted for individual course activities and assignments. Students remain responsible for understanding, testing, validating, and being able to explain all submitted work.

Specific expectations regarding the use of generative AI will be provided with individual assignments and assessments.

---

## Copyright and Attribution

© Dr. Kamrul Hasan, Grand Valley State University. All rights reserved.

Please cite this material when using or reproducing it. For permissions or questions regarding the use of this material, contact **hasanka@gvsu.edu**.

---

## Feedback

If you find an error in the course materials or have suggestions for improving the repository, please contact the instructor.