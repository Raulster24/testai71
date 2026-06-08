# UI test automation framework

Playwright and pytest UI tests for the SauceDemo storefront (https://www.saucedemo.com).

Two kinds of reader usually look at something like this. Someone on the product side wants to know what is being tested and why, how well the user journeys are covered, and how quickly a regression would be caught. Someone reviewing the code wants to know how it is built, whether it stays maintainable, and where it would strain as the app grows. The README is in two parts for that reason. The first is the testing strategy, the second is how the framework is put together.

## Part one: testing strategy

### What the suite protects

SauceDemo is a normal storefront, so the value is in a few journeys: sign in, browse and sort products, manage a cart, and check out. Those are what the business depends on, so those are what the tests cover. Everything is framed around behaviour a user would actually notice, an error banner, the cart badge, an order confirmation, rather than internal markup, so a test only fails when something real is wrong and not when the page is restyled.

### Risk based coverage

Risk is not even across the app, so the depth of testing is not even either.

- Sign in is the front door and has the most ways to go wrong, so it gets the most cases: the standard user gets in, the deliberately broken account (locked_out_user) is blocked with the right message, and bad input (empty username, empty password, wrong credentials) is rejected.
- Browse and sort looks trivial and is easy to get subtly wrong, so it is checked against real ordering rather than a screenshot: all six products appear, and sorting by price and by name actually reorders the list.
- Cart management: an item added from the listing shows up in the cart, and removing it clears both the cart and the badge.
- Checkout is the full journey from cart to the order confirmation, driven from data so each customer and basket is a row rather than a new test.

In the files that maps to test_login.py, test_inventory.py, test_cart.py and test_checkout_e2e.py, fifteen cases in total. The end to end test reads top to bottom like the journey a real user takes.

### What is out of scope, and why

Load and performance, accessibility audits and visual pixel diffing are left out on purpose. Each is worth doing and each needs its own tool and its own brief, and bolting a half version of one onto a functional suite slows the suite down without doing the job well. They belong as separate suites, and they are listed at the end as the next things to add.

### Knowing when something breaks

A suite is only useful if a failure is quick to act on. Every run writes a self contained HTML report. On a failure the framework also captures a screenshot at the point it broke, a video of the run and a Playwright trace, so most regressions can be understood from the artifacts without rerunning anything. In CI that report is uploaded on every run, so a regression surfaces in the pull request rather than after merge.

## Part two: how the framework is built

### The application model

You cannot model screens as page objects until you can draw the app, so the flow and the state running through it came first.

```
Login  ->  Inventory  ->  Cart  ->  Checkout (details -> overview -> complete)
              |             |
          sort/browse    add/remove        shared top bar (cart badge, menu) on all three
```

The screens are not independent. The cart is the thread through the whole flow, an item added on the inventory page has to appear on the cart page and drive the total at checkout, so the interesting bugs live in that handover and not on any single screen. The top bar is identical on three screens, so it is modelled once and reused rather than copied into each. Navigation is linear, each step hands to the next in a fixed order, so each page action returns the next page object and a test reads like the journey it describes.

### Architecture

The code is layered so the structure mirrors that model.

```
config/         settings read from the environment
data/           typed users and the checkout scenarios as JSON
pages/          one class per screen
  components/   the shared header, modelled once
tests/          the tests, and conftest.py with the page object fixtures
utils/          logging helper
conftest.py     browser and context setup, failure logging
pytest.ini      markers, default options, report config
.github/        CI workflow
```

- Page objects own their locators and expose intent level actions like add_to_cart. This is the only place locators live, so a change in the UI is a one line edit in one file rather than a hunt across the suite.
- Components are repeated fragments, here the header, modelled as their own object that pages compose. Composition rather than an inheritance chain keeps each class focused and the shared markup in a single place.
- Fixtures express setup as a dependency. login_page hands back an opened login page, inventory builds on it and hands back a logged in inventory page, so a test asks for the state it needs and the framework assembles it.
- Data is kept out of the test logic. Users are small typed objects, checkout journeys are JSON, so a new case is a data change and not a code change.
- Config comes from environment variables with sensible defaults, so the same code runs on a laptop and in CI with nothing about the environment baked in.
- BasePage holds the small behaviour every page shares: open, is_loaded and the current url.

### Design goals and how each is met

- Readable: tests call intent methods, never raw selectors.
- Reusable: page objects, the shared header and the fixtures are written once.
- Maintainable: locators have a single home, so UI churn touches one place.
- Isolated: a fresh browser context per test with no shared session, which is what makes the parallel run safe.
- Fast: a smoke marker for the critical path, and parallel execution across cores.
- Debuggable: screenshot, video and trace captured on failure.
- Portable: nothing environment specific is hardcoded.

Page Object Model is the natural fit for the first three. It puts a stable, intent level API in front of a UI that changes often, which is exactly the readability and maintainability split worth having.

### Tooling and the trade-offs behind it

Playwright for the browser. The usual failure in UI automation is flakiness from timing, so the thing that mattered most was how the tool handles waiting. Playwright waits for an element to be actionable before it acts on it, which removes most hand written sleeps and the flakiness they hide, and its trace viewer records a failed run step by step. Selenium would also work, but its waiting is manual by default and the debugging story around it is thinner.

Python for the language. The browser is the bottleneck, not the test process, so readability and team fit decided it rather than raw speed. Playwright is equally capable in TypeScript, so this is a team call and worth saying so out loud.

pytest with the official pytest-playwright plugin for the runner. Fixtures model setup as a composable dependency, parametrize turns one test into a data driven set without loops, and markers let CI run only the smoke band on every push. The plugin gives each test a fresh browser context, so isolation is free rather than something to maintain.

Page Object Model with component objects for the design, GitHub Actions for CI, and pytest-html plus Playwright traces for reporting, each for the reasons above.

### Running it

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium

pytest                            # everything, headless
pytest -m smoke                   # fast critical path band
pytest -m e2e                     # full purchase journeys
HEADLESS=false pytest --headed    # watch it in a real browser
pytest -n auto                    # parallel across cores
```

The same shortcuts are in the Makefile. After a run, open reports/report.html for the summary. On a failure the screenshot, video and trace land under reports/artifacts, and a trace replays with `playwright show-trace reports/artifacts/<test>/trace.zip`.

### Extending it

To cover a new screen, add a page object under pages/ that extends BasePage, declare its locators, expose intent methods, and point `ready` at the element that proves the page loaded. If it reuses the top bar, compose Header rather than redeclaring it. To add a test, reuse the inventory fixture for anything starting from a logged in state, or login_page for sign in cases. A new checkout combination is just another entry in checkout_data.json.

### Where it would strain, and what is next

The suite logs in through the UI on every test, which is honest but slow. The next step is seeding the session through the API or stored state so only the login tests exercise the login screen and the rest start authenticated. The structure already supports Firefox and WebKit through one flag; CI runs Chromium to stay quick, and the others fit as a scheduled matrix rather than on every push. Visual and accessibility checks are worth adding behind their own tools as separate suites so they do not slow the functional band.
