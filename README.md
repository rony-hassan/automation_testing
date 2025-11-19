# Automation Script (Sauce Demo)

This project contains a simple and linear Python script that uses **Selenium WebDriver** to automate a basic e-commerce user flow on the **Sauce Demo** website.

---

## 🎯 Automation Flow

The `automate_testing.py` script performs the following steps:

1. Initializes the Chrome browser using `webdriver-manager` to automatically manage the ChromeDriver.
2. Navigates to **https://www.saucedemo.com/**.
3. Logs in using the default Sauce Demo credentials:
   - **Username:** `standard_user`  
   - **Password:** `secret_sauce`
4. Clicks the first available item image (`inventory_item_img`).
5. Clicks the **Add to Cart** button to add that item to the cart.
6. Navigates to the **shopping cart** page to check whether the items is added to the cart.
7. Prints the final page title to the console.
8. Closes the browser session.

---

## ⚙️ Setup and Installation

This project is configured to use a local **Python virtual environment (.venv)** to isolate dependencies.

### ✅ Prerequisites

Make sure you have the following installed:

- **Python 3.x**
- **Google Chrome** browser

---

## 📂 1. Navigate to the Project Folder

Open your terminal or command prompt and move into the project directory:

```sh
cd testing
```

## 🔐 2. Activate the Virtual Environment

Before running the script or installing dependencies, you must activate the isolated environment.

| Operating System         | Command                        |
| ------------------------ | ------------------------------ |
| **Windows (CMD)**        | `.\.venv\Scripts\activate`     |
| **Windows (PowerShell)** | `.\.venv\Scripts\Activate.ps1` |
| **Linux / macOS**        | `source .venv/bin/activate`    |

## 📦 3. Install Dependencies

```sh
pip install selenium webdriver-manager
```

## 🚀 Running the Script

Make sure the virtual environment is activated, then run:

```sh
python automate_testing.py
```

The automation will:

- Launch the Chrome browser
- Log in
- Open a product
- Add it to the cart
- Navigate to the cart page
- Display the page title
