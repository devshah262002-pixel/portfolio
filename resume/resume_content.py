"""Single source of truth for the resume.

build-docx.py (DOCX + TXT) and build-html.py (PDF) both read this file,
so the three formats can never drift apart.

Formatting targets follow 2026 ATS/readability guidance:
  margins 0.8in, body 11pt Calibri, section headings 13pt bold,
  name 20pt, line spacing 1.12, space *before* blocks.
"""

NAME = "Dev Shah"
TITLE = "Senior QA Engineer - SDET"
CONTACT = [
    "Bengaluru, India",
    "+91 96621 22232",
    "devshah262002@gmail.com",
    "linkedin.com/in/dev-shah-654777389",
]

from datetime import date

CAREER_START = date(2023, 8, 1)
_WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]


def experience_phrase(today=None):
    """'nearly three years', 'three years', 'over three years': whatever is true today."""
    today = today or date.today()
    years = round((today - CAREER_START).days / 365.25, 1)  # one decimal, same as the tailor engine
    whole = int(years)
    frac = years - whole
    word = lambda n: _WORDS[n] if n < len(_WORDS) else str(n)
    if frac >= 0.75:
        return f"nearly {word(whole + 1)} years"
    if frac < 0.25:
        return f"{word(whole)} years"
    return f"over {word(whole)} years"


SUMMARY = (
    f"Senior QA Engineer and SDET with {experience_phrase()} owning quality end to end - test "
    "strategy, automation across web, Android and desktop, and WCAG 2.1 / 2.2 AA "
    "accessibility. Sole quality owner on MEL, a live React 19 and Hono / PostgreSQL platform, "
    "where I authored a 1,028-case suite, built the team's test-management tooling and merged "
    "380+ commits into the product; also QA on Blimey, an e-learning app for screen-reader users."
)

# Skills sit high on the page: recruiters scan for them, and ATS keyword
# matching weights early content slightly higher.
SKILLS = [
    (
        "Test automation",
        "Playwright, Selenium WebDriver, Appium, TestNG, Cucumber (BDD), Page Object Model, "
        "REST API automation, Postman, TestRigor, Vitest, JavaScript / TypeScript, Java, "
        "Python, Cypress, WebdriverIO, Robot Framework, JUnit, pytest, Mocha / Chai, REST "
        "Assured, SoapUI, Swagger / OpenAPI, contract testing (Pact), microservices, C# / .NET, "
        "Spring Boot, Django / Flask",
    ),
    (
        "QA practice",
        "Test planning and strategy, end-to-end testing (web, mobile and desktop), manual and "
        "regression testing, functional and UI testing, exploratory and edge-case testing, UAT "
        "coordination and sign-off, release readiness reporting, defect management, database "
        "validation (SQL / MS SQL, MongoDB), performance and load testing (JMeter, k6, "
        "LoadRunner), security testing (Burp Suite, OWASP ZAP), ETL / data-pipeline testing",
    ),
    (
        "Accessibility",
        "WCAG 2.1 / 2.2 AA, axe-core, keyboard and focus-order audits, screen-reader testing, "
        "inclusive design testing, responsive testing 320px-1920px, 200-400% zoom reflow",
    ),
    (
        "CI/CD and test infrastructure",
        "GitHub Actions, CI pipeline maintenance and debugging, automated regression runs, "
        "Docker, Android emulator and AVD provisioning, Jenkins, GitLab CI, Bitbucket, AWS, "
        "Google Cloud, Vercel, Linux, BrowserStack / LambdaTest, Grafana / Datadog / Splunk",
    ),
    (
        "Tools and process",
        "Git, GitHub, GitLab, Jira, Agile / Scrum (SDLC / STLC), Maven, Zoho, mentoring",
    ),
]

# Experience covers ownership, scope and outcomes. Project detail lives in
# PROJECTS so the two sections do not repeat each other.
EXPERIENCE = [
    {
        "role": "Senior QA Engineer / Full-Stack SDET",
        "org": "Codesage (deployed at EnAble India, an NGO)",
        "meta": "Bengaluru, India | Feb 2026 - Present | Full-time",
        "bullets": [
            "Sole quality owner for MEL, a multi-module platform serving people with disabilities "
            "across web, Windows desktop and Android in three languages.",
            "Authored and maintain a 1,028-case test suite across 22 modules, with per-role "
            "variants covering nine role types and their data-visibility rules.",
            "Built the team's test-management tooling as a deployed product, replacing a manual "
            "reconciliation across Excel, Jira and a screenshots folder.",
            "Led accessibility to WCAG 2.1 / 2.2 AA and remediated the findings in the product "
            "code myself - 380+ of my commits are merged across the frontend and backend.",
            "Test Blimey, an accessibility-first e-learning app (since Jun 2026): functional and "
            "screen-reader testing, defect reporting and requirements-versus-code analysis.",
            "Drove UAT cycles end to end, producing the sign-off packages, release notes and "
            "production readiness reports the client signs against.",
        ],
    },
    {
        "role": "QA Automation Engineer",
        "org": "Ace Infoway Pvt. Ltd.",
        "meta": "Ahmedabad, India | Aug 2023 - Jan 2026 | Full-time",
        "bullets": [
            "Built and maintained Selenium (Java, TestNG) and Playwright frameworks on the Page Object "
            "Model with Cucumber BDD, covering web, Android and iOS from a single unified codebase.",
            "Automated 70% of regression testing, cutting manual effort per sprint by 50%.",
            "Executed 600+ test cases per release at 100% functional coverage, with consistently "
            "bug-free production builds.",
            "Performed database validation with SQL and MS SQL, and integrated TestRigor for "
            "scriptless, self-healing automation.",
        ],
    },
]

# Each project: what it is, then what I actually contributed.
PROJECTS = [
    {
        "name": "MEL Platform",
        "org": "Codesage for EnAble India",
        "stack": "React 19, TypeScript, Hono, PostgreSQL, Tauri, Playwright, i18next",
        "what": (
            "Operational platform tracking a person with a disability from campaign "
            "registration through training to settled employment. Four repositories, 22 "
            "modules, nine roles, shipping to browser, Windows desktop and offline-capable "
            "Android in English, Hindi and Kannada."
        ),
        "did": (
            "Owned quality end to end: authored the 1,028-case suite with per-role variants "
            "and caught defects that passed happy-path "
            "scripts - an offline sync cursor silently dropping same-tick records, and future "
            "dates accepted as a date of birth. Also shipped production code: the settlement "
            "follow-up scheduler and an app-wide centre/state scope switcher across API and UI. "
            "Built the Appium, emulator and Docker harness covering the Android and Windows builds."
        ),
    },
    {
        "name": "Blimey",
        "org": "Codesage for EnAble India - since Jun 2026",
        "stack": "React 18, TypeScript, Tauri, NestJS, PostgreSQL, screen readers",
        "what": (
            "Accessibility-first e-learning platform teaching computer skills to screen-reader "
            "users: offline-capable desktop, web and mobile clients with five user roles."
        ),
        "did": (
            "Functional and screen-reader testing across the learner, course-creation, review and "
            "admin flows, plus defect reporting. Compared walkthroughs with the "
            "actual code during the product takeover, logging gaps in scoring, permissions and "
            "offline sync, and built a React prototype of a simpler role model."
        ),
    },
    {
        "name": "MEL Test Dashboard",
        "org": "Codesage for EnAble India - sole author",
        "stack": "Vercel serverless, Upstash Redis, Playwright, Python, Jira REST API",
        "what": (
            "Internal test-management product built to replace reconciling test cases in Excel, "
            "bugs in Jira and evidence in a screenshots folder."
        ),
        "did": (
            "Sole designer, engineer and maintainer across 95 commits. Built the "
            "UAT workbook compiler, serverless API and Redis-backed shared status. Added a live QA queue where a "
            "Playwright watcher picks up requested tests, runs them unattended and posts "
            "results back to Jira with screenshots attached."
        ),
    },
    {
        "name": "Accessibility programme",
        "org": "Codesage for EnAble India",
        "stack": "axe-core, Playwright, TypeScript, screen readers, eslint-plugin-jsx-a11y",
        "what": (
            "WCAG 2.1 / 2.2 AA conformance across two products for people with disabilities."
        ),
        "did": (
            "Built the axe-core and Playwright scan framework with keyboard and tab-order specs and "
            "per-module Excel reports. Ran the manual passes automation cannot "
            "cover - focus continuity, live-region announcements, table semantics - and verified "
            "reflow from 320px to 1920px at 200-400% zoom, then remediated the findings in the "
            "product code myself."
        ),
    },
    {
        "name": "DISH - Disability Information and Support Hub",
        "org": "Codesage for EnAble India",
        "stack": "Playwright, axe-core, PostgreSQL, Qdrant vector store, speech-to-text",
        "what": (
            "AI-powered information assistant for people with disabilities - semantic search over "
            "a curated corpus with a voice interface, delivered across eight repositories."
        ),
        "did": (
            "Owned the WCAG 2.1 AA audit and the automated functional suite. AI output is "
            "not fixed, so I asserted on properties that must always hold: answers stay grounded and sourced, guardrails "
            "hold on out-of-scope input, and the interface stays operable by keyboard and screen "
            "reader while an answer streams."
        ),
    },
    {
        "name": "SupplAI",
        "org": "Codesage",
        "stack": "Playwright, JavaScript, SQL, GPS telematics integration",
        "what": (
            "Logistics planning and fleet management platform - journey creation, truck and "
            "driver allocation, live GPS tracking, and a control room handling stops, breakdowns "
            "and alerts across 15 modules."
        ),
        "did": (
            "Built end-to-end Playwright regression across customers, drivers, fleet and the "
            "journey lifecycle, "
            "concentrating on state transitions. Covered filter edge cases where "
            "combinations failed, ran XSS and boundary probes against free-text fields "
            "rendered into control-room dashboards, and automated Excel reporting."
        ),
    },
    {
        "compact": True,
        "name": "Earlier projects - Rotawiz, Biomap, SelfDrive, Smoker Zone",
        "org": "Ace Infoway",
        "stack": "Selenium, Java, Playwright, Appium, Cucumber BDD, TestNG, Maven, SQL",
        "what": (
            "Healthcare rostering (Australia), a multi-role wellness platform, and two further "
            "web and mobile products."
        ),
        "did": (
            "Automated Dashboard, Appointments, Billing, Reports, Users and Inquiries across web, "
            "Android and iOS from one unified codebase, with Cucumber scenarios readable by "
            "non-technical stakeholders."
        ),
    },
]

EDUCATION = (
    "B.Tech, Computer Engineering - CHARUSAT (Charotar University of Science and Technology), "
    "Gujarat | Nov 2020 - Jan 2024"
)

TRAINING = (
    "Playwright Automation (self-directed); Selenium WebDriver with Java (Udemy); "
    "Agile Testing Foundations"
)

LANGUAGES = "English (Proficient), Hindi (Native)"
