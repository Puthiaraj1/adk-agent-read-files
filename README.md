python -m venv .venv

Install ADK:
pip install google-adk

Create a project directory
mkdir <project repo name>/

Now create an __init__.py file in the folder:


echo "from . import agent" > <project repo name>/__init__.py
Your __init__.py should now look like this:

<project repo name>/__init__.py

from . import agent

touch <project repo name>/agent.py

Create a .env file in the same folder:


touch <project repo name>/.env


Run the following command to launch the dev UI.
adk web
