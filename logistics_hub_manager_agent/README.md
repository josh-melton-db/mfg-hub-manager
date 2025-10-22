# Logistics Hub Manager Agent

This repository contains a Dash application for managing logistics hub operations. Follow the steps below to set up the project locally and start developing.

## Getting Started

### Prerequisites

Ensure you have the following installed on your machine:

- [Python 3.7+](https://www.python.org/downloads/)
- [Git](https://git-scm.com/)

### Clone the Repository

First, clone the repository to your local machine using Git:

```bash
git clone https://github.com/josh-melton-db/mfg-hub-manager.git
cd mfg-hub-manager/logistics_hub_manager_agent
```

### Set Up the Virtual Environment

It's recommended to use a virtual environment to manage dependencies. You can set it up using `venv`:

```bash
python -m venv .venv
```

Activate the virtual environment:

- On macOS and Linux:
  ```bash
  source .venv/bin/activate
  ```
- On Windows:
  ```bash
  .venv\Scripts\activate
  ```

### Install Dependencies

With the virtual environment activated, install the required dependencies:

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

To configure the environment variables for the application, you will need to update the `app.yaml` file. This file contains all the necessary environment settings required for the application to run properly.


### Run the Dash App

To start the Dash application, run the following command:

```bash
python app.py
```

The application should now be running on `http://127.0.0.1:8050/`. Open this URL in your web browser to view the app.

### Start Local Development

You can now start developing the application. Any changes you make to the code will automatically be reflected in the running app.

### Contributing

If you wish to contribute to the project, please fork the repository and create a pull request with your changes.

### License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
