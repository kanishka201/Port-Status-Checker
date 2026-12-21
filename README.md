
# 🔍 Port Status Checker

A Python-based web application that checks whether a TCP port is Open or Closed using the Streamlit framework and Python socket programming.

## 🌐 Live Website

**Try the application here:**

https://port-status-checker.streamlit.app

## 📌 Project Overview

Port Status Checker is a simple and user-friendly web application developed using Python and Streamlit.

It helps users check the availability of TCP ports on authorized hosts. The application establishes a TCP connection using Python's built-in socket module and displays the port status as Open or Closed.

This project is developed for educational purposes to understand basic networking concepts and TCP communication.

## ✨ Features

- Check TCP port availability.
- Supports hostname and IP address selection.
- Displays Open or Closed status.
- Uses Python socket programming.
- Implements a 1-second connection timeout.
- Handles hostname resolution errors.
- Simple and interactive user interface.
- Web-based application accessible through a public link.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application framework |
| Socket Module | TCP connection testing |
| GitHub | Source code management |
| Streamlit Community Cloud | Application deployment |

## 📂 Project Structure

Port-Status-Checker/
│
├── app.py
├── requirements.txt
└── README.md

## ⚙️ Installation and Setup

### Prerequisites

- Python 3 installed.
- Git installed.
- Visual Studio Code or another Python editor.

### Step 1: Clone the Repository

```bash
git clone https://github.com/kanishka201/Port-Status-Checker.git
```

### Step 2: Open the Project Folder

```bash
cd Port-Status-Checker
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at:

http://localhost:8501

## 🧪 Sample Output

### Example 1: Open Port

When a service is running on the selected port:

```text
Port 8000 is OPEN
```

### Example 2: Closed Port

When no service is accepting connections:

```text
Port 8000 is CLOSED
```

### Example 3: Invalid Hostname

```text
Hostname could not be resolved.
```

*Actual results depend on the selected host and its running services.*

## 🔢 Common TCP Port Numbers

| Port Number | Service | Description |
|---|---|---|
| 22 | SSH | Secure Shell |
| 80 | HTTP | Hypertext Transfer Protocol |
| 443 | HTTPS | Secure Hypertext Transfer Protocol |
| 8000 | Development Server | Common local development port |

## 🔐 Security and Permission Notice

This application is developed for educational and learning purposes only.

- Test only systems that you own or have explicit permission to access.
- Do not scan unauthorized networks or devices.
- Use the Nmap-authorized practice host `scanme.nmap.org` only in accordance with its usage policy.
- The public deployment runs on a remote server. Therefore, `127.0.0.1` refers to the deployment server, not the visitor's computer.

## 🎯 Learning Outcomes

Through this project, I learned:

- Python socket programming.
- Basic TCP networking concepts.
- Checking port availability.
- Exception handling in Python.
- Developing web applications using Streamlit.
- Managing source code using GitHub.
- Deploying Python applications using Streamlit Community Cloud.

## 🚀 Deployment

The application is deployed using Streamlit Community Cloud.

**Live Application:**

https://port-status-checker.streamlit.app

**GitHub Repository:**

https://github.com/kanishka201/Port-Status-Checker

## 👩‍💻 Author

**Kanishka G**

B.Tech – Artificial Intelligence and Data Science

## 📄 License

This project is created for educational purposes.
